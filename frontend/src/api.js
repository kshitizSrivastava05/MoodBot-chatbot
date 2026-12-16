export async function sendChat(mood, messages) {
  const res = await fetch("/api/chat", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ mood, messages }),
  });
  if (res.status === 429) {
    throw new Error((await res.json()).detail);
  }
  if (!res.ok) {
    throw new Error("No reply. Check that the backend is running, then send again.");
  }
  return (await res.json()).reply;
}
