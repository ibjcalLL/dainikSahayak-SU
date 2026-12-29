import { type FormEvent, useState } from "react";

type Preview = Record<string, unknown>;
const apiBase = (import.meta.env.VITE_API_BASE_URL ?? "").replace(/\/$/, "");

async function prepare(path: string, body: unknown): Promise<Preview> {
  const response = await fetch(`${apiBase}${path}`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(body),
  });
  const payload = await response.json();
  if (!response.ok) {
    const detail = Array.isArray(payload.detail)
      ? payload.detail.map((item: { msg?: string }) => item.msg ?? "Invalid input").join("; ")
      : typeof payload.detail === "string" ? payload.detail : "Unable to prepare preview.";
    throw new Error(detail);
  }
  return payload as Preview;
}

function PreviewResult({ value }: { value: Preview | null }) {
  if (!value) return null;
  return <section className="leave-result" aria-live="polite">
    <h3>Review preview</h3>
    <pre className="preview-output">{JSON.stringify(value, null, 2)}</pre>
    <p className="demo-note">Preparation only. Nothing was submitted, saved, verified or scheduled.</p>
  </section>;
}

export default function Modules43To46() {
  const [documentType, setDocumentType] = useState("Driving licence");
  const [owner, setOwner] = useState("Self");
  const [maskedReference, setMaskedReference] = useState("XXXX1234");
  const [expiryDate, setExpiryDate] = useState("");
  const [expiryResult, setExpiryResult] = useState<Preview | null>(null);
  const [department, setDepartment] = useState("");
  const [jurisdiction, setJurisdiction] = useState("Kolkata");
  const [incidentDate, setIncidentDate] = useState("");
  const [facts, setFacts] = useState("");
  const [remedy, setRemedy] = useState("");
  const [grievanceResult, setGrievanceResult] = useState<Preview | null>(null);
  const [language, setLanguage] = useState("bn");
  const [topics, setTopics] = useState("daily_tasks, documents");
  const [accessibility, setAccessibility] = useState("large_text, simple_steps");
  const [contactOptIn, setContactOptIn] = useState(false);
  const [contactLabel, setContactLabel] = useState("");
  const [contactRelationship, setContactRelationship] = useState("");
  const [supportResult, setSupportResult] = useState<Preview | null>(null);
  const [query, setQuery] = useState("assistant");
  const [jobTitle, setJobTitle] = useState("Office Assistant");
  const [employer, setEmployer] = useState("");
  const [jobLocation, setJobLocation] = useState("Kolkata");
  const [sourceUrl, setSourceUrl] = useState("");
  const [asksForFee, setAsksForFee] = useState(false);
  const [jobResult, setJobResult] = useState<Preview | null>(null);
  const [error, setError] = useState("");
  const [loading, setLoading] = useState(false);

  async function submit(event: FormEvent, path: string, body: unknown, done: (value: Preview) => void) {
    event.preventDefault();
    setLoading(true);
    setError("");
    try { done(await prepare(path, body)); }
    catch (caught) { setError(caught instanceof Error ? caught.message : "Network error. Check the API connection."); }
    finally { setLoading(false); }
  }

  return <div className="module-workflows">
    <section id="mod-43-title" className="panel" aria-labelledby="mod-43-heading">
      <div className="panel-heading"><div><p className="eyebrow">SERVICE MODULE · MOD_43</p><h2 id="mod-43-heading">Document Expiry &amp; Renewal Reminder</h2></div></div>
      <p className="leave-description">Prepare an expiry-date reminder plan. No reminder is saved or delivered and document authenticity is not checked.</p>
      <form className="leave-form" onSubmit={event => submit(event, "/api/v1/modules/mod_43/prepare", {
        document_type: documentType, owner_label: owner, masked_reference: maskedReference,
        expiry_date: expiryDate, reminder_offsets_days: [30, 7, 1],
      }, setExpiryResult)}>
        <label>Document type<input required maxLength={100} value={documentType} onChange={e => setDocumentType(e.target.value)} /></label>
        <label>Owner label<input required maxLength={100} value={owner} onChange={e => setOwner(e.target.value)} /></label>
        <label>Masked reference only<input maxLength={32} value={maskedReference} onChange={e => setMaskedReference(e.target.value)} /><small>Never enter a full document number.</small></label>
        <label>Expiry date<input required type="date" value={expiryDate} onChange={e => setExpiryDate(e.target.value)} /></label>
        <button type="submit" disabled={loading || !expiryDate}>Prepare reminder plan</button>
      </form>
      <PreviewResult value={expiryResult} />
    </section>

    <section id="mod-44-title" className="panel" aria-labelledby="mod-44-heading">
      <div className="panel-heading"><div><p className="eyebrow">SERVICE MODULE · MOD_44</p><h2 id="mod-44-heading">Public Grievance &amp; Complaint Draft</h2></div></div>
      <p className="leave-description">Prepare a factual draft for review. The service does not identify the official channel or submit a complaint.</p>
      <form className="leave-form" onSubmit={event => submit(event, "/api/v1/modules/mod_44/prepare", {
        department, jurisdiction, incident_date: incidentDate, facts, desired_remedy: remedy,
      }, setGrievanceResult)}>
        <label>Department<input required minLength={2} maxLength={120} value={department} onChange={e => setDepartment(e.target.value)} /></label>
        <label>Jurisdiction<input required minLength={2} maxLength={120} value={jurisdiction} onChange={e => setJurisdiction(e.target.value)} /></label>
        <label>Incident date<input required type="date" value={incidentDate} onChange={e => setIncidentDate(e.target.value)} /></label>
        <label>Facts (20–5,000 characters)<textarea required minLength={20} maxLength={5000} value={facts} onChange={e => setFacts(e.target.value)} /></label>
        <label>Requested remedy<textarea required minLength={5} maxLength={1000} value={remedy} onChange={e => setRemedy(e.target.value)} /></label>
        <button type="submit" disabled={loading || !incidentDate}>Prepare complaint draft</button>
      </form>
      <PreviewResult value={grievanceResult} />
    </section>

    <section id="mod-45-title" className="panel" aria-labelledby="mod-45-heading">
      <div className="panel-heading"><div><p className="eyebrow">SERVICE MODULE · MOD_45</p><h2 id="mod-45-heading">Senior Citizen Support Planner</h2></div></div>
      <p className="leave-description">Choose support topics and accessibility preferences. Contact details are included only after explicit opt-in; no one is contacted.</p>
      <form className="leave-form" onSubmit={event => submit(event, "/api/v1/modules/mod_45/plan", {
        preferred_language: language,
        assistance_topics: topics.split(",").map(value => value.trim()).filter(Boolean),
        accessibility_preferences: accessibility.split(",").map(value => value.trim()).filter(Boolean),
        trusted_contact_opt_in: contactOptIn,
        ...(contactOptIn ? { trusted_contact_label: contactLabel, trusted_contact_relationship: contactRelationship } : {}),
      }, setSupportResult)}>
        <label>Preferred language<select value={language} onChange={e => setLanguage(e.target.value)}><option value="bn">বাংলা</option><option value="hi">हिन्दी</option><option value="en">English</option><option value="other">Other</option></select></label>
        <label>Support topics (comma-separated: digital_services, transport, community, documents, daily_tasks)<input required value={topics} onChange={e => setTopics(e.target.value)} /></label>
        <label>Accessibility preferences (comma-separated: large_text, high_contrast, simple_steps, screen_reader, voice_guidance)<input value={accessibility} onChange={e => setAccessibility(e.target.value)} /></label>
        <label className="checkbox-label"><input type="checkbox" checked={contactOptIn} onChange={e => setContactOptIn(e.target.checked)} /> I explicitly opt in to include a trusted contact in this preview.</label>
        {contactOptIn && <>
          <label>Contact label<input required maxLength={100} value={contactLabel} onChange={e => setContactLabel(e.target.value)} /></label>
          <label>Relationship<input required maxLength={60} value={contactRelationship} onChange={e => setContactRelationship(e.target.value)} /></label>
        </>}
        <button type="submit" disabled={loading || (contactOptIn && (!contactLabel.trim() || !contactRelationship.trim()))}>Prepare support plan</button>
      </form>
      <PreviewResult value={supportResult} />
    </section>

    <section id="mod-46-title" className="panel" aria-labelledby="mod-46-heading">
      <div className="panel-heading"><div><p className="eyebrow">SERVICE MODULE · MOD_46</p><h2 id="mod-46-heading">Job Listing Filter &amp; Fee-Risk Check</h2></div></div>
      <p className="leave-description">Filter one listing you provide. The listing, employer and freshness are not independently verified. Treat any upfront fee request as a warning.</p>
      <form className="leave-form" onSubmit={event => submit(event, "/api/v1/modules/mod_46/filter", {
        query, location: jobLocation,
        listings: [{ title: jobTitle, employer, location: jobLocation, source_url: sourceUrl, asks_for_fee: asksForFee }],
      }, setJobResult)}>
        <label>Search term<input required minLength={2} maxLength={100} value={query} onChange={e => setQuery(e.target.value)} /></label>
        <label>Job title<input required minLength={2} maxLength={160} value={jobTitle} onChange={e => setJobTitle(e.target.value)} /></label>
        <label>Employer<input required minLength={2} maxLength={160} value={employer} onChange={e => setEmployer(e.target.value)} /></label>
        <label>Location<input required minLength={2} maxLength={120} value={jobLocation} onChange={e => setJobLocation(e.target.value)} /></label>
        <label>Listing HTTPS URL<input required type="url" minLength={12} maxLength={500} value={sourceUrl} onChange={e => setSourceUrl(e.target.value)} /></label>
        <label className="checkbox-label"><input type="checkbox" checked={asksForFee} onChange={e => setAsksForFee(e.target.checked)} /> Listing asks for an upfront fee</label>
        <button type="submit" disabled={loading || !sourceUrl.trim() || !employer.trim()}>Filter supplied listing</button>
      </form>
      <PreviewResult value={jobResult} />
    </section>
    {error && <p className="leave-error" role="alert">{error}</p>}
  </div>;
}
