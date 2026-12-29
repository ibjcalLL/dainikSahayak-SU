import { useState, type FormEvent } from "react";

type Field = { name: string; label: string; required?: boolean; type?: "date" | "number" | "select" | "textarea"; options?: string[]; maxLength?: number };
type Workflow = { id: string; title: string; description: string; endpoint: string; fields: Field[]; fixed?: Record<string, unknown> };

const workflows: Workflow[] = [
  { id: "mod_25", title: "Employer No Objection Certificate (NOC)", description: "Prepare an employee request or an unissued employer template. This does not create employer consent or an official NOC.", endpoint: "/api/v1/modules/mod_25/draft", fields: [
    { name: "workflow", label: "Document type", type: "select", required: true, options: ["employee_request", "employer_template"] },
    { name: "employee_name", label: "Employee name", required: true }, { name: "employer_name", label: "Employer / organisation", required: true },
    { name: "recipient_name", label: "Recipient name" }, { name: "employee_role", label: "Employee role" }, { name: "purpose", label: "Purpose", required: true },
    { name: "effective_date", label: "Effective date", type: "date" }, { name: "expiry_date", label: "Expiry date", type: "date" },
    { name: "conditions", label: "Conditions or context", type: "textarea" }, { name: "signatory_role", label: "Employer signatory role (required for template)" }
  ] },
  { id: "mod_26", title: "Job Resignation Letter", description: "Create an editable letter using your dates and notice period. Contractual obligations and employer acceptance are not assessed.", endpoint: "/api/v1/modules/mod_26/draft", fields: [
    { name: "employee_name", label: "Your name", required: true }, { name: "recipient_name", label: "Recipient name", required: true },
    { name: "organisation", label: "Organisation", required: true }, { name: "job_title", label: "Job title", required: true },
    { name: "notice_date", label: "Notice date", type: "date", required: true }, { name: "proposed_last_working_day", label: "Proposed last working day", type: "date", required: true },
    { name: "notice_period_days", label: "Notice period in days (as stated by you)", type: "number", required: true },
    { name: "reason", label: "Optional reason", type: "textarea" }, { name: "handover_notes", label: "Handover notes", type: "textarea" }
  ] },
  { id: "mod_27", title: "Traditional Marriage Biodata Formatter", description: "Format optional adult-provided profile details. No compatibility scoring, sensitive-trait inference or sharing.", endpoint: "/api/v1/modules/mod_27/draft", fixed: { adult_confirmed: true }, fields: [
    { name: "full_name", label: "Full name", required: true }, { name: "preferred_language", label: "Preferred language", required: true, type: "select", options: ["English", "বাংলা", "Banglish", "हिन्दी", "Hinglish"] },
    { name: "education_summary", label: "Education (optional)", type: "textarea" }, { name: "work_summary", label: "Work (optional)", type: "textarea" },
    { name: "interests", label: "Interests (optional)", type: "textarea" }, { name: "family_details", label: "Family details (optional)", type: "textarea" }, { name: "contact_details", label: "Contact details (optional)", maxLength: 160 }
  ] },
  { id: "mod_28", title: "Money Recovery / Cheque Bounce Reminder", description: "Prepare a neutral payment reminder. Payment status is unverified; this is not a legal notice and nothing is sent.", endpoint: "/api/v1/modules/mod_28/draft", fields: [
    { name: "sender_name", label: "Your name", required: true }, { name: "recipient_name", label: "Recipient name", required: true },
    { name: "amount_inr", label: "Amount in INR (e.g. 1250.00)", required: true }, { name: "due_date", label: "Due date", type: "date", required: true },
    { name: "payment_purpose", label: "Payment purpose", required: true }, { name: "reference_note", label: "Reference (optional)" }, { name: "additional_message", label: "Additional message (optional)", type: "textarea" }
  ] },
  { id: "mod_29", title: "Aadhaar / PAN / Voter ID Helper", description: "General preparation checklist only. Never enter identity numbers, OTPs, PINs or passwords.", endpoint: "/api/v1/modules/mod_29/guide", fixed: { applicant_is_adult: true }, fields: [
    { name: "document_type", label: "Document", required: true, type: "select", options: ["aadhaar", "pan", "voter_id"] },
    { name: "task", label: "What do you need?", required: true, type: "select", options: ["update_contact", "correct_details", "download_or_reprint", "check_application"] },
    { name: "language", label: "Guidance language", required: true, type: "select", options: ["en", "bn", "bn-Latn", "hi", "hi-Latn"] }
  ] }
];

