import { useEffect, useRef, useState } from "react";
import "./App.css";

const API_URL = "https://multi-agent-ai-research-system-6u6z.onrender.com";

const AGENTS = [
  { id: "research", name: "Research Agent", description: "Collecting relevant information", icon: "search" },
  { id: "analysis", name: "Analysis Agent", description: "Analyzing collected findings", icon: "chart" },
  { id: "fact_check", name: "Fact Checking Agent", description: "Checking claims against sources", icon: "shield" },
  { id: "summarization", name: "Summarization Agent", description: "Preparing research summary", icon: "file" },
  { id: "report", name: "Report Generation", description: "Generating downloadable reports", icon: "pdf" },
];

const SUGGESTIONS = [
  { icon: "spark", title: "Generative AI", text: "Latest developments in Generative AI" },
  { icon: "chart", title: "Technology", text: "Future of artificial intelligence" },
  { icon: "globe", title: "Research", text: "Latest advancements in robotics" },
  { icon: "shield", title: "Cybersecurity", text: "Emerging cybersecurity threats" },
];

const INITIAL_AGENT_STATUS = {
  research: "waiting",
  analysis: "waiting",
  fact_check: "waiting",
  summarization: "waiting",
  report: "waiting",
};

function Icon({ name, size = 20 }) {
  const paths = {
    spark: <><path d="m12 3 1.9 5.8L20 11l-6.1 2.2L12 19l-1.9-5.8L4 11l6.1-2.2L12 3Z" /><path d="m19 14 1.1 2.9L23 18l-2.9 1.1L19 22l-1.1-2.9L15 18l2.9-1.1L19 14Z" /></>,
    search: <><circle cx="11" cy="11" r="7" /><path d="m20 20-4-4" /></>,
    chart: <><path d="M4 19V5" /><path d="M4 19h17" /><path d="m7 15 4-4 3 2 6-7" /></>,
    shield: <><path d="M12 22s8-4 8-11V5l-8-3-8 3v6c0 7 8 11 8 11Z" /><path d="m9 12 2 2 4-4" /></>,
    file: <><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8Z" /><path d="M14 2v6h6M8 13h8M8 17h8" /></>,
    pdf: <><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8Z" /><path d="M14 2v6h6M8 13h8M8 17h5" /></>,
    globe: <><circle cx="12" cy="12" r="10" /><path d="M2 12h20M12 2a15 15 0 0 1 0 20M12 2a15 15 0 0 0 0 20" /></>,
    plus: <><path d="M12 5v14M5 12h14" /></>,
    menu: <><path d="M4 6h16M4 12h16M4 18h16" /></>,
    arrow: <><path d="M7 17 17 7M7 7h10v10" /></>,
    send: <><path d="m22 2-7 20-4-9-9-4Z" /><path d="M22 2 11 13" /></>,
    download: <><path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4" /><path d="m7 10 5 5 5-5M12 15V3" /></>,
    check: <path d="m5 12 4 4L19 6" />,
    clock: <><circle cx="12" cy="12" r="10" /><path d="M12 6v6l4 2" /></>,
    close: <><path d="m18 6-12 12M6 6l12 12" /></>,
    message: <><path d="M21 11.5a8.4 8.4 0 0 1-.9 3.8 8.5 8.5 0 0 1-7.6 4.7 8.4 8.4 0 0 1-3.8-.9L3 21l1.9-5.7a8.4 8.4 0 0 1-.9-3.8 8.5 8.5 0 0 1 4.7-7.6 8.4 8.4 0 0 1 3.8-.9h.5a8.5 8.5 0 0 1 8 8v.5Z" /></>,
    copy: <><rect x="8" y="8" width="13" height="13" rx="2" /><path d="M16 8V5a2 2 0 0 0-2-2H5a2 2 0 0 0-2 2v9a2 2 0 0 0 2 2h3" /></>,
    link: <><path d="M10 13a5 5 0 0 0 7.1 0l3-3A5 5 0 0 0 13 2.9l-1.7 1.7" /><path d="M14 11a5 5 0 0 0-7.1 0l-3 3A5 5 0 0 0 11 21.1l1.7-1.7" /></>,
  };

  return (
    <svg
      width={size}
      height={size}
      viewBox="0 0 24 24"
      fill="none"
      stroke="currentColor"
      strokeWidth="1.7"
      strokeLinecap="round"
      strokeLinejoin="round"
      aria-hidden="true"
    >
      {paths[name] || paths.spark}
    </svg>
  );
}

