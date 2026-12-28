import { useMemo, useState, type FormEvent } from "react";

type RequestType = "kyc" | "mobile";

const checklist: Record<RequestType, string[]> = {
  kyc: [
    "Check the bank's official KYC requirements before visiting.",
    "Keep only the identity/address documents requested by the bank.",
    "Use the bank's official branch, website or app to submit documents.",
    "Ask the bank for an acknowledgement or reference after submission."
  ],
  mobile: [
    "Confirm the registered-mobile update process through the bank's official channel.",
    "Check whether an in-person visit or additional identity verification is required.",
    "Never share an OTP, PIN, password or full card details with anyone.",
    "Confirm the new registered number directly with the bank."
  ]
};

export default function BankKycUpdate() {
  const [requestType, setRequestType] = useState<RequestType>("kyc");
  const [bankName, setBankName] = useState("");
  const [maskedReference, setMaskedReference] = useState("");
  const [completed, setCompleted] = useState<boolean[]>([]);
  const [reviewed, setReviewed] = useState(false);
  const [error, setError] = useState("");
  const [draft, setDraft] = useState("");

  const tasks = useMemo(() => checklist[requestType], [requestType]);

  function changeType(value: RequestType) {
    setRequestType(value);
    setCompleted([]);
    setReviewed(false);
    setDraft("");
    setError("");
  }

  function createDraft(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    const bank = bankName.trim();
    const reference = maskedReference.trim();
    if (!bank || bank.length > 80 || /[<>\u0000-\u001f]/.test(bank)) {
      setError("Enter a valid bank name (1–80 characters).");
      return;
    }
    if (reference && (!/^[Xx*•]{2,12}[0-9]{2,4}$/.test(reference) || reference.length > 16)) {
      setError("Use a masked reference only, such as XXXX1234. Do not enter a full account number.");
      return;
    }
    setError("");
    setDraft([
      requestType === "kyc" ? "BANK KYC PREPARATION — DRAFT" : "REGISTERED MOBILE UPDATE — DRAFT",
      `Bank: ${bank}`,
      reference ? `Masked reference: ${reference}` : "",
      "",
      "Please guide me through the official process and confirm the current document requirements.",
      "",
      "This is a user-prepared draft only. It has not been sent to or verified by the bank."
    ].filter(Boolean).join("\n"));
    setReviewed(false);
  }

  return <section className="panel module-workflow" aria-labelledby="bank-kyc-title">
    <div className="panel-heading">
      <div><p className="eyebrow">SR-04 · MOD_02 · BANKING SUPPORT</p><h2 id="bank-kyc-title">Bank KYC &amp; mobile number update</h2>
        <p>Prepare a checklist and an editable request draft. Complete identity checks only through your bank's authorised channels.</p></div>
      <span className="count-pill">Preparation</span>
    </div>
    <div className="item-dashboard-facts">
      <div><span>Workflow</span><strong>Guided preparation</strong></div>
      <div><span>External bank connection</span><strong>Not connected</strong></div>
      <div><span>Data handling</span><strong>In-memory draft only</strong></div>
    </div>
    <div className="directory-tabs" role="group" aria-label="Choose bank request">
      <button type="button" aria-pressed={requestType === "kyc"} onClick={() => changeType("kyc")}>KYC update</button>
      <button type="button" aria-pressed={requestType === "mobile"} onClick={() => changeType("mobile")}>Mobile number change</button>
    </div>
    <div className="item-dashboard-notice"><strong>Security reminder</strong><p>Never enter or share passwords, PINs, OTPs, CVVs, full card numbers or full bank account numbers in this tool.</p></div>
    <form className="module-form" onSubmit={createDraft}>
      <label>Bank name
        <input value={bankName} onChange={event => setBankName(event.target.value)} maxLength={80} autoComplete="off" required />
      </label>
      <label>Optional masked customer reference
        <input value={maskedReference} onChange={event => setMaskedReference(event.target.value)} maxLength={16} placeholder="XXXX1234" autoComplete="off" />
      </label>
      <button type="submit">Prepare editable request draft</button>
    </form>
    {error && <p className="leave-error" role="alert">{error}</p>}
    <div className="module-checklist">
      <h3>Your preparation checklist</h3>
      {tasks.map((task, index) => <label key={task}>
        <input type="checkbox" checked={completed[index] ?? false} onChange={event => setCompleted(current => tasks.map((_, i) => i === index ? event.target.checked : current[i] ?? false))} />
        <span>{task}</span>
      </label>)}
    </div>
    {draft && <section className="item-dashboard" aria-labelledby="bank-kyc-draft-title">
      <h3 id="bank-kyc-draft-title">Review your draft</h3>
      <textarea value={draft} onChange={event => { setDraft(event.target.value); setReviewed(false); }} rows={8} maxLength={3000} aria-label="Editable bank request draft" />
      <label><input type="checkbox" checked={reviewed} onChange={event => setReviewed(event.target.checked)} /> I have reviewed this draft and understand it is not a bank submission.</label>
      <p className="demo-note" role="status">{reviewed ? "Review acknowledged in this session. No information has been sent or saved." : "Review the wording before copying it into your bank's official channel."}</p>
    </section>}
    <p className="demo-note">Prototype boundary: this workflow does not verify identity, store records, contact a bank, submit requests or confirm completion. Checklist items are generic, not bank-specific advice.</p>
  </section>;
}