function WorkflowCard({ workflow }: { workflow: Workflow }) {
  const [values, setValues] = useState<Record<string, string>>({});
  const [result, setResult] = useState<Record<string, unknown> | null>(null);
  const [error, setError] = useState("");
  const [loading, setLoading] = useState(false);
  async function submit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault(); setError(""); setResult(null); setLoading(true);
    const body: Record<string, unknown> = { ...(workflow.fixed ?? {}) };
    for (const field of workflow.fields) {
      const value = values[field.name] ?? "";
      if (value !== "") body[field.name] = field.name === "notice_period_days" ? Number(value) : value;
      else if (field.name === "effective_date" || field.name === "expiry_date" || field.name === "recipient_name" || field.name === "employee_role" || field.name === "conditions" || field.name === "signatory_role" || field.name === "reason" || field.name === "handover_notes" || field.name === "education_summary" || field.name === "work_summary" || field.name === "interests" || field.name === "family_details" || field.name === "contact_details" || field.name === "reference_note" || field.name === "additional_message") body[field.name] = null;
    }
    try {
      const base = (import.meta.env.VITE_API_BASE_URL ?? "").replace(/\/$/, "");
      const response = await fetch(base + workflow.endpoint, { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(body) });
      const data = await response.json();
      if (!response.ok) {
        const detail = Array.isArray(data.detail) ? data.detail.map((item: { msg?: string }) => item.msg ?? "Invalid input").join("; ") : typeof data.detail === "string" ? data.detail : "Unable to prepare this workflow.";
        throw new Error(detail);
      }
      setResult(data);
    } catch (caught) { setError(caught instanceof Error ? caught.message : "Network error. Check the API connection and try again."); }
    finally { setLoading(false); }
  }
  const draft = typeof result?.draft === "string" ? result.draft : result ? JSON.stringify(result, null, 2) : "";
  return <section className="panel leave-panel" id={workflow.id} aria-labelledby={workflow.id + "-title"}>
    <div className="panel-heading"><div><p className="eyebrow">SERVICE MODULE · {workflow.id.toUpperCase()}</p><h2 id={workflow.id + "-title"}>{workflow.title}</h2></div></div>
    <p className="leave-description">{workflow.description}</p>
    <form className="leave-form" onSubmit={submit}>
      {workflow.fields.map(field => <label key={field.name}>{field.label}
        {field.type === "select" ? <select required={field.required} value={values[field.name] ?? ""} onChange={event => setValues(current => ({ ...current, [field.name]: event.target.value }))}><option value="">Choose…</option>{field.options?.map(option => <option key={option} value={option}>{option}</option>)}</select>
          : field.type === "textarea" ? <textarea required={field.required} maxLength={field.maxLength ?? 500} rows={3} value={values[field.name] ?? ""} onChange={event => setValues(current => ({ ...current, [field.name]: event.target.value }))} />
          : <input required={field.required} type={field.type ?? "text"} maxLength={field.maxLength ?? 180} min={field.type === "number" ? 0 : undefined} max={field.type === "number" ? 365 : undefined} value={values[field.name] ?? ""} onChange={event => setValues(current => ({ ...current, [field.name]: event.target.value }))} />}
      </label>)}
      <button type="submit" disabled={loading}>{loading ? "Preparing…" : workflow.id === "mod_29" ? "Show preparation checklist" : "Generate editable draft"}</button>
    </form>
    {error && <p className="leave-error" role="alert">{error}</p>}
    {result && <section className="leave-result" aria-live="polite"><div className="panel-heading"><h3>{workflow.id === "mod_29" ? "Guidance preview" : "Editable draft"}</h3><button type="button" className="copy-draft" onClick={() => void navigator.clipboard?.writeText(draft).catch(() => setError("Clipboard unavailable; select and copy the text manually."))}>Copy</button></div><pre className="draft-preview">{draft}</pre><p className="demo-note">{String(result.notice ?? "Review all details before use. No external submission or approval is performed.")}</p></section>}
  </section>;
}

export default function Modules25To29() {
  return <>{workflows.map(workflow => <WorkflowCard key={workflow.id} workflow={workflow} />)}</>;
}
