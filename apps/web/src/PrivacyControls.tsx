import { useState } from "react";

type Task = { id: number; title: string; completed: boolean };

export default function PrivacyControls({ tasks, onClear }: { tasks: Task[]; onClear: () => void }) {
  const [message, setMessage] = useState("");

  function exportTasks() {
    const payload = {
      format: "dainik-sahayak-local-task-export",
      version: 1,
      exportedAt: new Date().toISOString(),
      scope: "This browser's local dashboard tasks only; not a full account export.",
      tasks
    };
    const blob = new Blob([JSON.stringify(payload, null, 2)], { type: "application/json" });
    const url = URL.createObjectURL(blob);
    const link = document.createElement("a");
    link.href = url;
    link.download = "dainik-sahayak-local-tasks.json";
    link.click();
    URL.revokeObjectURL(url);
    setMessage("Local task export prepared. Keep the downloaded file private.");
  }

  function clearTasks() {
    if (!window.confirm("Delete all dashboard tasks saved in this browser on this device? This cannot be undone.")) return;
    onClear();
    setMessage("Dashboard tasks cleared from this browser's local store.");
  }

  return <section id="privacy-controls" className="panel privacy-panel" aria-labelledby="privacy-controls-title">
    <div className="panel-heading"><div><p className="eyebrow">SHARED PLATFORM · CAPABILITY 17</p><h2 id="privacy-controls-title">Local data controls</h2></div></div>
    <p className="leave-description">Export or delete this browser's dashboard task list. These controls do not export or delete an account, server data, uploaded documents or other module records.</p>
    <div className="privacy-actions">
      <button type="button" onClick={exportTasks} disabled={tasks.length === 0}>Export local tasks</button>
      <button type="button" className="privacy-delete" onClick={clearTasks} disabled={tasks.length === 0}>Delete local tasks</button>
    </div>
    <p className="demo-note" role="status" aria-live="polite">{message || "Local-only controls · no server account or cloud records are affected."}</p>
  </section>;
}
