import { useEffect, useRef, useState } from "react";
import { sendChat } from "./api";

const MOODS = [
  { id: "happy", label: "Happy", face: "😄" },
  { id: "sad", label: "Sad", face: "😢" },
  { id: "angry", label: "Angry", face: "😠" },
  { id: "romantic", label: "Romantic", face: "😍" },
];

export default function App({ initialMood, onHome }) {
  const [mood, setMood] = useState(initialMood);
  const [messages, setMessages] = useState([]);
  const [text, setText] = useState("");
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");
  const end = useRef(null);

  useEffect(() => {
    end.current?.scrollIntoView();
  }, [messages, loading]);

  function chooseMood(id) {
    if (id === mood) return;
    setMood(id);
    setMessages([]); // fresh chat, so the old tone doesn't carry over
    setError("");
  }

  async function handleSubmit(e) {
    e.preventDefault();
    const content = text.trim();
    if (!content || loading) return;
    const next = [...messages, { role: "user", content }];
    setMessages(next);
    setText("");
    setError("");
    setLoading(true);
    try {
      const reply = await sendChat(mood, next);
      setMessages([...next, { role: "assistant", content: reply }]);
    } catch (err) {
      setMessages(messages);
      setText(content);
      setError(err.message);
    } finally {
      setLoading(false);
    }
  }

  return (
    <main className={`app ${mood}`}>
      <header>
        <div className="topbar">
          <strong>MoodBot</strong>
          <button onClick={onHome}>Home</button>
        </div>
        <h1>How should I feel?</h1>
        <div className="moods">
          {MOODS.map((m) => (
            <button key={m.id} aria-pressed={mood === m.id} disabled={loading} onClick={() => chooseMood(m.id)}>
              <span>{m.face}</span> {m.label}
            </button>
          ))}
        </div>
      </header>
      <section className="chat" aria-live="polite">
        {messages.length === 0 && <p className="hint">Pick a mood and say something.</p>}
        {messages.map((m, i) => (
          <p key={i} className={`msg ${m.role}`}>{m.content}</p>
        ))}
        {loading && <p className="msg assistant">Thinking…</p>}
        <div ref={end} />
      </section>
      {error && <p role="alert">{error}</p>}
      <form onSubmit={handleSubmit}>
        <input value={text} onChange={(e) => setText(e.target.value)} placeholder="Type a message" aria-label="Message" />
        <button disabled={loading || !text.trim()}>Send</button>
      </form>
    </main>
  );
}