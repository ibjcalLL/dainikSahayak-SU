import { useState, type FormEvent } from "react";

type DraftResult = { draft: string; notice: string; persistence: "not_saved"; submission: "not_submitted"; mobile_number_included: boolean };

export default function KccApplicationDraft() {
  const [form, setForm] = useState({
    applicant_name: "", parent_or_spouse_name: "", mobile_number: "", village: "",
    district: "", state: "West Bengal", landholding_acres: "1", crop_and_season: "",
    requested_credit_limit_inr: "50000", purpose: "crop_cultivation", bank_branch: ""
  });
  const [includeMobileInDraft, setIncludeMobileInDraft] = useState(false);
  const [result, setResult] = useState<DraftResult | null>(null);
  const [error, setError] = useState("");
  const [loading, setLoading] = useState(false);

  function change(key: keyof typeof form, value: string) {
    setForm(current => ({ ...current, [key]: value }));
  }

  async function createDraft(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    setLoading(true);
    setError("");
    setResult(null);
    try {
      const baseUrl = (import.meta.env.VITE_API_BASE_URL ?? "").replace(/\/$/, "");
      const response = await fetch(`${baseUrl}/api/v1/modules/mod_16/draft`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          ...form,
          landholding_acres: Number(form.landholding_acres),
          requested_credit_limit_inr: Number(form.requested_credit_limit_inr),
          bank_branch: form.bank_branch || null,
          include_mobile_in_draft: includeMobileInDraft
        })
      });
      const payload = await response.json();
      if (!response.ok) {
        const detail = Array.isArray(payload.detail)
          ? payload.detail.map((item: { msg?: string }) => item.msg ?? "Invalid input").join("; ")
          : typeof payload.detail === "string" ? payload.detail : "Unable to create the KCC draft.";
        throw new Error(detail);
      }
      setResult(payload as DraftResult);
    } catch (caught) {
      setError(caught instanceof Error ? caught.message : "Network error. Check the API connection and try again.");
    } finally {
      setLoading(false);
    }
  }

  return (
    <section id="kcc-draft" className="panel leave-panel" aria-labelledby="kcc-title">
      <div className="panel-heading"><div><p className="eyebrow">SERVICE MODULE · MOD_16</p><h2 id="kcc-title">Kisan Credit Card (KCC) Application Draft</h2></div></div>
      <p className="leave-description">Prepare an editable request letter using details you provide. This does not check eligibility, apply for credit or contact a bank.</p>
      <form className="leave-form" onSubmit={createDraft}>
        <label>Applicant name<input required maxLength={120} value={form.applicant_name} onChange={e => change("applicant_name", e.target.value)} /></label>
        <label>Parent / spouse name<input required maxLength={120} value={form.parent_or_spouse_name} onChange={e => change("parent_or_spouse_name", e.target.value)} /></label>
        <label>Mobile number<input required inputMode="numeric" pattern="[6-9][0-9]{9}" maxLength={10} value={form.mobile_number} onChange={e => change("mobile_number", e.target.value)} /></label>
        <label className="checkbox-label"><input type="checkbox" checked={includeMobileInDraft} onChange={e => setIncludeMobileInDraft(e.target.checked)} /> Include my mobile number in the generated draft (optional)</label>
        <label>Village<input required maxLength={120} value={form.village} onChange={e => change("village", e.target.value)} /></label>
        <label>District<input required maxLength={120} value={form.district} onChange={e => change("district", e.target.value)} /></label>
        <label>State<input required maxLength={100} value={form.state} onChange={e => change("state", e.target.value)} /></label>
        <label>Declared landholding (acres)<input required type="number" min="0.01" max="100000" step="0.01" value={form.landholding_acres} onChange={e => change("landholding_acres", e.target.value)} /></label>
        <label>Crop and season<input required maxLength={240} value={form.crop_and_season} onChange={e => change("crop_and_season", e.target.value)} placeholder="Example: Paddy, Kharif" /></label>
        <label>Indicative requested limit (₹)<input required type="number" min="1" max="100000000" step="1" value={form.requested_credit_limit_inr} onChange={e => change("requested_credit_limit_inr", e.target.value)} /></label>
        <label>Purpose<select value={form.purpose} onChange={e => change("purpose", e.target.value)}><option value="crop_cultivation">Crop cultivation</option><option value="post_harvest">Post-harvest expenses</option><option value="farm_assets">Farm assets and maintenance</option><option value="allied_activities">Allied agricultural activities</option></select></label>
        <label>Bank / branch (optional)<input maxLength={180} value={form.bank_branch} onChange={e => change("bank_branch", e.target.value)} /></label>
        <button type="submit" disabled={loading}>{loading ? "Preparing draft…" : "Generate KCC request draft"}</button>
      </form>
      {error && <p className="leave-error" role="alert">{error}</p>}
      {result && <section className="leave-result" aria-live="polite"><div className="panel-heading"><h3>Editable KCC request draft</h3><button type="button" className="copy-draft" onClick={() => void navigator.clipboard?.writeText(result.draft)}>Copy draft</button></div><textarea className="resume-output" aria-label="Editable KCC request draft" rows={18} value={result.draft} onChange={e => setResult({ ...result, draft: e.target.value })} /><p className="demo-note">{result.notice}</p><p className="demo-note">Not saved · Not submitted</p></section>}
    </section>
  );
}
