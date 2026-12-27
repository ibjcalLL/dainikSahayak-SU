import { useState } from "react";
import { buildLocalTaskExport } from "./localTaskExport";

type Task = { id: number; title: string; completed: boolean };

export default function PrivacyControls({ tasks, onClear }: { tasks: Task[]; onClear: () => void }) {
  const [message, setMessage] = useState("");

  function exportTasks() {
    try {
      const payload = buildLocalTaskExport(tasks);
      const blob = new Blob([JSON.stringify(payload, null, 2)], { type: "application/json" });
      const url = URL.createObjectURL(blob);
      const link = document.createElement("a");
      link.href = url;
      link.download = "dainik-sahayak-local-tasks.json";
      link.click();
      // Let the browser begin consuming the object URL before releasing it.
      window.setTimeout(() => URL.revokeObjectURL(url), 0);
      setMessage("Local task export prepared. Keep the downloaded file private.");
    } catch {
      setMessage("The local task export could not be prepared. No data was changed.");
    }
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
