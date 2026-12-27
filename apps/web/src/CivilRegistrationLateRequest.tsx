import { useState, type FormEvent } from "react";

type CivilRegistrationForm = {
  event_type: string;
  event_date: string;
  event_locality: string;
  district: string;
  state_or_union_territory: string;
  applicant_name: string;
  applicant_relationship: string;
  reason_for_late_request: string;
  registration_search_status: string;
  supporting_document_categories: string[];
};
\ntype Result = { draft: string; notice: string; source_status: string; persistence: "not_saved"; submission: "not_submitted" };
const documentOptions = [
  ["hospital_or_health_facility_record", "Hospital / health-facility record"],
  ["school_or_education_record", "School / education record"],
  ["identity_or_residence_record", "Identity / residence record"],
  ["religious_or_community_record", "Religious / community record"],
  ["previous_correspondence", "Previous correspondence"],
  ["other", "Other supporting document category"]
] as const;

export default function CivilRegistrationLateRequest() {
  const [form, setForm] = useState<CivilRegistrationForm>({
    event_type: "birth", event_date: "", event_locality: "", district: "",
    state_or_union_territory: "West Bengal", applicant_name: "", applicant_relationship: "",
    reason_for_late_request: "", registration_search_status: "not_checked",
    supporting_document_categories: [] as string[]
  });
  const [result, setResult] = useState<Result | null>(null);
  const [error, setError] = useState("");
  const [loading, setLoading] = useState(false);
  function change(key: Exclude<keyof CivilRegistrationForm, "supporting_document_categories">, value: string) {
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
      const response = await fetch(`${baseUrl}/api/v1/modules/mod_19/draft`, {
        method: "POST", headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          ...form,
        })
      });
      const payload = await response.json();
      if (!response.ok) {
        const detail = Array.isArray(payload.detail)
          ? payload.detail.map((item: { msg?: string }) => item.msg ?? "Invalid input").join("; ")
          : typeof payload.detail === "string" ? payload.detail : "Unable to prepare the draft.";
        throw new Error(detail);
      }
      setResult(payload as Result);
    } catch (caught) {
      setError(caught instanceof Error ? caught.message : "Network error. Check the API connection and try again.");
    } finally { setLoading(false); }
  }
  return (
    <section id="civil-registration-late-request" className="panel leave-panel" aria-labelledby="civil-registration-title">
      <div className="panel-heading"><div><p className="eyebrow">SERVICE MODULE · MOD_19 · HIGH SENSITIVITY</p><h2 id="civil-registration-title">Birth / Death Certificate Late Registration Request</h2></div></div>
      <p className="leave-description">Prepare a factual request for guidance. Jurisdictional requirements, deadlines and supporting evidence are not verified by this prototype.</p>
      <form className="leave-form" onSubmit={createDraft}>
        <label>Event type<select value={form.event_type} onChange={e => change("event_type", e.target.value)}><option value="birth">Birth</option><option value="death">Death</option></select></label>
        <label>Event date<input required type="date" max={new Date().toISOString().slice(0, 10)} value={form.event_date} onChange={e => change("event_date", e.target.value)} /></label>
        <label>Event locality / place<input required minLength={2} maxLength={120} value={form.event_locality} onChange={e => change("event_locality", e.target.value)} /></label>
        <div className="leave-date-grid">
          <label>District<input required minLength={2} maxLength={120} value={form.district} onChange={e => change("district", e.target.value)} /></label>
          <label>State / Union Territory<input required minLength={2} maxLength={100} value={form.state_or_union_territory} onChange={e => change("state_or_union_territory", e.target.value)} /></label>
        </div>
        <label>Applicant name<input required minLength={2} maxLength={120} value={form.applicant_name} onChange={e => change("applicant_name", e.target.value)} /></label>
        <label>Relationship / capacity (as declared)<input required minLength={2} maxLength={80} value={form.applicant_relationship} onChange={e => change("applicant_relationship", e.target.value)} /></label>
        <label>Reason / context for late request<textarea required minLength={10} maxLength={1200} rows={3} value={form.reason_for_late_request} onChange={e => change("reason_for_late_request", e.target.value)} /></label>
        <label>Registration search status<select value={form.registration_search_status} onChange={e => change("registration_search_status", e.target.value)}>
          <option value="not_checked">Not checked</option>
          <option value="no_record_found_user_reported">I searched; no record found (self-reported)</option>
          <option value="record_found_user_reported">I believe a record may exist (self-reported)</option>
          <option value="unsure">Unsure</option>
        </select></label>
        <fieldset className="leave-form"><legend>Supporting document categories (optional)</legend>
          {documentOptions.map(([value, label]) => <label className="checkbox-label" key={value}><input type="checkbox" checked={form.supporting_document_categories.includes(value)} onChange={() => toggleDocument(value)} />{label}</label>)}
        </fieldset>
        <button type="submit" disabled={loading}>{loading ? "Preparing draft…" : "Generate request draft"}</button>
      </form>
      {error && <p className="leave-error" role="alert">{error}</p>}
      {result && <section className="leave-result" aria-live="polite">
        <div className="panel-heading"><h3>Editable request draft</h3><button type="button" className="copy-draft" onClick={() => void navigator.clipboard?.writeText(result.draft)}>Copy draft</button></div>
        <textarea className="resume-output" aria-label="Editable civil registration request draft" rows={18} value={result.draft} onChange={e => setResult({ ...result, draft: e.target.value })} />
        <p className="demo-note">{result.notice}</p><p className="demo-note">Source status: {result.source_status}</p><p className="demo-note">Not saved · Not submitted</p>
      </section>}
    </section>
  );
}
