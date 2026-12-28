import { useState, type FormEvent } from "react";

type Values = {
  student_name: string; guardian_name: string; current_school_name: string;
  school_location: string; class_or_grade: string; academic_year: string;
  transfer_reason: string; purpose: string; last_attendance_date: string;
  destination_school: string; document_categories: string[];
};
type Result = { draft: string; notice: string; source_status: string };
const documents = [
  ["student_identity", "Student identity record"], ["school_record", "School record"],
  ["fee_receipt", "Fee receipt"], ["parent_request", "Parent / guardian request"],
  ["other", "Other supporting document category"]
] as const;

export default function SchoolTransferRequest() {
  const [form, setForm] = useState<Values>({
    student_name: "", guardian_name: "", current_school_name: "", school_location: "",
    class_or_grade: "", academic_year: "2026-27", transfer_reason: "relocation",
    purpose: "school_admission", last_attendance_date: "", destination_school: "",
    document_categories: []
  });
  const [result, setResult] = useState<Result | null>(null);
  const [error, setError] = useState("");
  const [loading, setLoading] = useState(false);
  function change(key: Exclude<keyof Values, "document_categories">, value: string) {
    setForm(current => ({ ...current, [key]: value }));
  }
  function toggleDocument(value: string) {
    setForm(current => ({
      ...current,
      document_categories: current.document_categories.includes(value)
        ? current.document_categories.filter(item => item !== value)
        : [...current.document_categories, value]
    }));
  }
  async function createDraft(event: FormEvent<HTMLFormElement>) {
    event.preventDefault(); setLoading(true); setError(""); setResult(null);
    try {
      const baseUrl = (import.meta.env.VITE_API_BASE_URL ?? "").replace(/\/$/, "");
      const response = await fetch(`${baseUrl}/api/v1/modules/mod_22/draft`, {
        method: "POST", headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ ...form, last_attendance_date: form.last_attendance_date || null,
          destination_school: form.destination_school.trim() || null })
      });
      const payload = await response.json();
      if (!response.ok) {
        const detail = Array.isArray(payload.detail)
          ? payload.detail.map((item: { msg?: string }) => item.msg ?? "Invalid input").join("; ")
          : typeof payload.detail === "string" ? payload.detail : "Unable to prepare the request.";
        throw new Error(detail);
      }
      setResult(payload as Result);
    } catch (caught) {
      setError(caught instanceof Error ? caught.message : "Network error. Check the API connection and try again.");
    } finally { setLoading(false); }
  }
  return (
    <section id="school-transfer-request" className="panel leave-panel" aria-labelledby="school-transfer-title">
      <div className="panel-heading"><div><p className="eyebrow">SERVICE MODULE · MOD_22 · ELEVATED SENSITIVITY</p><h2 id="school-transfer-title">School Transfer Certificate (TC) Request</h2></div></div>
      <p className="leave-description">Prepare an editable request for guidance from the current school. This does not issue a Transfer Certificate or confirm school approval.</p>
      <form className="leave-form" onSubmit={createDraft}>
        <label>Student name<input required minLength={2} maxLength={120} value={form.student_name} onChange={e => change("student_name", e.target.value)} /></label>
        <label>Parent / guardian name<input required minLength={2} maxLength={120} value={form.guardian_name} onChange={e => change("guardian_name", e.target.value)} /></label>
        <label>Current school name<input required minLength={2} maxLength={180} value={form.current_school_name} onChange={e => change("current_school_name", e.target.value)} /></label>
        <label>School location<input required minLength={2} maxLength={160} value={form.school_location} onChange={e => change("school_location", e.target.value)} /></label>
        <div className="leave-date-grid">
          <label>Class / grade<input required maxLength={40} value={form.class_or_grade} onChange={e => change("class_or_grade", e.target.value)} /></label>
          <label>Academic year<input required maxLength={20} value={form.academic_year} onChange={e => change("academic_year", e.target.value)} /></label>
        </div>
        <label>Reason for transfer<select value={form.transfer_reason} onChange={e => change("transfer_reason", e.target.value)}><option value="relocation">Family relocation</option><option value="family_choice">Family decision</option><option value="course_change">Course / educational plan change</option><option value="completed_stage">Completed current stage</option><option value="other">Other</option></select></label>
        <label>Purpose<select value={form.purpose} onChange={e => change("purpose", e.target.value)}><option value="school_admission">Admission to another school</option><option value="relocation">Relocation</option><option value="personal_record">Personal record</option><option value="other">Other</option></select></label>
        <label>Last attendance date (optional)<input type="date" max={new Date().toISOString().slice(0, 10)} value={form.last_attendance_date} onChange={e => change("last_attendance_date", e.target.value)} /></label>
        <label>Destination school (optional)<input maxLength={180} value={form.destination_school} onChange={e => change("destination_school", e.target.value)} /></label>
        <fieldset className="leave-form"><legend>Supporting document categories (optional)</legend>
          {documents.map(([value, label]) => <label className="checkbox-label" key={value}><input type="checkbox" checked={form.document_categories.includes(value)} onChange={() => toggleDocument(value)} />{label}</label>)}
        </fieldset>
        <button type="submit" disabled={loading}>{loading ? "Preparing request…" : "Generate transfer request"}</button>
      </form>
      {error && <p className="leave-error" role="alert">{error}</p>}
      {result && <section className="leave-result" aria-live="polite">
        <div className="panel-heading"><h3>Editable request draft</h3><button type="button" className="copy-draft" onClick={() => void navigator.clipboard?.writeText(result.draft)}>Copy draft</button></div>
        <textarea className="resume-output" aria-label="Editable school transfer request draft" rows={18} value={result.draft} onChange={e => setResult({ ...result, draft: e.target.value })} />
        <p className="demo-note">{result.notice}</p><p className="demo-note">Source status: {result.source_status}</p><p className="demo-note">Not saved · Not submitted</p>
      </section>}
    </section>
  );
}
