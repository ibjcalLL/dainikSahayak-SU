import { useState, type FormEvent } from "react";

type FormValues = {
  applicant_name: string;
  current_name_as_recorded: string;
  desired_name_spelling: string;
  correction_type: string;
  purpose: string;
  issuing_institution: string;
  document_categories: string[];
  correction_date: string;
};
type DraftResult = { draft: string; notice: string; source_status: string };
const documentOptions = [
  ["identity_document", "Identity document"],
  ["education_record", "Education record"],
  ["bank_record", "Bank record"],
  ["employment_record", "Employment record"],
  ["birth_record", "Birth record"],
  ["other", "Other supporting document category"]
] as const;

export default function NameSpellingCorrectionDraft() {
  const [form, setForm] = useState<FormValues>({
    applicant_name: "", current_name_as_recorded: "", desired_name_spelling: "",
    correction_type: "spelling", purpose: "education", issuing_institution: "",
    document_categories: [], correction_date: ""
  });
  const [result, setResult] = useState<DraftResult | null>(null);
  const [error, setError] = useState("");
  const [loading, setLoading] = useState(false);
  function change(key: Exclude<keyof FormValues, "document_categories">, value: string) {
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
      const response = await fetch(`${baseUrl}/api/v1/modules/mod_21/draft`, {
        method: "POST", headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          ...form,
          issuing_institution: form.issuing_institution.trim() || null,
          correction_date: form.correction_date || null
        })
      });
      const payload = await response.json();
      if (!response.ok) {
        const detail = Array.isArray(payload.detail)
          ? payload.detail.map((item: { msg?: string }) => item.msg ?? "Invalid input").join("; ")
          : typeof payload.detail === "string" ? payload.detail : "Unable to prepare the draft.";
        throw new Error(detail);
      }
      setResult(payload as DraftResult);
    } catch (caught) {
      setError(caught instanceof Error ? caught.message : "Network error. Check the API connection and try again.");
    } finally { setLoading(false); }
  }
  return (
    <section id="name-spelling-correction-draft" className="panel leave-panel" aria-labelledby="name-spelling-title">
      <div className="panel-heading"><div><p className="eyebrow">SERVICE MODULE · MOD_21 · HIGH SENSITIVITY</p><h2 id="name-spelling-title">Name / Spelling Correction Affidavit Draft</h2></div></div>
      <p className="leave-description">Prepare a request for guidance about a name mismatch. This output is not a sworn affidavit, legal identity proof or official record change.</p>
      <form className="leave-form" onSubmit={createDraft}>
        <label>Applicant name<input required minLength={2} maxLength={120} value={form.applicant_name} onChange={e => change("applicant_name", e.target.value)} /></label>
        <label>Current name exactly as recorded<input required minLength={2} maxLength={120} value={form.current_name_as_recorded} onChange={e => change("current_name_as_recorded", e.target.value)} /></label>
        <label>Desired name spelling<input required minLength={2} maxLength={120} value={form.desired_name_spelling} onChange={e => change("desired_name_spelling", e.target.value)} /></label>
        <label>Correction type<select value={form.correction_type} onChange={e => change("correction_type", e.target.value)}><option value="spelling">Spelling correction</option><option value="name_order">Name order</option><option value="expanded_name">Expanded name</option><option value="other">Other correction</option></select></label>
        <label>Purpose<select value={form.purpose} onChange={e => change("purpose", e.target.value)}><option value="education">Education</option><option value="employment">Employment</option><option value="banking">Banking</option><option value="government_record">Government record</option><option value="other">Other</option></select></label>
        <label>Record-holding institution (optional)<input maxLength={160} value={form.issuing_institution} onChange={e => change("issuing_institution", e.target.value)} /></label>
        <label>Correction / reference date (optional)<input type="date" max={new Date().toISOString().slice(0, 10)} value={form.correction_date} onChange={e => change("correction_date", e.target.value)} /></label>
        <fieldset className="leave-form"><legend>Supporting document categories (optional)</legend>
          {documentOptions.map(([value, label]) => <label className="checkbox-label" key={value}><input type="checkbox" checked={form.document_categories.includes(value)} onChange={() => toggleDocument(value)} />{label}</label>)}
        </fieldset>
        <button type="submit" disabled={loading}>{loading ? "Preparing draft…" : "Generate correction request"}</button>
      </form>
      {error && <p className="leave-error" role="alert">{error}</p>}
      {result && <section className="leave-result" aria-live="polite">
        <div className="panel-heading"><h3>Editable request draft</h3><button type="button" className="copy-draft" onClick={() => void navigator.clipboard?.writeText(result.draft)}>Copy draft</button></div>
        <textarea className="resume-output" aria-label="Editable name correction request draft" rows={18} value={result.draft} onChange={e => setResult({ ...result, draft: e.target.value })} />
        <p className="demo-note">{result.notice}</p><p className="demo-note">Source status: {result.source_status}</p><p className="demo-note">Not saved · Not submitted</p>
      </section>}
    </section>
  );
}
