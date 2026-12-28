import { useState, type FormEvent } from "react";

type ResumeDraft = {
  editable_resume: string;
  notice: string;
  persistence: "not_saved";
};

export default function ResumeBuilder() {
  const [name, setName] = useState("");
  const [contact, setContact] = useState("");
  const [summary, setSummary] = useState("");
  const [skills, setSkills] = useState("");
  const [education, setEducation] = useState("");
  const [experience, setExperience] = useState("");
  const [draft, setDraft] = useState<ResumeDraft | null>(null);
  const [error, setError] = useState("");
  const [loading, setLoading] = useState(false);

  async function createDraft(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    setLoading(true);
    setError("");
    setDraft(null);
    try {
      const baseUrl = (import.meta.env.VITE_API_BASE_URL ?? "").replace(/\/$/, "");
      const response = await fetch(`${baseUrl}/api/v1/modules/mod_06/draft`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          full_name: name,
          contact_details: contact,
          professional_summary: summary,
          skills,
          education,
          experience: experience || null
        })
      });
      const payload = await response.json();
      if (!response.ok) {
        const detail = Array.isArray(payload.detail)
          ? payload.detail.map((item: { msg?: string }) => item.msg ?? "Invalid input").join("; ")
          : typeof payload.detail === "string" ? payload.detail : "Unable to create the resume draft.";
        throw new Error(detail);
      }
      setDraft(payload as ResumeDraft);
    } catch (caught) {
      setError(caught instanceof Error ? caught.message : "Network error. Check the API connection and try again.");
    } finally {
      setLoading(false);
    }
  }

  return (
    <section id="resume-builder" className="panel resume-panel" aria-labelledby="resume-title">
      <div className="panel-heading">
        <div><p className="eyebrow">SERVICE MODULE · MOD_06</p><h2 id="resume-title">Job Biodata / Resume Builder</h2></div>
      </div>
      <p className="leave-description">Create an editable English text resume draft. Your entries are not saved by this prototype.</p>
      <form className="leave-form" onSubmit={createDraft}>
        <label>Full name<input required maxLength={120} value={name} onChange={event => setName(event.target.value)} /></label>
        <label>Contact details<input required maxLength={240} value={contact} onChange={event => setContact(event.target.value)} placeholder="Add only contact details you intend to share" /></label>
        <label>Professional summary<textarea required minLength={10} maxLength={1200} rows={4} value={summary} onChange={event => setSummary(event.target.value)} /></label>
        <label>Key skills<textarea required minLength={2} maxLength={1200} rows={3} value={skills} onChange={event => setSkills(event.target.value)} placeholder="Separate skills with commas or line breaks" /></label>
        <label>Education<textarea required minLength={2} maxLength={1600} rows={3} value={education} onChange={event => setEducation(event.target.value)} /></label>
        <label>Work experience (optional)<textarea maxLength={2400} rows={4} value={experience} onChange={event => setExperience(event.target.value)} /></label>
        <button type="submit" disabled={loading}>{loading ? "Creating resume…" : "Generate editable resume"}</button>
      </form>
      {error && <p className="leave-error" role="alert">{error}</p>}
      {draft && <section className="leave-result" aria-live="polite">
        <div className="panel-heading">
          <h3>Editable resume draft</h3>
          <button type="button" className="copy-draft" onClick={() => void navigator.clipboard?.writeText(draft.editable_resume)}>Copy resume</button>
        </div>
        <textarea className="resume-output" aria-label="Editable resume draft" rows={18} value={draft.editable_resume} onChange={event => setDraft({ ...draft, editable_resume: event.target.value })} />
        <p className="demo-note">{draft.notice}</p>
      </section>}
    </section>
  );
}
