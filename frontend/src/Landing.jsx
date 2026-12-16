const MOODS = [
  { id: "happy", face: "😄", line: "Jokes with every answer." },
  { id: "sad", face: "😢", line: "Everything is a little bleak." },
  { id: "angry", face: "😠", line: "Impatient, and ready to roast you." },
  { id: "romantic", face: "😍", line: "Flirty, cheesy pickup lines." },
];

export default function Landing({ onStart }) {
  return (
    <main className="landing">
      <h1>MoodBot</h1>
      <p>One chatbot, four moods. Ask anything. The mood you pick decides how it answers.</p>
      <div className="cards">
        {MOODS.map((m) => (
          <button key={m.id} className={m.id} onClick={() => onStart(m.id)}>
            <span>{m.face}</span>
            <strong>Chat with {m.id} bot</strong>
            <small>{m.line}</small>
          </button>
        ))}
      </div>
    </main>
  );
}