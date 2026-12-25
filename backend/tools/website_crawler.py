import hashlib
import ipaddress
import re
import socket
import time

from collections import deque
from urllib.parse import (
    urljoin,
    urlparse,
    urldefrag,
    urlunparse
)
from urllib.robotparser import RobotFileParser
from xml.etree import ElementTree

import requests
from bs4 import BeautifulSoup


# =====================================================
# CONTENT CLEANING
# =====================================================

def clean_extracted_content(raw_content, max_words=1200):

    if not raw_content:
        return ""

    text = raw_content.replace("\xa0", " ")
    text = re.sub(r"[ \t]+", " ", text)

    unwanted_patterns = [
        r"^skip to (main )?content$",
        r"^table of contents$",
        r"^previous$",
        r"^next$",
        r"^back to top$",
        r"^edit on github$",
        r"^view source$",
        r"^search$",
        r"^navigation$",
        r"^menu$",
        r"^contents$"
    ]

    cleaned_lines = []
    seen_lines = set()

    for line in text.splitlines():

        line = line.strip()

        if not line or len(line) < 3:
            continue

        if any(
            re.search(pattern, line, re.IGNORECASE)
            for pattern in unwanted_patterns
        ):
            continue

        key = line.lower()

        if key not in seen_lines:
            seen_lines.add(key)
            cleaned_lines.append(line)

    return " ".join(
        "\n".join(cleaned_lines).split()[:max_words]
    )


# =====================================================
# WEBSITE CRAWLER
# =====================================================

