import { useState } from "react";
import "./App.css";

function App() {
  const [message, setMessage] = useState("");
  const [response, setResponse] = useState("");
  const [loading, setLoading] = useState(false);

  const sendMessage = async () => {
    if (!message.trim()) {
      alert("Please enter your travel details.");
      return;
    }

    setLoading(true);
    setResponse("");

    try {
      const res = await fetch("http://127.0.0.1:8000/chat", {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({
          message: message,
        }),
      });

      const data = await res.json();
      setResponse(data.response);
    } catch (error) {
      setResponse("❌ Unable to connect to backend.");
    }

    setLoading(false);
  };

  return (
    <div className="container">

      <h1>🛡 SafePath AI</h1>

      <p className="subtitle">
        AI Powered Women's Travel Safety Assistant
      </p>

      <textarea
        placeholder="Example: I am walking alone from Delhi Railway Station at 11 PM."
        value={message}
        onChange={(e) => setMessage(e.target.value)}
      />

      <button onClick={sendMessage}>
        Analyze Safety
      </button>

      {loading && (
        <div className="loading">
          🔄 Analyzing your journey...
        </div>
      )}

      {response && (
        <div className="result">
          <pre>{response}</pre>
        </div>
      )}

    </div>
  );
}

export default App;
