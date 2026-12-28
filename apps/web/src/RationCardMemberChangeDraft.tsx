import { useState, type FormEvent } from "react";

type Result = { draft: string; notice: string; persistence: "not_saved"; submission: "not_submitted" };

export default function RationCardMemberChangeDraft() {
  const [form, setForm] = useState({
    change_type: "add_member", applicant_name: "", state: "West Bengal", district: "",
    household_member_name: "", corrected_member_name: "", relationship_as_declared: "", reason_or_context: "",
    card_reference_last_four: "", representative_authority_confirmed: false
  });
  const [result, setResult] = useState<Result | null>(null);
  const [error, setError] = useState("");
  const [loading, setLoading] = useState(false);
  function change(key: keyof typeof form, value: string | boolean) {
    setForm(current => ({ ...current, [key]: value }));
  }
  async function createDraft(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    setLoading(true); setError(""); setResult(null);
    try {
      const baseUrl = (import.meta.env.VITE_API_BASE_URL ?? "").replace(/\/$/, "");
      const response = await fetch(`${baseUrl}/api/v1/modules/mod_18/draft`, {
        method: "POST", headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          ...form,
          card_reference_last_four: form.card_reference_last_four || null,
          corrected_member_name: form.corrected_member_name || null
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
    <section id="ration-card-member-change" className="panel leave-panel" aria-labelledby="ration-change-title">
      <div className="panel-heading"><div><p className="eyebrow">SERVICE MODULE · MOD_18</p><h2 id="ration-change-title">Ration Card Member Add / Name Correction</h2></div></div>
      <p className="leave-description">Prepare a user-reviewed request draft. This tool does not verify household relationships, determine eligibility or change government records.</p>
      <form className="leave-form" onSubmit={createDraft}>
        <label>Request type<select value={form.change_type} onChange={e => change("change_type", e.target.value)}>
          <option value="add_member">Add a household member</option>
          <option value="name_correction">Correct a member name</option>
        </select></label>
        <label>Applicant / representative name<input required minLength={2} maxLength={120} value={form.applicant_name} onChange={e => change("applicant_name", e.target.value)} /></label>
        <div className="leave-date-grid">
          <label>State<input required minLength={2} maxLength={100} value={form.state} onChange={e => change("state", e.target.value)} /></label>
          <label>District<input required minLength={2} maxLength={120} value={form.district} onChange={e => change("district", e.target.value)} /></label>
        </div>
        <label>{form.change_type === "name_correction" ? "Current member name on record (as provided)" : "Household member name (as provided)"}<input required minLength={2} maxLength={120} value={form.household_member_name} onChange={e => change("household_member_name", e.target.value)} /></label>
        {form.change_type === "name_correction" && <label>Corrected member name requested<input required minLength={2} maxLength={120} value={form.corrected_member_name} onChange={e => change("corrected_member_name", e.target.value)} /></label>}
        <label>Relationship (as declared)<input required minLength={2} maxLength={80} value={form.relationship_as_declared} onChange={e => change("relationship_as_declared", e.target.value)} /></label>
        <label>{form.change_type === "add_member" ? "Addition context" : "Name correction context"}<textarea required minLength={10} maxLength={1000} rows={3} value={form.reason_or_context} onChange={e => change("reason_or_context", e.target.value)} placeholder="Describe only the facts you want included in the request." /></label>
        <label>Ration-card reference — last 4 digits only (optional)<input inputMode="numeric" pattern="[0-9]{4}" maxLength={4} value={form.card_reference_last_four} onChange={e => change("card_reference_last_four", e.target.value)} /></label>
        <label className="checkbox-label"><input type="checkbox" checked={form.representative_authority_confirmed} onChange={e => change("representative_authority_confirmed", e.target.checked)} /> I confirm I have the necessary authority to act for this household. (Self-declared; not verified.)</label>
        <button type="submit" disabled={loading}>{loading ? "Preparing draft…" : "Generate request draft"}</button>
      </form>
      {error && <p className="leave-error" role="alert">{error}</p>}
      {result && <section className="leave-result" aria-live="polite">
        <div className="panel-heading"><h3>Editable request draft</h3><button type="button" className="copy-draft" onClick={() => void navigator.clipboard?.writeText(result.draft)}>Copy draft</button></div>
        <textarea className="resume-output" aria-label="Editable ration-card request draft" rows={18} value={result.draft} onChange={e => setResult({ ...result, draft: e.target.value })} />
        <p className="demo-note">{result.notice}</p><p className="demo-note">Not saved · Not submitted</p>
      </section>}
    </section>
  );
}