class WebsiteCrawler:

    def __init__(
        self,
        max_pages=10,
        max_depth=2,
        delay=0.5,
        timeout=15,
        max_words_per_page=1200,
        progress_callback=None
    ):

        self.max_pages = max(1, min(int(max_pages), 100))

        self.max_depth = max(0, min(int(max_depth), 5))

        self.delay = max(0.5, float(delay))

        self.timeout = max(3, min(int(timeout), 60))

        self.max_words_per_page = max(
            100,
            min(int(max_words_per_page), 5000)
        )

        self.max_response_size = 5 * 1024 * 1024

        self.progress_callback = progress_callback

        self.session = requests.Session()

        self.session.trust_env = False

        self.session.headers.update({
            "User-Agent": "MultiAgentResearchBot/1.0",
            "Accept": (
                "text/html,application/xhtml+xml,"
                "application/xml,text/xml,*/*;q=0.5"
            )
        })

        self.visited_urls = set()
        self.results = []
        self.content_hashes = set()

        self.base_domain = None
        self.base_hostname = None
        self.scope_prefix = "/"

        self.robots = None
        self.sitemap_urls = set()

    # =================================================
    # PROGRESS CALLBACK
    # =================================================

    def send_progress(self, current, message):

        if not self.progress_callback:
            return

        try:

            self.progress_callback({
                "type": "crawler_progress",
                "current": current,
                "maximum": self.max_pages,
                "message": message
            })

        except Exception as error:

            print("Crawler progress error:", error)

    # =================================================
    # DNS / PUBLIC IP VALIDATION
    # =================================================

    def verify_public_destination(self, url):

        try:

            parsed = urlparse(url)

            hostname = parsed.hostname

            if not hostname:
                return False

            port = parsed.port or (
                443 if parsed.scheme == "https" else 80
            )

            try:

                addresses = {
                    ipaddress.ip_address(hostname)
                }

            except ValueError:

                records = socket.getaddrinfo(
                    hostname,
                    port,
                    type=socket.SOCK_STREAM
                )

                addresses = {
                    ipaddress.ip_address(record[4][0])
                    for record in records
                }

            if not addresses:
                return False

            if any(
                not address.is_global
                for address in addresses
            ):

                print(
                    "Non-public destination blocked:",
                    hostname
                )

                return False

            return True

        except (
            socket.gaierror,
            ValueError,
            OSError
        ):

            print("DNS validation failed:", url)

            return False

    # =================================================
    # URL NORMALIZATION
    # =================================================

    def normalize_url(self, url):

        if not url or not isinstance(url, str):
            return None

        url, _ = urldefrag(url.strip())

        try:

            parsed = urlparse(url)

            scheme = parsed.scheme.lower()
            hostname = parsed.hostname
            port = parsed.port

        except ValueError:
            return None

        if scheme not in ("http", "https"):
            return None

        if not hostname:
            return None

        if (
            parsed.username is not None
            or parsed.password is not None
        ):
            return None

        hostname = hostname.lower().rstrip(".")

        if (
            not hostname
            or hostname == "localhost"
            or hostname.endswith(".localhost")
        ):
            return None

        expected_port = (
            443 if scheme == "https" else 80
        )

        if port is not None and port != expected_port:
            return None

        try:

            ip = ipaddress.ip_address(hostname)

            if not ip.is_global:
                return None

        except ValueError:

            try:

                records = socket.getaddrinfo(
                    hostname,
                    expected_port,
                    type=socket.SOCK_STREAM
                )

                if not records:
                    return None

                for record in records:

                    address = ipaddress.ip_address(
                        record[4][0]
                    )

                    if not address.is_global:
                        return None

            except (
                socket.gaierror,
                ValueError,
                OSError
            ):

                return None

        path = re.sub(
            r"/+",
            "/",
            parsed.path or "/"
        )

        if not path.startswith("/"):
            path = "/" + path

        netloc = (
            f"[{hostname}]"
            if ":" in hostname
            else hostname
        )

        if port is not None:
            netloc = f"{netloc}:{port}"

        normalized = parsed._replace(
            scheme=scheme,
            netloc=netloc,
            path=path,
            query="",
            fragment=""
        )

        return urlunparse(normalized)

    # =================================================
    # DOMAIN / SCOPE VALIDATION
    # =================================================

    def is_same_domain(self, url):

        hostname = (
            urlparse(url).hostname or ""
        ).lower().rstrip(".")

        return (
            bool(self.base_hostname)
            and hostname == self.base_hostname
        )

    def is_in_scope(self, url):

        path = urlparse(url).path

        if self.scope_prefix == "/":
            return True

        return (
            path == self.scope_prefix.rstrip("/")
            or path.startswith(self.scope_prefix)
        )

    def is_allowed_url(self, url, allow_xml=False):

        normalized = self.normalize_url(url)

        if not normalized:
            return False

        if not self.is_same_domain(normalized):
            return False

        if not self.is_in_scope(normalized):
            return False

        path = urlparse(normalized).path.lower()

        blocked_extensions = (
            ".pdf", ".jpg", ".jpeg", ".png",
            ".gif", ".svg", ".zip", ".css",
            ".js", ".json", ".mp4", ".mp3",
            ".woff", ".woff2", ".exe", ".dmg",
            ".iso"
        )

        if path.endswith(blocked_extensions):
            return False

        if not allow_xml and path.endswith(".xml"):
            return False

        blocked_patterns = (
            "/search",
            "/login",
            "/logout",
            "/signup",
            "/register",
            "/account",
            "/cart",
            "/checkout"
        )

        return not any(
            pattern in path
            for pattern in blocked_patterns
        )

    # =================================================
    # LIMITED RESPONSE READER
    # =================================================

    def read_limited_response(self, response):

        content_length = response.headers.get(
            "Content-Length"
        )

        if content_length:

            try:

                if int(content_length) > self.max_response_size:
                    return None

            except (TypeError, ValueError):
                return None

        chunks = []
        total_size = 0

        for chunk in response.iter_content(
            chunk_size=8192
        ):

            if not chunk:
                continue

            total_size += len(chunk)

            if total_size > self.max_response_size:
                return None

            chunks.append(chunk)

        content = b"".join(chunks)

        response._content = content
        response._content_consumed = True

        return content

    # =================================================
    # SECURE HTTP REQUEST
    # =================================================

    def _request_once(
        self,
        url,
        allowed_types=None,
        require_html=False
    ):

        normalized = self.normalize_url(url)

        if (
            not normalized
            or not self.verify_public_destination(normalized)
        ):
            return None

        response = None

        try:

            response = self.session.get(
                normalized,
                timeout=(5, self.timeout),
                allow_redirects=False,
                stream=True
            )

            if (
                response.is_redirect
                or response.is_permanent_redirect
            ):
                return response

            if response.status_code != 200:

                response.close()
                return None

            content_type = response.headers.get(
                "Content-Type",
                ""
            ).lower()

            if require_html and not (
                "text/html" in content_type
                or "application/xhtml+xml" in content_type
            ):

                response.close()
                return None

            if allowed_types and not any(
                item in content_type
                for item in allowed_types
            ):

                response.close()
                return None

            if self.read_limited_response(response) is None:

                response.close()
                return None

            return response

        except requests.RequestException as error:

            print("Request failed:", error)

            if response is not None:
                response.close()

            return None

    # =================================================
    # SECURE REQUEST
    # =================================================

    def secure_request(
        self,
        url,
        allowed_types=None,
        check_scope=True
    ):

        normalized_url = self.normalize_url(url)

        if not normalized_url:
            return None

        if check_scope:

            if not self.is_allowed_url(
                normalized_url,
                allow_xml=True
            ):
                return None

        elif not self.is_same_domain(normalized_url):
            return None

        response = self._request_once(
            normalized_url,
            allowed_types=allowed_types
        )

        if response and (
            response.is_redirect
            or response.is_permanent_redirect
        ):

            response.close()
            return None

        return response

    # =================================================
    # SAFE HTML REQUEST
    # =================================================

    def safe_get(self, url):

        current_url = self.normalize_url(url)

        if not current_url:
            return None

        for redirect_count in range(6):

            if not self.is_allowed_url(current_url):
                return None

            response = self._request_once(
                current_url,
                require_html=True
            )

            if response is None:
                return None

            if (
                response.is_redirect
                or response.is_permanent_redirect
            ):

                location = response.headers.get("Location")

                response.close()

                if not location or redirect_count >= 5:
                    return None

                next_url = self.normalize_url(
                    urljoin(current_url, location)
                )

                if (
                    not next_url
                    or not self.is_allowed_url(next_url)
                ):
                    return None

                current_url = next_url

                continue

            return response

        return None

    # =================================================
    # ROBOTS.TXT
    # =================================================

    def load_robots(self, base_url):

        robots_url = urljoin(
            base_url,
            "/robots.txt"
        )

        parser = RobotFileParser()

        parser.set_url(robots_url)

        response = self.secure_request(
            robots_url,
            allowed_types=[
                "text/plain",
                "text/",
                "application/octet-stream"
            ],
            check_scope=False
        )

        if response:

            try:

                content = response.content.decode(
                    "utf-8",
                    errors="replace"
                )

                lines = content.splitlines()

                parser.parse(lines)

                for line in lines:

                    if line.lower().startswith("sitemap:"):

                        location = line.split(
                            ":",
                            1
                        )[1].strip()

                        if location:
                            self.sitemap_urls.add(location)

                print("robots.txt loaded successfully.")

            finally:

                response.close()

        else:

            print(
                "robots.txt unavailable. "
                "Crawling will not be assumed permitted."
            )

            parser.parse([
                "User-agent: *",
                "Disallow: /"
            ])

        self.robots = parser

    def can_fetch(self, url):

        if not self.robots:
            return False

        return self.robots.can_fetch(
            self.session.headers["User-Agent"],
            url
        )

    # =================================================
    # SITEMAP DISCOVERY
    # =================================================

    def get_sitemap_urls(self, base_url):

        sitemap_locations = list(
            self.sitemap_urls
        )

        sitemap_locations.extend([
            urljoin(base_url, "/sitemap.xml"),
            urljoin(base_url, "/sitemap_index.xml")
        ])

        discovered_urls = set()
        seen_sitemaps = set()

        for sitemap in sitemap_locations:

            normalized = self.normalize_url(sitemap)

            if (
                not normalized
                or normalized in seen_sitemaps
            ):
                continue

            seen_sitemaps.add(normalized)

            if not self.is_same_domain(normalized):
                continue

            response = self.secure_request(
                normalized,
                allowed_types=[
                    "xml",
                    "text/plain",
                    "application/octet-stream"
                ],
                check_scope=False
            )

            if not response:
                continue

            try:

                root = ElementTree.fromstring(
                    response.content
                )

                for element in root.iter():

                    if (
                        not element.tag.endswith("loc")
                        or not element.text
                    ):
                        continue

                    page_url = self.normalize_url(
                        element.text.strip()
                    )

                    if (
                        page_url
                        and self.is_allowed_url(page_url)
                        and self.can_fetch(page_url)
                    ):

                        discovered_urls.add(page_url)

            except (
                ElementTree.ParseError,
                ValueError
            ):

                print("Invalid sitemap:", normalized)

            finally:

                response.close()

        return discovered_urls

    # =================================================
    # HTML CLEANING
    # =================================================

    def clean_html(self, soup):

        unwanted_tags = [
            "script",
            "style",
            "noscript",
            "iframe",
            "svg",
            "nav",
            "footer",
            "header",
            "aside",
            "form",
            "button",
            "input",
            "select"
        ]

        for tag in unwanted_tags:

            for element in soup.find_all(tag):
                element.decompose()

        unwanted_patterns = re.compile(
            r"navigation|sidebar|breadcrumb|advertisement|"
            r"cookie|popup|social-share|related-posts",
            re.I
        )

        for element in soup.find_all(
            attrs={"class": unwanted_patterns}
        ):

            element.decompose()

        return soup

    @staticmethod
    def normalize_text(text):

        return re.sub(
            r"\s+",
            " ",
            text
        ).strip()

    # =================================================
    # EXTRACT PAGE CONTENT FROM EXISTING SOUP
    # =================================================

    def extract_page_from_soup(self, url, soup):

        soup = self.clean_html(soup)

        title = (
            soup.title.get_text(" ", strip=True)
            if soup.title
            else "Untitled Page"
        )

        selectors = [
            "main",
            "article",
            "div[role='main']",
            ".document",
            ".body",
            ".content",
            "#content",
            ".main-content"
        ]

        main_content = None

        for selector in selectors:

            main_content = soup.select_one(selector)

            if main_content:
                break

        if not main_content:
            main_content = soup.body

        if not main_content:
            return None

        headings = []

        for heading in main_content.find_all(
            ["h1", "h2", "h3", "h4"]
        ):

            text = self.normalize_text(
                heading.get_text(" ", strip=True)
            )

            if text:

                headings.append({
                    "level": heading.name,
                    "text": text
                })

        paragraphs = []
        seen_paragraphs = set()

        for paragraph in main_content.find_all("p"):

            text = self.normalize_text(
                paragraph.get_text(" ", strip=True)
            )

            if (
                len(text) < 25
                or text.lower() in seen_paragraphs
            ):
                continue

            seen_paragraphs.add(text.lower())
            paragraphs.append(text)

        lists = []

        for list_element in main_content.find_all(
            ["ul", "ol"]
        ):

            items = []

            for item in list_element.find_all(
                "li",
                recursive=False
            ):

                text = self.normalize_text(
                    item.get_text(" ", strip=True)
                )

                if text:
                    items.append(text)

            if items:
                lists.append(items)

        tables = []

        for table in main_content.find_all("table"):

            rows = []

            for row in table.find_all("tr"):

                cells = [
                    self.normalize_text(
                        cell.get_text(" ", strip=True)
                    )
                    for cell in row.find_all(
                        ["th", "td"]
                    )
                ]

                if cells:
                    rows.append(cells)

            if rows:
                tables.append(rows)

        content_parts = []
        seen_content = set()

        for element in main_content.find_all(
            ["h1", "h2", "h3", "h4", "p", "li"]
        ):

            text = self.normalize_text(
                element.get_text(" ", strip=True)
            )

            if (
                len(text) < 10
                or text.lower() in seen_content
            ):
                continue

            seen_content.add(text.lower())
            content_parts.append(text)

        for table in tables:

            for row in table:

                row_text = " | ".join(row)

                if row_text:
                    content_parts.append(row_text)

        raw_content = "\n\n".join(content_parts)

        if len(raw_content.strip()) < 50:
            return None

        content = clean_extracted_content(
            raw_content,
            max_words=self.max_words_per_page
        )

        if len(content.split()) < 10:
            return None

        content_hash = hashlib.sha256(
            content.lower().encode("utf-8")
        ).hexdigest()

        if content_hash in self.content_hashes:

            print("Duplicate content skipped:", url)

            return None

        self.content_hashes.add(content_hash)

        return {
            "title": title,
            "url": url,
            "headings": headings,
            "paragraphs": paragraphs,
            "lists": lists,
            "tables": tables,
            "content": content,
            "word_count": len(content.split())
        }

    # =================================================
    # EXTRACT LINKS FROM EXISTING SOUP
    # =================================================

    def extract_links_from_soup(self, url, soup):

        links = set()

        for anchor in soup.find_all(
            "a",
            href=True
        ):

            absolute_url = urljoin(
                url,
                anchor["href"]
            )

            normalized = self.normalize_url(
                absolute_url
            )

            if (
                normalized
                and self.is_allowed_url(normalized)
                and self.can_fetch(normalized)
            ):

                links.add(normalized)

        return links

    # =================================================
    # COMPATIBILITY METHODS
    # =================================================

    def extract_content(self, url):

        response = self.safe_get(url)

        if not response:
            return None

        try:

            soup = BeautifulSoup(
                response.content,
                "html.parser"
            )

            return self.extract_page_from_soup(
                url,
                soup
            )

        finally:

            response.close()

    def extract_links(self, url):

        response = self.safe_get(url)

        if not response:
            return set()

        try:

            soup = BeautifulSoup(
                response.content,
                "html.parser"
            )

            return self.extract_links_from_soup(
                url,
                soup
            )

        finally:

            response.close()

    # =================================================
    # MAIN CRAWLER
    # =================================================

    def crawl(self, start_url):

        self.visited_urls.clear()
        self.results.clear()
        self.content_hashes.clear()
        self.sitemap_urls.clear()

        start_url = self.normalize_url(start_url)

        if not start_url:

            raise ValueError(
                "Please provide a valid public HTTP/HTTPS URL."
            )

        parsed = urlparse(start_url)

        self.base_hostname = (
            parsed.hostname or ""
        ).lower().rstrip(".")

        self.base_domain = parsed.netloc.lower()

        original_path = parsed.path

        self.scope_prefix = (
            "/"
            if original_path == "/"
            else original_path.rstrip("/") + "/"
        )

        print("\nStarting Secure Website Research...")

        print("Website:", start_url)

        print("Crawl Scope:", self.scope_prefix)

        print("Maximum Pages:", self.max_pages)

        print("Maximum Depth:", self.max_depth)

        # ---------------------------------------------
        # LOAD ROBOTS
        # ---------------------------------------------

        self.load_robots(start_url)

        if not self.can_fetch(start_url):

            raise PermissionError(
                "robots.txt does not allow crawling this URL."
            )

        # ---------------------------------------------
        # INITIAL QUEUE
        # ---------------------------------------------

        crawl_queue = deque([
            (start_url, 0)
        ])

        # ---------------------------------------------
        # SITEMAP DISCOVERY
        # ---------------------------------------------

        sitemap_urls = self.get_sitemap_urls(
            start_url
        )

        for sitemap_url in sorted(sitemap_urls):

            if (
                sitemap_url != start_url
                and len(crawl_queue) < self.max_pages * 5
            ):

                crawl_queue.append(
                    (sitemap_url, 1)
                )

        # ---------------------------------------------
        # MAIN CRAWL LOOP
        # ---------------------------------------------

        while (
            crawl_queue
            and len(self.visited_urls) < self.max_pages
        ):

            current_url, depth = crawl_queue.popleft()

            if (
                current_url in self.visited_urls
                or depth > self.max_depth
            ):
                continue

            if (
                not self.is_allowed_url(current_url)
                or not self.can_fetch(current_url)
            ):
                continue

            self.visited_urls.add(current_url)

            current_count = len(self.visited_urls)

            print(
                f"\nScanning {current_count}/"
                f"{self.max_pages}: {current_url}"
            )

            self.send_progress(
                current_count,
                f"Scanning page {current_count}: {current_url}"
            )

            # -----------------------------------------
            # FETCH PAGE ONLY ONCE
            # -----------------------------------------

            response = self.safe_get(current_url)

            if not response:

                print("Page could not be fetched:", current_url)

                continue

            try:

                soup = BeautifulSoup(
                    response.content,
                    "html.parser"
                )

            finally:

                response.close()

            # -----------------------------------------
            # EXTRACT CONTENT
            # -----------------------------------------

            page_data = self.extract_page_from_soup(
                current_url,
                soup
            )

            if page_data:

                self.results.append(page_data)

                print(
                    "Extracted:",
                    page_data["word_count"],
                    "words"
                )

            # -----------------------------------------
            # EXTRACT LINKS FROM SAME SOUP
            # -----------------------------------------

            if depth < self.max_depth:

                links = self.extract_links_from_soup(
                    current_url,
                    soup
                )

                for link in sorted(links):

                    if (
                        link not in self.visited_urls
                        and len(crawl_queue) < self.max_pages * 5
                    ):

                        crawl_queue.append(
                            (link, depth + 1)
                        )

            # -----------------------------------------
            # CRAWL DELAY
            # -----------------------------------------

            time.sleep(self.delay)

        # =================================================
        # FINAL RESULTS
        # =================================================

        total_words = sum(
            page["word_count"]
            for page in self.results
        )

        print("\nWebsite Crawling Completed!")

        print(
            "Total Pages Visited:",
            len(self.visited_urls)
        )

        print(
            "Total Pages Extracted:",
            len(self.results)
        )

        print("Total Words:", total_words)

        self.send_progress(
            len(self.visited_urls),
            "Website crawling completed"
        )

        return {
            "website": start_url,
            "total_pages": len(self.results),
            "total_words": total_words,
            "pages": self.results
        }

    # =================================================
    # CLOSE SESSION
    # =================================================

    def close(self):

        self.session.close()


# =====================================================
# STANDALONE TESTING
# =====================================================

if __name__ == "__main__":

    crawler = WebsiteCrawler(
        max_pages=10,
        max_depth=2,
        delay=0.5,
        timeout=15,
        max_words_per_page=1200
    )

    website_url = input(
        "Enter Website URL: "
    ).strip()

    try:

        result = crawler.crawl(website_url)

        print("\n========== CRAWLING SUMMARY ==========")

        print("Website:", result["website"])

        print("Total Pages:", result["total_pages"])

        print("Total Words:", result["total_words"])

        for page in result["pages"]:

            print("\nTitle:", page["title"])

            print("URL:", page["url"])

            print("Words:", page["word_count"])

            print("\nContent Preview:")

            print(page["content"][:500])

    except Exception as error:

        print("\nWebsite Crawling Error:", error)

    finally:

        crawler.close()