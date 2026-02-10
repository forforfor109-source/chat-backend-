// Replace with your backend URL
const BACKEND_URL = "https://your-backend-url.onrender.com";

const chatBox = document.getElementById("chat-box");
const userInput = document.getElementById("user-input");
const sendBtn = document.getElementById("send-btn");

function addMessage(text, isUser) {
    const div = document.createElement("div");
    div.className = `message ${isUser ? "user-message" : "bot-message"}`;
    div.textContent = text;
    chatBox.appendChild(div);
    chatBox.scrollTop = chatBox.scrollHeight;
}

async function sendMessage() {
    const message = userInput.value.trim();
    if (!message) return;

    addMessage(message, true);
    userInput.value = "";

    const typing = document.createElement("div");
    typing.className = "message bot-message";
    typing.id = "typing";
    typing.textContent = "Typing...";
    chatBox.appendChild(typing);

    try {
        const response = await fetch(`${BACKEND_URL}/chat`, {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ message })
        });

        const data = await response.json();
        typing.remove();

        addMessage(
            data.reply || "Yaar kuch issue aa gaya, dobara try karo.",
            false
        );

    } catch (err) {
        typing.remove();
        addMessage("Connection issue hai. Backend check karo.", false);
        console.error(err);
    }
}

sendBtn.addEventListener("click", sendMessage);
userInput.addEventListener("keydown", e => {
    if (e.key === "Enter") sendMessage();
});

addMessage("Salam! Main tumhara desi friend hoon 😊", false);