function App() {
  const [mode, setMode] = useState("topic");
  const [topic, setTopic] = useState("");
  const [websiteUrl, setWebsiteUrl] = useState("");

  const [loading, setLoading] = useState(false);
  const [researchData, setResearchData] = useState(null);
  const [activeTopic, setActiveTopic] = useState("");
  const [activeMode, setActiveMode] = useState("topic");
  const [activeResearchId, setActiveResearchId] = useState(null);
  const [error, setError] = useState("");

  const [agentStatus, setAgentStatus] = useState(INITIAL_AGENT_STATUS);

  const [downloadName, setDownloadName] = useState("Research_Report");
  const [downloading, setDownloading] = useState(false);
  const [wordDownloading, setWordDownloading] = useState(false);

  const [history, setHistory] = useState([]);
  const [sidebarOpen, setSidebarOpen] = useState(false);
  const [copied, setCopied] = useState(false);

  const [sourceSearch, setSourceSearch] = useState("");

  const inputRef = useRef(null);
  const resultRef = useRef(null);

  useEffect(() => {
    inputRef.current?.focus();
  }, []);

  // ==========================================
  // LOAD RESEARCH HISTORY FROM SQLITE DATABASE
  // ==========================================

  const fetchResearchHistory = async () => {
    try {
      const response = await fetch(`${API_URL}/research-history`);

      if (!response.ok) {
        throw new Error("Unable to load research history");
      }

      const result = await response.json();

      if (result.status === "success") {
        const databaseHistory = result.history.map((item) => {
          let parsedSources = [];

          try {
            parsedSources = item.sources
              ? typeof item.sources === "string"
                ? JSON.parse(item.sources)
                : item.sources
              : [];
          } catch {
            parsedSources = [];
          }

          return {
            id: item.id,
            topic: item.title,
            mode: item.research_type || "topic",
            date: item.created_at,
            data: {
              status: "success",
              research_id: item.id,
              summary: item.summary,
              source_count: item.source_count,
              total_words: item.total_words,
              sources: parsedSources,
              report_path: item.report_path,
              docx_path: item.docx_path,
            },
          };
        });

        setHistory(databaseHistory);
      }
    } catch (error) {
      console.error("History loading error:", error);
    }
  };

  useEffect(() => {
    fetchResearchHistory();
  }, []);

  const completedAgentStatus = () =>
    Object.fromEntries(AGENTS.map((agent) => [agent.id, "completed"]));

  const makeDownloadName = (value) =>
    value
      .replace(/[^\w\s-]/g, "")
      .trim()
      .replace(/\s+/g, "_")
      .slice(0, 45) || "Research_Report";

  // ==========================================
  // UPDATE TOPIC RESEARCH AGENT PROGRESS
  // ==========================================

  const updateAgentProgress = (progress) => {
    setAgentStatus((previous) => {
      const updated = { ...previous };

      if (Array.isArray(progress.completed_agents)) {
        progress.completed_agents.forEach((agentId) => {
          if (updated[agentId] !== undefined) {
            updated[agentId] = "completed";
          }
        });
      }

      if (
        progress.current_agent &&
        updated[progress.current_agent] !== undefined &&
        progress.status !== "failed"
      ) {
        updated[progress.current_agent] = "processing";
      }

      if (
        progress.status === "failed" &&
        progress.current_agent &&
        updated[progress.current_agent] !== undefined
      ) {
        updated[progress.current_agent] = "failed";
      }

      if (progress.status === "completed" && !progress.current_agent) {
        AGENTS.forEach((agent) => {
          updated[agent.id] = "completed";
        });
      }

      return updated;
    });
  };

  // ==========================================
  // COMMON RESEARCH COMPLETION
  // ==========================================

  const finishResearch = (result, selectedInput, selectedMode) => {
    setResearchData(result);
    setActiveTopic(selectedInput);
    setActiveMode(selectedMode);
    setActiveResearchId(result.research_id || null);
    setAgentStatus(completedAgentStatus());
    setSourceSearch("");

    setHistory((previous) => [
      {
        id: result.research_id || Date.now(),
        topic: selectedInput,
        mode: selectedMode,
        date: new Date().toLocaleDateString(),
        data: result,
      },
      ...previous.filter(
        (item) =>
          !(item.topic === selectedInput && item.mode === selectedMode)
      ),
    ]);

    fetchResearchHistory();

    setDownloadName(makeDownloadName(selectedInput));

    setTimeout(() => {
      resultRef.current?.scrollIntoView({
        behavior: "smooth",
        block: "start",
      });
    }, 150);
  };

  // ==========================================
  // TOPIC RESEARCH — SSE STREAMING
  // ==========================================

  const handleTopicResearch = async (customTopic) => {
    const selectedTopic = (customTopic || topic).trim();

    if (!selectedTopic || loading) return;

    setTopic(selectedTopic);
    setActiveTopic(selectedTopic);
    setActiveMode("topic");
    setActiveResearchId(null);
    setMode("topic");
    setResearchData(null);
    setError("");
    setLoading(true);
    setSidebarOpen(false);

    setAgentStatus({
      ...INITIAL_AGENT_STATUS,
      research: "processing",
    });

    try {
      const response = await fetch(`${API_URL}/research/stream`, {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
          Accept: "text/event-stream",
        },
        body: JSON.stringify({ topic: selectedTopic }),
      });

      if (!response.ok) {
        let message = "Research request failed.";

        try {
          const errorData = await response.json();
          message = errorData.detail || message;
        } catch {
          // Keep default message.
        }

        throw new Error(message);
      }

      if (!response.body) {
        throw new Error("Streaming is not supported by this browser.");
      }

      const reader = response.body.getReader();
      const decoder = new TextDecoder();

      let buffer = "";
      let completedData = null;
      let streamError = null;

      const processEvent = (eventText) => {
        const dataLine = eventText
          .split(/\r?\n/)
          .find((line) => line.startsWith("data:"));

        if (!dataLine) return;

        const jsonText = dataLine.slice(5).trim();
        if (!jsonText) return;

        const event = JSON.parse(jsonText);

        if (event.type === "progress") {
          updateAgentProgress(event.data || {});
        }

        if (event.type === "completed") {
          completedData = event.data;
        }

        if (event.type === "error") {
          streamError =
            event.data?.message || "Research workflow failed.";
        }
      };

      while (true) {
        const { value, done } = await reader.read();

        if (done) break;

        buffer += decoder.decode(value, { stream: true });

        const events = buffer.split(/\r?\n\r?\n/);
        buffer = events.pop() || "";

        for (const eventText of events) {
          if (eventText.trim()) processEvent(eventText);
        }
      }

      buffer += decoder.decode();

      if (buffer.trim()) {
        processEvent(buffer);
      }

      if (streamError) throw new Error(streamError);

      if (!completedData) {
        throw new Error("The research workflow did not return a result.");
      }

      finishResearch(completedData, selectedTopic, "topic");
    } catch (err) {
      setError(
        err.message ||
          "Unable to connect to the research server. Please try again."
      );

      setAgentStatus((previous) => {
        const updated = { ...previous };

        const activeAgent = Object.keys(updated).find(
          (key) => updated[key] === "processing"
        );

        if (activeAgent) updated[activeAgent] = "failed";

        return updated;
      });
    } finally {
      setLoading(false);
    }
  };

  // ==========================================
  // WEBSITE RESEARCH — STANDARD API
  // ==========================================

  const handleWebsiteResearch = async (customUrl) => {
    const selectedUrl = (customUrl || websiteUrl).trim();

    if (!selectedUrl || loading) return;

    try {
      const parsedUrl = new URL(selectedUrl);

      if (!["http:", "https:"].includes(parsedUrl.protocol)) {
        throw new Error("Only HTTP and HTTPS website URLs are supported.");
      }

      if (!parsedUrl.hostname.includes(".")) {
        throw new Error("Please enter a valid website URL.");
      }
    } catch (err) {
      setError(err.message || "Please enter a valid website URL.");
      return;
    }

    setWebsiteUrl(selectedUrl);
    setActiveTopic(selectedUrl);
    setActiveMode("website");
    setActiveResearchId(null);
    setMode("website");
    setResearchData(null);
    setError("");
    setLoading(true);
    setSidebarOpen(false);

    setAgentStatus({
      ...INITIAL_AGENT_STATUS,
      research: "processing",
    });

    try {
      const response = await fetch(`${API_URL}/website-research`, {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({
          website_url: selectedUrl,
        }),
      });

      if (!response.ok) {
        let message = "Website research request failed.";

        try {
          const errorData = await response.json();
          message = errorData.detail || message;
        } catch {
          // Keep default error.
        }

        throw new Error(message);
      }

      const result = await response.json();

      if (result.status !== "success" || !result.summary) {
        throw new Error("Website research did not return a valid result.");
      }

      finishResearch(result, selectedUrl, "website");
    } catch (err) {
      setError(
        err.message ||
          "Unable to complete website research. Please try again."
      );

      setAgentStatus((previous) => {
        const updated = { ...previous };

        const activeAgent = Object.keys(updated).find(
          (key) => updated[key] === "processing"
        );

        if (activeAgent) updated[activeAgent] = "failed";

        return updated;
      });
    } finally {
      setLoading(false);
    }
  };

  // ==========================================
  // SUBMIT RESEARCH
  // ==========================================

  const handleSubmit = (event) => {
    event?.preventDefault();

    if (mode === "website") {
      handleWebsiteResearch();
    } else {
      handleTopicResearch();
    }
  };

  // ==========================================
  // NEW RESEARCH
  // ==========================================

  const handleNewResearch = () => {
    setTopic("");
    setWebsiteUrl("");
    setActiveTopic("");
    setResearchData(null);
    setActiveResearchId(null);
    setError("");
    setActiveMode(mode);
    setAgentStatus(INITIAL_AGENT_STATUS);
    setSourceSearch("");
    setSidebarOpen(false);

    setTimeout(() => inputRef.current?.focus(), 50);
  };

  // ==========================================
  // MODE CHANGE
  // ==========================================

  const changeMode = (newMode) => {
    if (loading) return;

    setMode(newMode);
    setError("");

    if (!activeTopic && !researchData) {
      setAgentStatus(INITIAL_AGENT_STATUS);
    }

    setTimeout(() => inputRef.current?.focus(), 50);
  };

  // ==========================================
  // OPEN DATABASE HISTORY ITEM
  // ==========================================

  const openHistoryItem = async (item) => {
    setActiveResearchId(item.id);

    setActiveTopic(item.topic);
    setActiveMode(item.mode || "topic");
    setMode(item.mode || "topic");
    setResearchData({
      ...item.data,
      research_id: item.id,
    });
    setError("");
    setSourceSearch("");

    if (item.mode === "website") {
      setWebsiteUrl(item.topic);
    } else {
      setTopic(item.topic);
    }

    setDownloadName(makeDownloadName(item.topic));
    setAgentStatus(completedAgentStatus());
    setSidebarOpen(false);
  };

  // ==========================================
  // INDIVIDUAL PDF DOWNLOAD
  // ==========================================

  const handleDownload = async () => {
    const cleanName = downloadName
      .trim()
      .replace(/[<>:"/\\|?*]/g, "")
      .replace(/\.pdf$/i, "")
      .replace(/\.docx$/i, "") || "Research_Report";

    if (!researchData || !activeResearchId) {
      setError(
        "Research history ID not found. Please select a research record again."
      );
      return;
    }

    setDownloading(true);
    setError("");

    try {
      const response = await fetch(
        `${API_URL}/research-history/${activeResearchId}/download`
      );

      if (!response.ok) {
        let message = "PDF download failed.";

        try {
          const errorData = await response.json();
          message = errorData.detail || message;
        } catch {
          // Keep default error.
        }

        throw new Error(message);
      }

      const blob = await response.blob();
      const blobUrl = window.URL.createObjectURL(blob);

      const link = document.createElement("a");
      link.href = blobUrl;
      link.download = `${cleanName}.pdf`;

      document.body.appendChild(link);
      link.click();
      link.remove();

      setTimeout(() => {
        window.URL.revokeObjectURL(blobUrl);
      }, 1500);
    } catch (err) {
      setError(err.message || "Unable to download the PDF.");
    } finally {
      setDownloading(false);
    }
  };

  // ==========================================
  // INDIVIDUAL WORD DOCUMENT DOWNLOAD
  // ==========================================

  const handleWordDownload = async () => {
    const cleanName = downloadName
      .trim()
      .replace(/[<>:"/\\|?*]/g, "")
      .replace(/\.docx$/i, "")
      .replace(/\.pdf$/i, "") || "Research_Report";

    if (!researchData || !activeResearchId) {
      setError(
        "Research history ID not found. Please select a research record again."
      );
      return;
    }

    setWordDownloading(true);
    setError("");

    try {
      const response = await fetch(
        `${API_URL}/research-history/${activeResearchId}/download-docx`
      );

      if (!response.ok) {
        let message = "Word document download failed.";

        try {
          const errorData = await response.json();
          message = errorData.detail || message;
        } catch {
          // Keep default error.
        }

        throw new Error(message);
      }

      const blob = await response.blob();
      const blobUrl = window.URL.createObjectURL(blob);

      const link = document.createElement("a");
      link.href = blobUrl;
      link.download = `${cleanName}.docx`;

      document.body.appendChild(link);
      link.click();
      link.remove();

      setTimeout(() => {
        window.URL.revokeObjectURL(blobUrl);
      }, 1500);
    } catch (err) {
      setError(err.message || "Unable to download the Word document.");
    } finally {
      setWordDownloading(false);
    }
  };

  // ==========================================
  // COPY SUMMARY
  // ==========================================

  const copySummary = async () => {
    if (!researchData?.summary) return;

    try {
      await navigator.clipboard.writeText(researchData.summary);
      setCopied(true);
      setTimeout(() => setCopied(false), 1800);
    } catch {
      setError("Unable to copy summary.");
    }
  };

  // ==========================================
  // RESULT DATA
  // ==========================================

  const summary =
    researchData?.summary ||
    researchData?.executive_summary ||
    researchData?.result ||
    "The research workflow has completed successfully.";

  const sourceCount = researchData?.source_count ?? 0;
  const totalWords = researchData?.total_words ?? null;

  const sources = Array.isArray(researchData?.sources)
    ? researchData.sources
    : [];

  const filteredSources = sources.filter((source) => {
    const search = sourceSearch.toLowerCase().trim();

    return (
      source.title?.toLowerCase().includes(search) ||
      source.url?.toLowerCase().includes(search)
    );
  });

  const completedCount = Object.values(agentStatus).filter(
    (status) => status === "completed"
  ).length;

  const workflowPercentage = Math.round(
    (completedCount / AGENTS.length) * 100
  );

  // ==========================================
  // AGENT STATUS UI
  // ==========================================

  const renderAgentStatus = (status) => {
    if (status === "completed") {
      return (
        <div className="agent-status-completed">
          <span className="agent-check-circle">
            <Icon name="check" size={13} />
          </span>
          <span>Completed</span>
        </div>
      );
    }

    if (status === "processing") {
      return (
        <div className="agent-status-processing">
          <span className="agent-status-spinner" />
          <span>Processing</span>
        </div>
      );
    }

    if (status === "failed") {
      return (
        <div className="agent-status-failed">
          <span className="agent-failed-circle">!</span>
          <span>Failed</span>
        </div>
      );
    }

    return (
      <div className="agent-status-waiting">
        <span className="agent-waiting-circle" />
        <span>Waiting</span>
      </div>
    );
  };

  // ==========================================
  // MAIN UI
  // ==========================================

  return (
    <div className="app-shell">
      {sidebarOpen && (
        <div
          className="mobile-overlay"
          onClick={() => setSidebarOpen(false)}
        />
      )}

      <aside className={`sidebar ${sidebarOpen ? "sidebar-open" : ""}`}>
        <div className="sidebar-header">
          <div className="brand">
            <div className="brand-logo">
              <span className="brand-logo-inner">
                <Icon name="spark" size={23} />
              </span>
            </div>

            <div className="brand-name">
              <strong>
                Research<span>AI</span>
              </strong>
              <small>INTELLIGENCE WORKSPACE</small>
            </div>
          </div>

          <button
            className="icon-button sidebar-close"
            onClick={() => setSidebarOpen(false)}
            aria-label="Close sidebar"
          >
            <Icon name="close" />
          </button>
        </div>

        <button className="new-research-btn" onClick={handleNewResearch}>
          <Icon name="plus" size={19} />
          <span>New Research</span>
          <span className="new-shortcut">⌘ K</span>
        </button>

        <div className="sidebar-nav">
          <div className="nav-label">WORKSPACE</div>

          <button
            className={`nav-item ${
              !activeTopic ? "nav-item-active" : ""
            }`}
            onClick={handleNewResearch}
          >
            <Icon name="message" />
            <span>Research Workspace</span>
          </button>

          <div className="history-header">
            <span className="nav-label">RECENT RESEARCH</span>
            <span className="history-count">{history.length}</span>
          </div>

          <div className="history-list">
            {history.length === 0 ? (
              <div className="history-empty">
                <Icon name="clock" size={17} />
                <span>Your research history will appear here.</span>
              </div>
            ) : (
              history.map((item) => (
                <button
                  key={item.id}
                  className={`history-item ${
                    activeResearchId === item.id
                      ? "history-item-active"
                      : ""
                  }`}
                  onClick={() => openHistoryItem(item)}
                  title={item.topic}
                >
                  <Icon
                    name={item.mode === "website" ? "globe" : "file"}
                    size={16}
                  />
                  <span>{item.topic}</span>
                </button>
              ))
            )}
          </div>
        </div>

        <div className="sidebar-bottom">
          <div className="system-card">
            <div className="system-card-top">
              <span className="online-dot" />
              <span>System Status</span>
              <strong>{loading ? "Running" : "Ready"}</strong>
            </div>
            <p>Research engine available</p>
          </div>

          <div className="sidebar-footer">
            <div className="footer-mark">R</div>
            <div>
              <strong>AI Research System</strong>
              <span>Version 2.3.0</span>
            </div>
            <span className="footer-status-dot" />
          </div>
        </div>
      </aside>

      <main className="main-area">
        <header className="topbar">
          <div className="topbar-left">
            <button
              className="icon-button menu-button"
              onClick={() => setSidebarOpen(true)}
              aria-label="Open sidebar"
            >
              <Icon name="menu" />
            </button>

            <div className="breadcrumb">
              <span>Workspace</span>
              <span className="breadcrumb-separator">/</span>
              <strong>
                {activeTopic
                  ? activeTopic.length > 36
                    ? `${activeTopic.slice(0, 36)}...`
                    : activeTopic
                  : "New Research"}
              </strong>
            </div>
          </div>

          <div className="topbar-right">
            <div className="api-status">
              <span className="online-dot" />
              API Connected
            </div>
            <div className="topbar-divider" />
            <div className="workspace-avatar">AI</div>
          </div>
        </header>

        <section className="workspace-content">
          <div className="content-inner">
            {!activeTopic && !researchData && !loading && (
              <section className="welcome-section">
                <div className="welcome-visual">
                  <div className="visual-orbit orbit-one" />
                  <div className="visual-orbit orbit-two" />
                  <div className="visual-orbit orbit-three" />

                  <div className="visual-core">
                    <div className="visual-core-glow" />
                    <Icon name="spark" size={38} />
                  </div>

                  <div className="visual-node node-one">
                    <Icon name="search" size={16} />
                  </div>

                  <div className="visual-node node-two">
                    <Icon name="chart" size={16} />
                  </div>

                  <div className="visual-node node-three">
                    <Icon name="shield" size={16} />
                  </div>
                </div>

                <div className="welcome-eyebrow">
                  <span className="eyebrow-line" />
                  INTELLIGENT RESEARCH WORKSPACE
                  <span className="eyebrow-line" />
                </div>

                <h1>
                  Research smarter.
                  <br />
                  <span>Discover deeper.</span>
                </h1>

                <p className="welcome-description">
                  Explore complex topics or analyze website content with an
                  intelligent multi-agent research workflow. Gather insights,
                  verify information and generate structured reports.
                </p>

                <div className="welcome-capabilities">
                  <div>
                    <Icon name="search" size={16} />
                    Topic Research
                  </div>
                  <span />
                  <div>
                    <Icon name="globe" size={16} />
                    Website Research
                  </div>
                  <span />
                  <div>
                    <Icon name="file" size={16} />
                    PDF & Word Reports
                  </div>
                </div>

                <div className="suggestion-heading">
                  <span>TRY A RESEARCH TOPIC</span>
                  <span className="suggestion-heading-line" />
                </div>

                <div className="suggestion-grid">
                  {SUGGESTIONS.map((item) => (
                    <button
                      key={item.title}
                      className="suggestion-card"
                      onClick={() => {
                        setMode("topic");
                        handleTopicResearch(item.text);
                      }}
                    >
                      <div className={`suggestion-icon icon-${item.icon}`}>
                        <Icon name={item.icon} size={19} />
                      </div>

                      <div className="suggestion-text">
                        <strong>{item.title}</strong>
                        <span>{item.text}</span>
                      </div>

                      <Icon name="arrow" size={16} />
                    </button>
                  ))}
                </div>
              </section>
            )}

            {(activeTopic || loading || researchData) && (
              <section className="conversation-section">
                <div className="user-query">
                  <div className="user-avatar">Y</div>

                  <div className="query-content">
                    <div className="query-label">
                      {activeMode === "website"
                        ? "WEBSITE UNDER RESEARCH"
                        : "YOUR RESEARCH TOPIC"}
                    </div>
                    <h2>{activeTopic}</h2>
                  </div>
                </div>

                <div className="assistant-response">
                  <div className="assistant-avatar">
                    <Icon name="spark" size={21} />
                  </div>

                  <div className="assistant-main">
                    <div className="assistant-heading">
                      <div>
                        <strong>Research Assistant</strong>
                        <span>
                          {activeMode === "website"
                            ? "Website intelligence engine"
                            : "Multi-agent intelligence engine"}
                        </span>
                      </div>

                      {researchData ? (
                        <div className="status-pill status-success">
                          <span />
                          Completed
                        </div>
                      ) : error ? (
                        <div className="status-pill status-error">
                          <span />
                          Failed
                        </div>
                      ) : (
                        <div className="status-pill status-running">
                          <span />
                          Processing
                        </div>
                      )}
                    </div>

                    {loading && (
                      <div className="processing-card">
                        <div className="processing-animation">
                          <div className="processing-spinner" />
                        </div>

                        <div>
                          <strong>
                            {activeMode === "website"
                              ? "Website research is in progress"
                              : "Research is in progress"}
                          </strong>
                          <p>
                            {activeMode === "website"
                              ? "The crawler and research pipeline are processing the website. Agent-level live progress is not available for this API yet."
                              : "Your research agents are working through the workflow one by one."}
                          </p>
                        </div>
                      </div>
                    )}

                    <div className="workflow-card">
                      <div className="section-title-row">
                        <div>
                          <span className="section-eyebrow">WORKFLOW</span>
                          <h3>Research pipeline</h3>
                        </div>

                        <span className="agent-total">
                          {String(completedCount).padStart(2, "0")} / 05 COMPLETED
                        </span>
                      </div>

                      <div className="workflow-progress-area">
                        <div className="workflow-progress-info">
                          <span>Overall progress</span>
                          <strong>{workflowPercentage}%</strong>
                        </div>

                        <div className="workflow-progress-track">
                          <div
                            className="workflow-progress-fill"
                            style={{ width: `${workflowPercentage}%` }}
                          />
                        </div>
                      </div>

                      <div className="workflow-list">
                        {AGENTS.map((agent, index) => {
                          const status = agentStatus[agent.id];

                          const description =
                            activeMode === "website" && index === 0
                              ? "Crawling website pages"
                              : agent.description;

                          return (
                            <div
                              className={`workflow-item ${
                                status === "completed"
                                  ? "workflow-completed"
                                  : status === "processing"
                                  ? "workflow-active"
                                  : status === "failed"
                                  ? "workflow-failed"
                                  : "workflow-waiting"
                              }`}
                              key={agent.id}
                            >
                              <div className="workflow-track">
                                <div className="workflow-node">
                                  {status === "completed" ? (
                                    <Icon name="check" size={16} />
                                  ) : status === "processing" ? (
                                    <span className="workflow-node-spinner" />
                                  ) : status === "failed" ? (
                                    "!"
                                  ) : (
                                    String(index + 1).padStart(2, "0")
                                  )}
                                </div>

                                {index !== AGENTS.length - 1 && (
                                  <div
                                    className={`workflow-connector ${
                                      status === "completed"
                                        ? "connector-completed"
                                        : ""
                                    }`}
                                  />
                                )}
                              </div>

                              <div className="workflow-agent">
                                <div className={`workflow-agent-icon agent-${index}`}>
                                  <Icon name={agent.icon} size={17} />
                                </div>

                                <div className="workflow-agent-info">
                                  <strong>{agent.name}</strong>
                                  <span>{description}</span>
                                </div>

                                <div className="workflow-agent-status">
                                  {renderAgentStatus(status)}
                                </div>
                              </div>
                            </div>
                          );
                        })}
                      </div>

                      <div className="workflow-bottom">
                        <span
                          className={
                            researchData
                              ? "completed-dot"
                              : error
                              ? "failed-dot"
                              : "running-dot"
                          }
                        />

                        {researchData
                          ? "All five workflow stages completed successfully"
                          : error
                          ? "Workflow stopped due to an error"
                          : activeMode === "website"
                          ? "Website research pipeline is running"
                          : `${completedCount} of 5 agents completed`}
                      </div>
                    </div>

                    {researchData && (
                      <div className="results-area" ref={resultRef}>
                        <div className="result-heading">
                          <div>
                            <span className="section-eyebrow">
                              RESEARCH OUTPUT
                            </span>
                            <h2>Research results</h2>
                            <p>
                              {activeMode === "website"
                                ? "Your website research report is ready."
                                : "Your research report is ready to review."}
                            </p>
                          </div>

                          <div className="result-complete-icon">
                            <Icon name="check" size={21} />
                          </div>
                        </div>

                        <div className="stats-grid">
                          <div className="stat-card">
                            <div className="stat-icon stat-blue">
                              <Icon name="globe" />
                            </div>
                            <div>
                              <span>Sources collected</span>
                              <strong>{sourceCount}</strong>
                            </div>
                          </div>

                          <div className="stat-card">
                            <div className="stat-icon stat-violet">
                              <Icon name="shield" />
                            </div>
                            <div>
                              <span>Workflow agents</span>
                              <strong>05</strong>
                            </div>
                          </div>

                          <div className="stat-card">
                            <div className="stat-icon stat-cyan">
                              <Icon name="file" />
                            </div>
                            <div>
                              <span>
                                {activeMode === "website"
                                  ? "Words extracted"
                                  : "Report status"}
                              </span>
                              <strong className="ready-text">
                                {activeMode === "website"
                                  ? totalWords?.toLocaleString() ?? "0"
                                  : "Ready"}
                              </strong>
                            </div>
                          </div>
                        </div>

                        {activeMode === "website" && (
                          <div className="sources-dashboard">
                            <div className="sources-dashboard-header">
                              <div>
                                <span className="section-eyebrow">
                                  WEBSITE INTELLIGENCE
                                </span>
                                <h3>Source Explorer</h3>
                                <p>
                                  Explore all pages collected during website
                                  crawling.
                                </p>
                              </div>

                              <div className="sources-count-badge">
                                <Icon name="globe" size={16} />
                                {sources.length} Sources
                              </div>
                            </div>

                            <div className="website-overview">
                              <div className="website-overview-item">
                                <div className="overview-icon">
                                  <Icon name="globe" size={20} />
                                </div>
                                <div>
                                  <span>Total Pages Crawled</span>
                                  <strong>{sourceCount.toLocaleString()}</strong>
                                </div>
                              </div>

                              <div className="website-overview-item">
                                <div className="overview-icon">
                                  <Icon name="file" size={20} />
                                </div>
                                <div>
                                  <span>Total Words Extracted</span>
                                  <strong>{totalWords?.toLocaleString() ?? 0}</strong>
                                </div>
                              </div>

                              <div className="website-overview-item">
                                <div className="overview-icon">
                                  <Icon name="check" size={20} />
                                </div>
                                <div>
                                  <span>Available Sources</span>
                                  <strong>{sources.length}</strong>
                                </div>
                              </div>
                            </div>

                            <div className="sources-list-card">
                              <div className="sources-list-header">
                                <div>
                                  <strong>Collected Web Pages</strong>
                                  <span>
                                    {filteredSources.length} of {sources.length} pages
                                  </span>
                                </div>

                                <div className="sources-search">
                                  <Icon name="search" size={16} />
                                  <input
                                    type="text"
                                    placeholder="Search sources..."
                                    value={sourceSearch}
                                    onChange={(e) =>
                                      setSourceSearch(e.target.value)
                                    }
                                  />
                                </div>
                              </div>

                              <div className="sources-list">
                                {filteredSources.length === 0 ? (
                                  <div className="sources-empty">
                                    No matching sources found.
                                  </div>
                                ) : (
                                  filteredSources.map((source, index) => {
                                    let validUrl = false;

                                    try {
                                      const parsed = new URL(source.url);
                                      validUrl = [
                                        "http:",
                                        "https:",
                                      ].includes(parsed.protocol);
                                    } catch {
                                      validUrl = false;
                                    }

                                    return (
                                      <div
                                        className="source-item"
                                        key={`${source.url}-${index}`}
                                      >
                                        <div className="source-number">
                                          {String(index + 1).padStart(2, "0")}
                                        </div>

                                        <div className="source-details">
                                          <strong title={source.title}>
                                            {source.title || "Untitled Page"}
                                          </strong>

                                          {validUrl ? (
                                            <a
                                              href={source.url}
                                              target="_blank"
                                              rel="noopener noreferrer"
                                              className="source-url"
                                            >
                                              {source.url}
                                              <Icon name="arrow" size={13} />
                                            </a>
                                          ) : (
                                            <span className="source-url">
                                              Invalid source URL
                                            </span>
                                          )}
                                        </div>

                                        <div className="source-word-count">
                                          <strong>
                                            {Number(
                                              source.word_count || 0
                                            ).toLocaleString()}
                                          </strong>
                                          <span>Words</span>
                                        </div>

                                        {validUrl && (
                                          <a
                                            className="source-open-button"
                                            href={source.url}
                                            target="_blank"
                                            rel="noopener noreferrer"
                                            aria-label="Open source page"
                                            title="Open original page"
                                          >
                                            <Icon name="arrow" size={17} />
                                          </a>
                                        )}
                                      </div>
                                    );
                                  })
                                )}
                              </div>

                              <div className="sources-list-footer">
                                <Icon name="shield" size={14} />
                                Sources collected from the original website.
                              </div>
                            </div>
                          </div>
                        )}

                        <div className="summary-card">
                          <div className="summary-header">
                            <div className="summary-title">
                              <div className="summary-icon">
                                <Icon name="spark" size={19} />
                              </div>

                              <div>
                                <strong>Executive Summary</strong>
                                <span>AI-generated research overview</span>
                              </div>
                            </div>

                            <button
                              className="copy-button"
                              onClick={copySummary}
                              title="Copy summary"
                            >
                              <Icon name="copy" size={15} />
                              {copied ? "Copied" : "Copy"}
                            </button>
                          </div>

                          <div className="summary-body">{summary}</div>
                        </div>

                        {/* =====================================
                            PDF AND WORD DOWNLOAD CARD
                        ====================================== */}

                        <div className="download-card">
                          <div className="download-top">
                            <div className="pdf-symbol">
                              <Icon name="pdf" size={25} />
                              <span>PDF</span>
                            </div>

                            <div className="download-description">
                              <strong>Your research report is ready</strong>
                              <span>
                                Download your report as PDF or editable Word document.
                              </span>
                            </div>

                            <div className="pdf-ready-badge">
                              <Icon name="check" size={13} />
                              Ready
                            </div>
                          </div>

                          <div className="download-divider" />

                          <label
                            className="download-label"
                            htmlFor="download-name"
                          >
                            CUSTOM FILE NAME
                          </label>

                          <div className="download-input-row">
                            <div className="filename-input">
                              <Icon name="file" size={17} />

                              <input
                                id="download-name"
                                type="text"
                                value={downloadName}
                                onChange={(e) =>
                                  setDownloadName(e.target.value)
                                }
                                placeholder="Enter report name"
                                maxLength={80}
                              />

                              <span>PDF / DOCX</span>
                            </div>
                          </div>

                          <div className="download-actions">
                            <button
                              className="download-button"
                              onClick={handleDownload}
                              disabled={downloading || !activeResearchId}
                            >
                              {downloading ? (
                                <span className="button-spinner" />
                              ) : (
                                <Icon name="download" size={17} />
                              )}

                              {downloading
                                ? "Preparing..."
                                : "Download PDF"}
                            </button>

                            {/* UPDATED WORD DOWNLOAD BUTTON */}

                            <button
                              className="download-button word-download-button"
                              onClick={handleWordDownload}
                              disabled={
                                wordDownloading ||
                                !activeResearchId ||
                                !(
                                  researchData?.docx_path ||
                                  researchData?.docx_download_url
                                )
                              }
                              title={
                                !(
                                  researchData?.docx_path ||
                                  researchData?.docx_download_url
                                )
                                  ? "Word report is not available for this record."
                                  : "Download Word document"
                              }
                            >
                              {wordDownloading ? (
                                <span className="button-spinner" />
                              ) : (
                                <Icon name="download" size={17} />
                              )}

                              {wordDownloading
                                ? "Preparing..."
                                : "Download Word"}
                            </button>
                          </div>

                          <div className="download-footnote">
                            <Icon name="shield" size={13} />
                            Your report is generated by the research system.
                          </div>
                        </div>
                      </div>
                    )}
                  </div>
                </div>
              </section>
            )}

            {error && (
              <div className="error-message">
                <div className="error-symbol">!</div>

                <div>
                  <strong>Something went wrong</strong>
                  <p>{error}</p>
                </div>

                <button onClick={() => setError("")}>
                  <Icon name="close" size={17} />
                </button>
              </div>
            )}
          </div>
        </section>

        <footer className="composer-area">
          <form className="composer" onSubmit={handleSubmit}>
            <div className="research-mode-selector">
              <button
                type="button"
                className={`research-mode-button ${
                  mode === "topic" ? "research-mode-active" : ""
                }`}
                onClick={() => changeMode("topic")}
                disabled={loading}
              >
                <Icon name="search" size={16} />
                Topic Research
              </button>

              <button
                type="button"
                className={`research-mode-button ${
                  mode === "website" ? "research-mode-active" : ""
                }`}
                onClick={() => changeMode("website")}
                disabled={loading}
              >
                <Icon name="globe" size={16} />
                Website Research
              </button>
            </div>

            <div className="composer-input-wrap">
              <div className="composer-spark">
                <Icon
                  name={mode === "website" ? "globe" : "spark"}
                  size={19}
                />
              </div>

              <input
                ref={inputRef}
                type={mode === "website" ? "url" : "text"}
                value={mode === "website" ? websiteUrl : topic}
                onChange={(e) =>
                  mode === "website"
                    ? setWebsiteUrl(e.target.value)
                    : setTopic(e.target.value)
                }
                placeholder={
                  mode === "website"
                    ? "Enter website URL (e.g. https://docs.python.org/3/)"
                    : "Ask anything you want to research..."
                }
                disabled={loading}
              />

              <button
                className="send-button"
                type="submit"
                disabled={
                  loading ||
                  !(mode === "website" ? websiteUrl.trim() : topic.trim())
                }
                aria-label="Start research"
              >
                {loading ? (
                  <span className="button-spinner" />
                ) : (
                  <Icon name="send" size={18} />
                )}
              </button>
            </div>

            <div className="composer-footer">
              <span>
                <span className="composer-status-dot" />
                {mode === "website"
                  ? "Website crawling and multi-agent analysis"
                  : "Multi-agent research enabled"}
              </span>

              <span>
                AI-generated results may require verification
              </span>
            </div>
          </form>
        </footer>
      </main>
    </div>
  );
}

export default App;