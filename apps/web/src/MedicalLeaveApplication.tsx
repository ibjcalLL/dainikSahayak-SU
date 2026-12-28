import { useState, type FormEvent } from "react";

type Values = {
  applicant_name: string; recipient: string; organisation: string;
  leave_start: string; leave_end: string; reason: string; handover_contact: string;
};
type Result = { draft: string; notice: string; medical_verification: string; approval: string; leave_days: number };

export default function MedicalLeaveApplication() {
  const today = new Date().toISOString().slice(0, 10);
  const [form, setForm] = useState<Values>({
    applicant_name: "", recipient: "", organisation: "", leave_start: today,
    leave_end: today, reason: "", handover_contact: ""
  });
  const [result, setResult] = useState<Result | null>(null);
  const [error, setError] = useState("");
  const [loading, setLoading] = useState(false);
  function change(key: keyof Values, value: string) {
    setForm(current => ({ ...current, [key]: value }));
  }
  async function createDraft(event: FormEvent<HTMLFormElement>) {
    event.preventDefault(); setLoading(true); setError(""); setResult(null);
    try {
      const base = (import.meta.env.VITE_API_BASE_URL ?? "").replace(/\/$/, "");
      const response = await fetch(`${base}/api/v1/modules/mod_24/draft`, {
        method: "POST", headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ ...form, reason: form.reason.trim() || null, handover_contact: form.handover_contact.trim() || null })
      });
      const payload = await response.json();
      if (!response.ok) {
        const detail = Array.isArray(payload.detail) ? payload.detail.map((item: { msg?: string }) => item.msg ?? "Invalid input").join("; ")
          : typeof payload.detail === "string" ? payload.detail : "Unable to prepare the leave request.";
        throw new Error(detail);
      }
      setResult(payload as Result);
    } catch (caught) {
      setError(caught instanceof Error ? caught.message : "Network error. Check the API connection and try again.");
    } finally { setLoading(false); }
  }
  return <section id="medical-leave-application" className="panel leave-panel" aria-labelledby="medical-leave-title">
    <div className="panel-heading"><div><p className="eyebrow">SERVICE MODULE · MOD_24 · OPTIONAL HEALTH-RELATED DETAIL</p><h2 id="medical-leave-title">Medical Leave Application</h2></div></div>
    <p className="leave-description">Prepare an editable leave request using only your stated facts. A reason is optional; no diagnosis or medical certificate is generated or verified.</p>
    <form className="leave-form" onSubmit={createDraft}>
      <label>Applicant name<input required minLength={2} maxLength={120} value={form.applicant_name} onChange={e => change("applicant_name", e.target.value)} /></label>
      <label>Recipient<input required minLength={2} maxLength={120} value={form.recipient} onChange={e => change("recipient", e.target.value)} /></label>
      <label>Organisation / institution<input required minLength={2} maxLength={180} value={form.organisation} onChange={e => change("organisation", e.target.value)} /></label>
      <div className="leave-date-grid">
        <label>Leave starts<input required type="date" value={form.leave_start} onChange={e => change("leave_start", e.target.value)} /></label>
        <label>Leave ends<input required type="date" min={form.leave_start} value={form.leave_end} onChange={e => change("leave_end", e.target.value)} /></label>
      </div>
      <label>Reason (optional; generic wording is available)<textarea maxLength={240} rows={3} value={form.reason} onChange={e => change("reason", e.target.value)} placeholder="You may leave this blank." /></label>
      <label>Handover / contact note (optional)<input maxLength={120} value={form.handover_contact} onChange={e => change("handover_contact", e.target.value)} /></label>
      <button type="submit" disabled={loading}>{loading ? "Preparing leave request…" : "Generate medical-leave request"}</button>
    </form>
    {error && <p className="leave-error" role="alert">{error}</p>}
    {result && <section className="leave-result" aria-live="polite">
      <div className="panel-heading"><h3>Editable leave request draft</h3><button type="button" className="copy-draft" onClick={() => void navigator.clipboard?.writeText(result.draft)}>Copy draft</button></div>
      <textarea className="resume-output" aria-label="Editable medical leave request draft" rows={18} value={result.draft} onChange={e => setResult({ ...result, draft: e.target.value })} />
      <p className="demo-note">{result.notice}</p><p className="demo-note">Medical verification: {result.medical_verification} · Approval: {result.approval} · {result.leave_days} calendar days · Not saved · Not submitted</p>
    </section>}
  </section>;
}
