// ==========================================
// ADAPTIVE AI - FRONTEND JAVASCRIPT
// ==========================================

const API_URL = "";

// DOM ELEMENTS
const chatMessages = document.getElementById("chatMessages");
const messageInput = document.getElementById("messageInput");
const sendBtn = document.getElementById("sendBtn");
const toolsList = document.getElementById("toolsList");
const connectionStatus = document.getElementById("connectionStatus");

let availableTools = [];
let conversationHistory = [];

// ==========================================
// PAGE NAVIGATION
// ==========================================

const pageTitles = {
    dashboard: "Dashboard",
    assistant: "AI Assistant",
    tools: "Available Tools",
    workflow: "How It Works",
    history: "Chat History",
    settings: "Settings"
};

function showPage(pageName) {
    document.querySelectorAll(".page").forEach(page => {
        page.classList.remove("active");
    });

    document.querySelectorAll(".menu-item").forEach(item => {
        item.classList.remove("active");
    });

    const selectedPage = document.getElementById(`${pageName}Page`);

    if (!selectedPage) {
        console.error("Page not found:", pageName);
        return;
    }

    selectedPage.classList.add("active");

    const navItem = document.querySelector(
        `.menu-item[href="#${pageName}Page"]`
    );

    if (navItem) {
        navItem.classList.add("active");
    }

    // Update page heading
    const heading = document.querySelector(".topbar h2");

    if (heading) {
        heading.textContent = pageTitles[pageName] || "Adaptive AI";
    }

    // Show Clear Chat only on assistant page
    const clearChatBtn = document.getElementById("clearChatBtn");

    if (clearChatBtn) {
        clearChatBtn.style.display =
            pageName === "assistant" ? "block" : "none";
    }

    // Load page-specific information
    if (pageName === "history") {
        loadHistory();
    }

    if (pageName === "settings") {
        updateSettings();
    }
}


// Sidebar navigation
document.querySelectorAll(".menu-item").forEach(item => {
    item.addEventListener("click", event => {
        event.preventDefault();

        const pageName = item.getAttribute("href")
            .replace("#", "")
            .replace("Page", "");

        showPage(pageName);
    });
});


// Dashboard navigation buttons
document.querySelectorAll(".primary-btn").forEach(button => {
    button.addEventListener("click", event => {
        event.preventDefault();
        showPage("assistant");
    });
});


// ==========================================
// CHAT MESSAGE DISPLAY
// ==========================================

function addMessage(text, sender, tool = null) {
    const message = document.createElement("div");

    message.className = `message ${sender}`;

    const avatar = document.createElement("div");
    avatar.className = "avatar";
    avatar.textContent = sender === "user" ? "U" : "✦";

    const content = document.createElement("div");
    content.className = "message-content";

    const textElement = document.createElement("div");
    textElement.textContent = text;

    content.appendChild(textElement);

    if (tool) {
        const badge = document.createElement("div");
        badge.className = "tool-badge";
        badge.textContent = `Tool selected: ${tool}`;

        content.appendChild(badge);
    }

    message.appendChild(avatar);
    message.appendChild(content);

    chatMessages.appendChild(message);

    chatMessages.scrollTop = chatMessages.scrollHeight;
}


// ==========================================
// FORMAT RESULTS
// ==========================================

function formatResult(result) {
    if (typeof result === "object" && result !== null) {
        return JSON.stringify(result, null, 2);
    }

    return String(result);
}


// ==========================================
// SEND MESSAGE TO BACKEND
// ==========================================

