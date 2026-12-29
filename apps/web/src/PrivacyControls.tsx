import { useState, type ChangeEvent } from "react";
import { buildLocalTaskExport } from "./localTaskExport";
import { parseLocalTaskImport } from "./localTaskImport";
import { MAX_LOCAL_TASK_EXPORT_BYTES } from "./localTaskContract";

type Task = { id: number; title: string; completed: boolean };

export default function PrivacyControls({ tasks, onClear, onImport }: {
  tasks: Task[];
  onClear: () => Promise<void>;
  onImport: (tasks: Task[]) => Promise<void>;
}) {
  const [message, setMessage] = useState("");

  function exportTasks() {
    try {
      const payload = buildLocalTaskExport(tasks);
      const blob = new Blob([JSON.stringify(payload)], { type: "application/json;charset=utf-8" });
      const url = URL.createObjectURL(blob);
      const link = document.createElement("a");
      link.href = url;
      link.download = "dainik-sahayak-local-tasks.json";
      link.click();
      window.setTimeout(() => URL.revokeObjectURL(url), 1000);
      setMessage("Local task export prepared. Keep the downloaded file private.");
    } catch {
      setMessage("The local task export could not be prepared. No data was changed.");
    }
  }

  async function importTasks(event: ChangeEvent<HTMLInputElement>) {
    const file = event.target.files?.[0];
    event.target.value = "";
    if (!file) return;
    if (file.size > MAX_LOCAL_TASK_EXPORT_BYTES) {
      setMessage("Import file exceeds the 256 KB safety limit. No data was changed.");
      return;
    }
    try {
      const imported = parseLocalTaskImport(await file.text());
      await onImport(imported);
      setMessage(`Imported ${imported.length} task(s). Existing local tasks were preserved.`);
    } catch (caught) {
      setMessage(caught instanceof Error ? caught.message : "Import failed. No data was changed.");
    }
  }

  async function clearTasks() {
    if (!window.confirm("Delete all dashboard tasks saved in this browser on this device? This cannot be undone.")) return;
    try {
      await onClear();
      setMessage("Dashboard tasks cleared from this browser's local store.");
    } catch {
      setMessage("Tasks could not be cleared safely. Existing local data was preserved where the transaction failed.");
    }
  }

  return <section id="privacy-controls" className="panel privacy-panel" aria-labelledby="privacy-controls-title">
    <div className="panel-heading"><div><p className="eyebrow">SHARED PLATFORM · CAPABILITIES 17 &amp; 33</p><h2 id="privacy-controls-title">Local data controls</h2></div></div>
    <p className="leave-description">Export, restore or delete this browser's dashboard task list. Import adds tasks without replacing existing tasks. These controls do not export or delete account, server, uploaded-document or other module records.</p>
    <div className="privacy-actions">
      <button type="button" onClick={exportTasks} disabled={tasks.length === 0}>Export local tasks</button>
      <label className="privacy-import">Import local tasks <input type="file" accept="application/json,.json" aria-label="Import local task export file" onChange={event => void importTasks(event)} /></label>
      <button type="button" className="privacy-delete" onClick={clearTasks} disabled={tasks.length === 0}>Delete local tasks</button>
    </div>
    <p className="demo-note" role="status" aria-live="polite">{message || "Local-only controls · no server account or cloud records are affected."}</p>
  </section>;
}
