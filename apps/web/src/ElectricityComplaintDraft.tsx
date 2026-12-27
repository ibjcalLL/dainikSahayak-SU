import { useState, type FormEvent } from "react";

type Result = { module_code: string; module_name: string; draft: string; persistence: "not_saved"; notice: string };

export default function ElectricityComplaintDraft() {
  const [applicantName, setApplicantName] = useState("");
  const [providerName, setProviderName] = useState("");
  const [serviceArea, setServiceArea] = useState("");
  const [lastFour, setLastFour] = useState("");
  const [periodStart, setPeriodStart] = useState("");
  const [periodEnd, setPeriodEnd] = useState("");
  const [units, setUnits] = useState("");
  const [amount, setAmount] = useState("");
  const [issueType, setIssueType] = useState("unexpected_bill_amount");
  const [description, setDescription] = useState("");
  const [previousReading, setPreviousReading] = useState("");
  const [currentReading, setCurrentReading] = useState("");
  const [result, setResult] = useState<Result | null>(null);
  const [error, setError] = useState("");
  const [loading, setLoading] = useState(false);

  async function createDraft(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    setError("");
    setResult(null);
    setLoading(true);
    try {
      const baseUrl = (import.meta.env.VITE_API_BASE_URL ?? "").replace(/\/$/, "");
      const response = await fetch(`${baseUrl}/api/v1/modules/mod_17/draft`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          applicant_name: applicantName,
          provider_name: providerName,
          service_area: serviceArea,
          consumer_number_last_four: lastFour || null,
          bill_period_start: periodStart,
          bill_period_end: periodEnd,
          billed_units_kwh: Number(units),
          billed_amount_inr: Number(amount),
          issue_type: issueType,
          issue_description: description,
          meter_reading_previous: previousReading === "" ? null : Number(previousReading),
          meter_reading_current: currentReading === "" ? null : Number(currentReading)
        })
      });
      const payload = await response.json();
      if (!response.ok) {
        const detail = Array.isArray(payload.detail)
          ? payload.detail.map((item: { msg?: string }) => item.msg ?? "Invalid input").join("; ")
          : typeof payload.detail === "string" ? payload.detail : "Unable to create the draft.";
        throw new Error(detail);
      }
      setResult(payload as Result);
    } catch (caught) {
      setError(caught instanceof Error ? caught.message : "Network error. Check the API connection and try again.");
    } finally {
      setLoading(false);
    }
  }

  return (
    <section id="electricity-complaint" className="panel leave-panel" aria-labelledby="electricity-title">
      <div className="panel-heading">
        <div><p className="eyebrow">SERVICE MODULE · MOD_17</p><h2 id="electricity-title">Electricity Bill / Meter Complaint Draft</h2></div>
      </div>
      <p className="leave-description">Organise bill details and prepare an editable review request. Figures are user-provided, not verified; no complaint is submitted.</p>
      <form className="leave-form" onSubmit={createDraft}>
        <label>Applicant name<input required maxLength={120} value={applicantName} onChange={e => setApplicantName(e.target.value)} /></label>
        <label>Electricity provider<input required minLength={2} maxLength={160} value={providerName} onChange={e => setProviderName(e.target.value)} /></label>
        <label>Service area / locality<input required minLength={2} maxLength={120} value={serviceArea} onChange={e => setServiceArea(e.target.value)} /></label>
        <label>Consumer number — last 4 digits only (optional)<input inputMode="numeric" pattern="[0-9]{4}" maxLength={4} value={lastFour} onChange={e => setLastFour(e.target.value)} /></label>
        <div className="leave-date-grid">
          <label>Bill period start<input required type="date" value={periodStart} onChange={e => setPeriodStart(e.target.value)} /></label>
          <label>Bill period end<input required type="date" min={periodStart || undefined} value={periodEnd} onChange={e => setPeriodEnd(e.target.value)} /></label>
        </div>
        <div className="leave-date-grid">
          <label>Billed units (kWh)<input required type="number" min="0.000001" max="10000000" step="any" value={units} onChange={e => setUnits(e.target.value)} /></label>
          <label>Billed amount (₹)<input required type="number" min="0.01" max="100000000" step="any" value={amount} onChange={e => setAmount(e.target.value)} /></label>
        </div>
        <label>Issue category<select value={issueType} onChange={e => setIssueType(e.target.value)}>
          <option value="unexpected_bill_amount">Unexpected bill amount</option>
          <option value="meter_reading_discrepancy">Meter reading discrepancy</option>
          <option value="incorrect_consumer_details">Incorrect consumer details</option>
          <option value="billing_period_issue">Billing period issue</option>
          <option value="other">Other billing concern</option>
        </select></label>
        <div className="leave-date-grid">
          <label>Previous meter reading (optional)<input type="number" min="0" step="any" value={previousReading} onChange={e => setPreviousReading(e.target.value)} /></label>
          <label>Current meter reading (optional)<input type="number" min="0" step="any" value={currentReading} onChange={e => setCurrentReading(e.target.value)} /></label>
        </div>
        <label>Describe the issue<textarea required minLength={10} maxLength={1500} rows={3} value={description} onChange={e => setDescription(e.target.value)} /></label>
        <button type="submit" disabled={loading}>{loading ? "Creating draft…" : "Generate complaint draft"}</button>
      </form>
      {error && <p className="leave-error" role="alert">{error}</p>}
      {result && <section className="leave-result" aria-live="polite">
        <div className="panel-heading"><h3>Editable complaint draft</h3><button type="button" className="copy-draft" onClick={() => void navigator.clipboard?.writeText(result.draft)}>Copy draft</button></div>
        <pre>{result.draft}</pre>
        <p className="demo-note">{result.notice}</p>
      </section>}
    </section>
  );
}