async function sendMessage(message = null) {
    const userMessage = (
        message !== null ? message : messageInput.value
    ).trim();

    if (!userMessage || sendBtn.disabled) {
        return;
    }

    showPage("assistant");

    document.getElementById("welcomeScreen")?.remove();

    addMessage(userMessage, "user");

    messageInput.value = "";
    messageInput.style.height = "auto";

    sendBtn.disabled = true;

    const loading = document.createElement("div");
    loading.className = "message assistant";
    loading.id = "loadingMessage";
    loading.textContent = "✦ Adaptive AI is thinking...";

    chatMessages.appendChild(loading);

    chatMessages.scrollTop = chatMessages.scrollHeight;

    try {
        const response = await fetch(`${API_URL}/chat`, {
            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify({
                message: userMessage
            })
        });

        if (!response.ok) {
            throw new Error(`Server error: ${response.status}`);
        }

        const data = await response.json();

        loading.remove();

        if (data.status === "success") {
            addMessage(
                formatResult(data.result),
                "assistant",
                data.selected_tool
            );
        } else {
            addMessage(
                data.message || "Something went wrong.",
                "assistant"
            );
        }

        loadHistory();

    } catch (error) {
        loading.remove();

        addMessage(
            "Unable to connect to the backend. Please check whether the server is running.",
            "assistant"
        );

        console.error("Chat error:", error);

    } finally {
        sendBtn.disabled = false;
        messageInput.focus();
    }
}


// ==========================================
// CHAT INPUT EVENTS
// ==========================================

sendBtn.addEventListener("click", () => {
    sendMessage();
});


messageInput.addEventListener("keydown", event => {
    if (event.key === "Enter" && !event.shiftKey) {
        event.preventDefault();
        sendMessage();
    }
});


messageInput.addEventListener("input", () => {
    messageInput.style.height = "auto";

    messageInput.style.height =
        `${messageInput.scrollHeight}px`;
});


// ==========================================
// SUGGESTION BUTTONS
// ==========================================

function attachSuggestionEvents() {
    document.querySelectorAll(".suggestion").forEach(button => {
        button.addEventListener("click", () => {
            sendMessage(button.dataset.message);
        });
    });
}

attachSuggestionEvents();


// ==========================================
// LOAD AVAILABLE TOOLS
// ==========================================

async function loadTools() {
    try {
        const response = await fetch(`${API_URL}/tools`);

        if (!response.ok) {
            throw new Error("Unable to load tools");
        }

        const data = await response.json();

        availableTools = data.available_tools || [];

        renderToolExplorer();

    } catch (error) {
        if (toolsList) {
            toolsList.innerHTML = "<p>Tools unavailable.</p>";
        }

        console.error("Tools error:", error);
    }
}


// ==========================================
// TOOL EXPLORER
// ==========================================

function renderToolExplorer() {
    if (!toolsList) return;

    const descriptions = {
        calculator: {
            icon: "🧮",
            description: "Perform mathematical calculations using natural language."
        },

        text_analyzer: {
            icon: "📝",
            description: "Analyze text and calculate words, characters and sentences."
        },

        greeting: {
            icon: "👋",
            description: "Generate friendly greeting responses."
        },

        uppercase: {
            icon: "🔠",
            description: "Convert text into uppercase letters."
        },

        email_validator: {
            icon: "✉️",
            description: "Validate email address formats."
        }
    };

    toolsList.innerHTML = "";

    availableTools.forEach(tool => {
        const details = descriptions[tool.name] || {
            icon: "⚙️",
            description: tool.description || "An available Adaptive AI tool."
        };

        const card = document.createElement("div");
        card.className = "tool-card";

        const icon = document.createElement("div");
        icon.className = "feature-icon";
        icon.textContent = details.icon;

        const heading = document.createElement("h3");
        heading.textContent = tool.name.replaceAll("_", " ");

        const description = document.createElement("p");
        description.textContent =
            tool.description || details.description;

        const code = document.createElement("code");
        code.textContent = `Tool: ${tool.name}`;

        card.append(icon, heading, description, code);

        toolsList.appendChild(card);
    });
}


// ==========================================
// BACKEND CONNECTION
// ==========================================

async function checkConnection() {
    try {
        const response = await fetch(`${API_URL}/health`);

        if (!response.ok) {
            throw new Error("Backend unavailable");
        }

        connectionStatus.textContent = "● Backend Connected";
        connectionStatus.style.color = "#42d6a4";

    } catch (error) {
        connectionStatus.textContent = "● Backend Disconnected";
        connectionStatus.style.color = "#ff7777";

        console.error("Connection error:", error);
    }
}


