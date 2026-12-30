import { useState, type FormEvent } from "react";

type IncidentKind = "lost_card" | "lost_cheque_book" | "suspected_unauthorised_activity";
type IncidentResult = {
  module_code: string;
  incident_kind: IncidentKind;
  checklist: string[];
  draft: string;
  persistence: "not_saved";
  provider_status: "not_connected";
  official_status: "not_verified";
  notice: string;
};

const descriptions: Record<IncidentKind, string> = {
  lost_card: "A payment card is missing. Contact the card issuer promptly through a channel independently verified from official bank materials.",
  lost_cheque_book: "A cheque book is missing. Ask the bank about its official stop-payment process for affected cheque leaves.",
  suspected_unauthorised_activity: "You suspect activity you did not authorise. Contact the bank's official fraud-reporting channel promptly.",
};

async function prepareIncident(payload: {
  incident_kind: IncidentKind;
  bank_name?: string;
  incident_date?: string;
  masked_reference?: string;
  user_notes?: string;
}): Promise<IncidentResult> {
  const base = (import.meta.env.VITE_API_BASE_URL ?? "").replace(/\/$/, "");
  const response = await fetch(base + "/api/v1/modules/mod_03/prepare", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(payload),
  });
  const data = await response.json();
  if (!response.ok) {
    const detail = Array.isArray(data.detail)
      ? data.detail.map((item: { msg?: string }) => item.msg ?? "Invalid input").join("; ")
      : typeof data.detail === "string" ? data.detail : "The incident draft could not be prepared.";
    throw new Error(detail);
  }
  return data as IncidentResult;
}

export default function LostChequeAtmIncident() {
  const [kind, setKind] = useState<IncidentKind>("lost_card");
  const [bankName, setBankName] = useState("");
  const [incidentDate, setIncidentDate] = useState("");
  const [maskedReference, setMaskedReference] = useState("");
  const [notes, setNotes] = useState("");
  const [result, setResult] = useState<IncidentResult | null>(null);
  const [error, setError] = useState("");
  const [loading, setLoading] = useState(false);

  async function submit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    setError("");
    setResult(null);
    setLoading(true);
    try {
      const payload = {
        incident_kind: kind,
        ...(bankName.trim() ? { bank_name: bankName.trim() } : {}),
        ...(incidentDate ? { incident_date: incidentDate } : {}),
        ...(maskedReference.trim() ? { masked_reference: maskedReference.trim() } : {}),
        ...(notes.trim() ? { user_notes: notes.trim() } : {}),
      };
      setResult(await prepareIncident(payload));
    } catch (caught) {
      setError(caught instanceof Error ? caught.message : "Network error. Check your connection and try again.");
    } finally {
      setLoading(false);
    }
  }

  return <section id="mod-03-title" className="panel leave-panel" aria-labelledby="mod-03-heading">
    <div className="panel-heading">
      <div><p className="eyebrow">SERVICE MODULE · MOD-03</p><h2 id="mod-03-heading">Lost Cheque / ATM Card Incident Preparation</h2></div>
    </div>
    <p className="leave-description">Prepare a factual incident note and a safe next-step checklist. This service cannot contact your bank or perform a banking action.</p>
    <div className="leave-result" role="note">
      <strong>Important:</strong> If a card or cheque book is missing, contact your bank promptly using a channel independently verified from official bank materials. Never share a PIN, OTP, CVV, password, full card number or full account number here.
    </div>
    <form className="leave-form" onSubmit={submit}>
      <label htmlFor="mod-03-kind">Incident type
        <select id="mod-03-kind" value={kind} onChange={event => setKind(event.target.value as IncidentKind)}>
          <option value="lost_card">Lost payment card</option>
          <option value="lost_cheque_book">Lost cheque book</option>
          <option value="suspected_unauthorised_activity">Suspected unauthorised activity</option>
        </select>
      </label>
      <p className="demo-note">{descriptions[kind]}</p>
      <label htmlFor="mod-03-bank">Bank name (optional)
        <input id="mod-03-bank" value={bankName} onChange={event => setBankName(event.target.value)} maxLength={100} autoComplete="organization" />
      </label>
      <label htmlFor="mod-03-date">Approximate incident date (optional)
        <input id="mod-03-date" type="date" value={incidentDate} onChange={event => setIncidentDate(event.target.value)} />
      </label>
      <label htmlFor="mod-03-reference">Masked reference only (optional)
        <input id="mod-03-reference" value={maskedReference} onChange={event => setMaskedReference(event.target.value)} placeholder="e.g. ****1234" maxLength={16} autoComplete="off" aria-describedby="mod-03-reference-help" />
        <small id="mod-03-reference-help">Use only a masked reference such as ****1234. Do not enter a full number.</small>
      </label>
      <label htmlFor="mod-03-notes">Brief incident notes (optional)
        <textarea id="mod-03-notes" rows={4} value={notes} onChange={event => setNotes(event.target.value)} maxLength={500} aria-describedby="mod-03-notes-help" />
        <small id="mod-03-notes-help">Do not include credentials, OTPs, PINs, CVVs or full account/card numbers.</small>
      </label>
      <button type="submit" disabled={loading}>{loading ? "Preparing…" : "Prepare incident draft"}</button>
    </form>
    {error && <p className="leave-error" role="alert">{error}</p>}
    {result && <section className="leave-result" aria-live="polite">
      <h3>Review your incident draft</h3>
      <p className="demo-note">Status: draft only · not saved · no bank connection · official status not verified.</p>
      <ul>{result.checklist.map(item => <li key={item}>{item}</li>)}</ul>
      <pre className="preview-output">{result.draft}</pre>
      <button type="button" className="copy-draft" onClick={() => void navigator.clipboard?.writeText(result.draft).catch(() => setError("Clipboard unavailable; select and copy the draft manually."))}>Copy draft</button>
      <p className="demo-note">{result.notice}</p>
    </section>}
  </section>;
}
