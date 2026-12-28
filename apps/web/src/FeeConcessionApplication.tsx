import { useState, type FormEvent } from "react";

type Values = {
  student_name: string; guardian_name: string; institution_name: string;
  institution_location: string; course_or_grade: string; academic_year: string;
  stated_circumstances: string[]; requested_concession: string;
  document_categories: string[]; applicant_notes: string;
};
type Result = { draft: string; notice: string; eligibility: string; supporting_document_checklist: string[] };
const circumstances = [
  ["financial_hardship", "Financial hardship"], ["single_income_household", "Single-income household"],
  ["multiple_dependants", "Multiple dependants"], ["temporary_disruption", "Temporary financial disruption"],
  ["other", "Other circumstances"]
] as const;
const documents = [
  ["income_proof", "Income-related supporting document"], ["fee_receipt", "Fee receipt"],
  ["student_identity", "Student identity record"], ["academic_record", "Academic record"],
  ["guardian_request", "Parent / guardian request"], ["other", "Other"]
] as const;

export default function FeeConcessionApplication() {
  const [form, setForm] = useState<Values>({
    student_name: "", guardian_name: "", institution_name: "", institution_location: "",
    course_or_grade: "", academic_year: "2026-27", stated_circumstances: [],
    requested_concession: "", document_categories: [], applicant_notes: ""
  });
  const [result, setResult] = useState<Result | null>(null);
  const [error, setError] = useState("");
  const [loading, setLoading] = useState(false);
  function change(key: Exclude<keyof Values, "stated_circumstances" | "document_categories">, value: string) {
    setForm(current => ({ ...current, [key]: value }));
  }
  function toggle(key: "stated_circumstances" | "document_categories", value: string) {
    setForm(current => ({ ...current, [key]: current[key].includes(value)
      ? current[key].filter(item => item !== value) : [...current[key], value] }));
  }
  async function createDraft(event: FormEvent<HTMLFormElement>) {
    event.preventDefault(); setLoading(true); setError(""); setResult(null);
    try {
      const base = (import.meta.env.VITE_API_BASE_URL ?? "").replace(/\/$/, "");
      const response = await fetch(`${base}/api/v1/modules/mod_23/draft`, {
        method: "POST", headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ ...form, applicant_notes: form.applicant_notes.trim() || null })
      });
      const payload = await response.json();
      if (!response.ok) {
        const detail = Array.isArray(payload.detail) ? payload.detail.map((item: { msg?: string }) => item.msg ?? "Invalid input").join("; ")
          : typeof payload.detail === "string" ? payload.detail : "Unable to prepare the application.";
        throw new Error(detail);
      }
      setResult(payload as Result);
    } catch (caught) {
      setError(caught instanceof Error ? caught.message : "Network error. Check the API connection and try again.");
    } finally { setLoading(false); }
  }
  return <section id="fee-concession-application" className="panel leave-panel" aria-labelledby="fee-concession-title">
    <div className="panel-heading"><div><p className="eyebrow">SERVICE MODULE · MOD_23 · STUDENT / FINANCIAL SENSITIVITY</p><h2 id="fee-concession-title">School / College Fee Concession Application</h2></div></div>
    <p className="leave-description">Prepare an editable, applicant-attributed request. The institution alone determines eligibility; this tool does not assess income or approve a concession.</p>
    <form className="leave-form" onSubmit={createDraft}>
      <label>Student name<input required minLength={2} maxLength={120} value={form.student_name} onChange={e => change("student_name", e.target.value)} /></label>
      <label>Parent / guardian name<input required minLength={2} maxLength={120} value={form.guardian_name} onChange={e => change("guardian_name", e.target.value)} /></label>
      <label>School / college name<input required minLength={2} maxLength={180} value={form.institution_name} onChange={e => change("institution_name", e.target.value)} /></label>
      <label>Institution location<input required minLength={2} maxLength={160} value={form.institution_location} onChange={e => change("institution_location", e.target.value)} /></label>
      <div className="leave-date-grid">
        <label>Course / grade<input required maxLength={80} value={form.course_or_grade} onChange={e => change("course_or_grade", e.target.value)} /></label>
        <label>Academic year<input required maxLength={20} value={form.academic_year} onChange={e => change("academic_year", e.target.value)} /></label>
      </div>
      <fieldset className="leave-form"><legend>Applicant-stated circumstances (select at least one)</legend>
        {circumstances.map(([value, label]) => <label className="checkbox-label" key={value}><input type="checkbox" checked={form.stated_circumstances.includes(value)} onChange={() => toggle("stated_circumstances", value)} />{label}</label>)}
      </fieldset>
      <label>Concession requested<input required minLength={2} maxLength={500} value={form.requested_concession} onChange={e => change("requested_concession", e.target.value)} placeholder="Describe the concession you are requesting" /></label>
      <fieldset className="leave-form"><legend>Supporting document categories (optional)</legend>
        {documents.map(([value, label]) => <label className="checkbox-label" key={value}><input type="checkbox" checked={form.document_categories.includes(value)} onChange={() => toggle("document_categories", value)} />{label}</label>)}
      </fieldset>
      <label>Additional notes (optional)<textarea maxLength={500} rows={3} value={form.applicant_notes} onChange={e => change("applicant_notes", e.target.value)} /></label>
      <button type="submit" disabled={loading || form.stated_circumstances.length === 0}>{loading ? "Preparing application…" : "Generate fee-concession request"}</button>
    </form>
    {error && <p className="leave-error" role="alert">{error}</p>}
    {result && <section className="leave-result" aria-live="polite">
      <div className="panel-heading"><h3>Editable application draft</h3><button type="button" className="copy-draft" onClick={() => void navigator.clipboard?.writeText(result.draft)}>Copy draft</button></div>
      <textarea className="resume-output" aria-label="Editable fee concession application draft" rows={18} value={result.draft} onChange={e => setResult({ ...result, draft: e.target.value })} />
      <p className="demo-note">{result.notice}</p><p className="demo-note">Eligibility: {result.eligibility} · Not saved · Not submitted</p>
    </section>}
  </section>;
}
