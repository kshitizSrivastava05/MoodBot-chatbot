import { useState } from "react";
import ReactDOM from "react-dom/client";
import App from "./App.jsx";
import Landing from "./Landing.jsx";
import "./App.css";

function Root() {
  const [mood, setMood] = useState(null);
  return mood ? <App initialMood={mood} onHome={() => setMood(null)} /> : <Landing onStart={setMood} />;
}

ReactDOM.createRoot(document.getElementById("root")).render(<Root />);