// ==========================================
// CHAT HISTORY
// ==========================================

async function loadHistory() {
    const historyList = document.getElementById("historyList");

    if (!historyList) return;

    try {
        const response = await fetch(`${API_URL}/history`);

        if (!response.ok) {
            throw new Error("Unable to load history");
        }

        const data = await response.json();

        conversationHistory = data.history || [];

        historyList.innerHTML = "";

        if (conversationHistory.length === 0) {
            historyList.innerHTML = `
                <p>No conversations yet. Start chatting with Adaptive AI!</p>
            `;

            return;
        }

        conversationHistory.slice().reverse().forEach(conversation => {
            const card = document.createElement("div");
            card.className = "history-entry";

            card.style.padding = "15px";
            card.style.borderBottom = "1px solid var(--border)";

            const userText = document.createElement("h3");

            userText.textContent =
                conversation.user || "User conversation";

            userText.style.fontSize = "13px";
            userText.style.marginBottom = "9px";

            const assistantText = document.createElement("p");

            const assistant = conversation.assistant || {};

            assistantText.textContent =
                assistant.status === "success"
                    ? formatResult(assistant.result)
                    : assistant.message || "Response unavailable";

            assistantText.style.fontSize = "12px";
            assistantText.style.color = "var(--muted)";

            card.append(userText, assistantText);

            historyList.appendChild(card);
        });

    } catch (error) {
        historyList.textContent =
            "Unable to load conversation history.";

        console.error("History error:", error);
    }
}


// ==========================================
// CLEAR CHAT
// ==========================================

async function clearChat() {
    if (!confirm("Are you sure you want to clear the conversation history?")) {
        return;
    }

    try {
        const response = await fetch(`${API_URL}/history`, {
            method: "DELETE"
        });

        if (!response.ok) {
            throw new Error("Unable to clear history");
        }

        chatMessages.innerHTML = `
            <div class="welcome-screen" id="welcomeScreen">

                <div class="welcome-icon">✦</div>

                <h1>Welcome to Adaptive Tool Agent</h1>

                <p>
                    Ask me anything. I'll intelligently select
                    the right tool to complete your task.
                </p>

                <div class="suggestions">

                    <button class="suggestion"
                        data-message="Calculate 25 + 75">
                        🧮 Calculate 25 + 75
                    </button>

                    <button class="suggestion"
                        data-message="Analyze this text: Artificial intelligence is transforming technology.">
                        📝 Analyze text
                    </button>

                    <button class="suggestion"
                        data-message="Validate example@gmail.com">
                        ✉ Validate an email
                    </button>

                    <button class="suggestion"
                        data-message="Hello">
                        👋 Say hello
                    </button>

                </div>

            </div>
        `;

        attachSuggestionEvents();

        await loadHistory();

    } catch (error) {
        alert("Unable to clear conversation. Please try again.");

        console.error("Clear chat error:", error);
    }
}


// ==========================================
// SETTINGS
// ==========================================

function updateSettings() {
    const settingsConnection =
        document.getElementById("settingsConnectionStatus");

    if (settingsConnection) {
        settingsConnection.textContent =
            `Backend: ${connectionStatus.textContent}`;
    }
}


// ==========================================
// NEW CONVERSATION
// ==========================================

document.getElementById("newChatBtn").addEventListener("click", () => {
    showPage("assistant");

    clearChat();
});


// ==========================================
// CLEAR CHAT BUTTON
// ==========================================

document.getElementById("clearChatBtn").addEventListener("click", () => {
    clearChat();
});


// ==========================================
// INITIALIZE APPLICATION
// ==========================================

async function initializeApp() {
    showPage("dashboard");

    await Promise.all([
        loadTools(),
        checkConnection(),
        loadHistory()
    ]);
}

initializeApp();