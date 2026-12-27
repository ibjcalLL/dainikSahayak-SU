import { useState, type FormEvent } from "react";

type FormValues = {
  certificate_type: string;
  applicant_name: string;
  locality: string;
  district: string;
  state_or_union_territory: string;
  purpose: string;
  residence_since: string;
  residence_history_note: string;
  supporting_document_categories: string[];
};
type DraftResult = { draft: string; notice: string; source_status: string; persistence: string; submission: string };
const documentOptions = [
  ["identity_document", "Identity document"],
  ["residence_proof", "Residence proof"],
  ["education_record", "Education record"],
  ["employment_record", "Employment record"],
  ["community_reference", "Community reference"],
  ["other", "Other supporting document category"]
] as const;

export default function CharacterDomicileDraft() {
  const [form, setForm] = useState<FormValues>({
    certificate_type: "domicile", applicant_name: "", locality: "", district: "",
    state_or_union_territory: "West Bengal", purpose: "education", residence_since: "",
    residence_history_note: "", supporting_document_categories: []
  });
  const [result, setResult] = useState<DraftResult | null>(null);
  const [error, setError] = useState("");
  const [loading, setLoading] = useState(false);
  function change(key: Exclude<keyof FormValues, "supporting_document_categories">, value: string) {
    setForm(current => ({ ...current, [key]: value }));
  }
  function toggleDocument(value: string) {
    setForm(current => ({
      ...current,
      supporting_document_categories: current.supporting_document_categories.includes(value)
        ? current.supporting_document_categories.filter(item => item !== value)
        : [...current.supporting_document_categories, value]
    }));
  }
  async function createDraft(event: FormEvent<HTMLFormElement>) {
    event.preventDefault(); setLoading(true); setError(""); setResult(null);
    try {
      const baseUrl = (import.meta.env.VITE_API_BASE_URL ?? "").replace(/\/$/, "");
      const response = await fetch(`${baseUrl}/api/v1/modules/mod_20/draft`, {
        method: "POST", headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          ...form,
          residence_since: form.residence_since || null,
          residence_history_note: form.residence_history_note || null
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
    <section id="character-domicile-draft" className="panel leave-panel" aria-labelledby="character-domicile-title">
      <div className="panel-heading"><div><p className="eyebrow">SERVICE MODULE · MOD_20 · HIGH SENSITIVITY</p><h2 id="character-domicile-title">Character / Domicile Certificate Application</h2></div></div>
      <p className="leave-description">Prepare a factual request for guidance. This prototype does not verify residence, character, eligibility or local government requirements.</p>
      <form className="leave-form" onSubmit={createDraft}>
        <label>Certificate type<select value={form.certificate_type} onChange={e => change("certificate_type", e.target.value)}><option value="domicile">Domicile certificate</option><option value="character">Character certificate</option></select></label>
        <label>Applicant name<input required minLength={2} maxLength={120} value={form.applicant_name} onChange={e => change("applicant_name", e.target.value)} /></label>
        <label>Locality<input required minLength={2} maxLength={120} value={form.locality} onChange={e => change("locality", e.target.value)} /></label>
        <div className="leave-date-grid">
          <label>District<input required minLength={2} maxLength={120} value={form.district} onChange={e => change("district", e.target.value)} /></label>
          <label>State / Union Territory<input required minLength={2} maxLength={100} value={form.state_or_union_territory} onChange={e => change("state_or_union_territory", e.target.value)} /></label>
        </div>
        <label>Purpose<select value={form.purpose} onChange={e => change("purpose", e.target.value)}><option value="education">Education</option><option value="employment">Employment</option><option value="housing">Housing</option><option value="government_service">Government service</option><option value="other">Other</option></select></label>
        <label>Residence since (optional)<input type="date" max={new Date().toISOString().slice(0, 10)} value={form.residence_since} onChange={e => change("residence_since", e.target.value)} /></label>
        <label>Residence history note (optional)<textarea maxLength={500} rows={2} value={form.residence_history_note} onChange={e => change("residence_history_note", e.target.value)} /></label>
        <fieldset className="leave-form"><legend>Supporting document categories (optional)</legend>
          {documentOptions.map(([value, label]) => <label className="checkbox-label" key={value}><input type="checkbox" checked={form.supporting_document_categories.includes(value)} onChange={() => toggleDocument(value)} />{label}</label>)}
        </fieldset>
        <button type="submit" disabled={loading}>{loading ? "Preparing draft…" : "Generate application draft"}</button>
      </form>
      {error && <p className="leave-error" role="alert">{error}</p>}
      {result && <section className="leave-result" aria-live="polite">
        <div className="panel-heading"><h3>Editable application draft</h3><button type="button" className="copy-draft" onClick={() => void navigator.clipboard?.writeText(result.draft)}>Copy draft</button></div>
        <textarea className="resume-output" aria-label="Editable character or domicile application draft" rows={17} value={result.draft} onChange={e => setResult({ ...result, draft: e.target.value })} />
        <p className="demo-note">{result.notice}</p><p className="demo-note">Source status: {result.source_status}</p><p className="demo-note">Not saved · Not submitted</p>
      </section>}
    </section>
  );
}
