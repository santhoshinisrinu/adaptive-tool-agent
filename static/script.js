const API_URL = "";

const chatMessages = document.getElementById("chatMessages");
const messageInput = document.getElementById("messageInput");
const sendBtn = document.getElementById("sendBtn");
const toolsList = document.getElementById("toolsList");
const connectionStatus = document.getElementById("connectionStatus");
const welcomeScreen = document.getElementById("welcomeScreen");


// Display a message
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


// Send message to backend
async function sendMessage(message = null) {
    const userMessage = (message || messageInput.value).trim();

    if (!userMessage || sendBtn.disabled) return;

    welcomeScreen?.remove();

    addMessage(userMessage, "user");

    messageInput.value = "";
    messageInput.style.height = "auto";
    sendBtn.disabled = true;

    const loading = document.createElement("div");
    loading.className = "message assistant";
    loading.textContent = "Adaptive AI is thinking...";
    loading.id = "loadingMessage";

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

    } catch (error) {
        loading.remove();

        addMessage(
            "Unable to connect to the backend. Please check whether the server is running.",
            "assistant"
        );

        console.error(error);

    } finally {
        sendBtn.disabled = false;
        messageInput.focus();
    }
}


// Format tool results
function formatResult(result) {
    if (typeof result === "object" && result !== null) {
        return JSON.stringify(result, null, 2);
    }

    return String(result);
}


// Load available tools
async function loadTools() {
    try {
        const response = await fetch(`${API_URL}/tools`);

        if (!response.ok) {
            throw new Error("Unable to load tools");
        }

        const data = await response.json();

        toolsList.innerHTML = "";

        data.available_tools.forEach(tool => {
            const item = document.createElement("div");
            item.className = "tool-item";
            item.textContent = `✦ ${tool.name}`;
            item.title = tool.description;

            toolsList.appendChild(item);
        });

    } catch (error) {
        toolsList.textContent = "Tools unavailable";
        console.error(error);
    }
}


// Check backend connection
async function checkConnection() {
    try {
        const response = await fetch(`${API_URL}/health`);

        if (!response.ok) {
            throw new Error("Backend unavailable");
        }

        connectionStatus.textContent = "● Backend Connected";
        connectionStatus.style.color = "#9bd9b0";

    } catch (error) {
        connectionStatus.textContent = "● Backend Disconnected";
        connectionStatus.style.color = "#ff8e8e";
    }
}


// Load conversation history
async function loadHistory() {
    try {
        const response = await fetch(`${API_URL}/history`);

        if (!response.ok) {
            throw new Error("Unable to load history");
        }

        const data = await response.json();

        if (data.history.length > 0) {
            welcomeScreen?.remove();

            data.history.forEach(conversation => {
                addMessage(conversation.user, "user");

                const assistant = conversation.assistant;

                if (assistant.status === "success") {
                    addMessage(
                        formatResult(assistant.result),
                        "assistant",
                        assistant.selected_tool
                    );
                } else {
                    addMessage(
                        assistant.message || "Request failed",
                        "assistant"
                    );
                }
            });
        }

    } catch (error) {
        console.error("History loading error:", error);
    }
}


// Clear conversation
async function clearChat() {
    if (!confirm("Are you sure you want to clear the conversation?")) {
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
                <p>Ask me anything. I'll intelligently select the right tool to complete your task.</p>
            </div>
        `;

    } catch (error) {
        alert("Unable to clear conversation. Please try again.");
        console.error(error);
    }
}


// Button events
sendBtn.addEventListener("click", () => sendMessage());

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

document.getElementById("clearChatBtn")
    .addEventListener("click", clearChat);

document.getElementById("newChatBtn")
    .addEventListener("click", clearChat);


// Suggestion buttons
document.querySelectorAll(".suggestion").forEach(button => {
    button.addEventListener("click", () => {
        sendMessage(button.dataset.message);
    });
});


// Initialize application
loadTools();
checkConnection();
loadHistory();