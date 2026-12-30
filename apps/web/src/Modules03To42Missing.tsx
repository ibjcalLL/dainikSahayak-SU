import { useState, type FormEvent } from "react";

type Result = Record<string, unknown>;
type Workflow = { id: string; title: string; endpoint: string; description: string; initial: string; boundary: string };

const workflows: Workflow[] = [
  { id:"mod-03", title:"Lost Cheque / ATM Card Incident Preparation", endpoint:"/api/v1/modules/mod_03/prepare", description:"Prepare a factual incident draft and checklist. Use only a masked card reference; never enter a full card/account number, PIN, OTP or CVV.", initial:JSON.stringify({incident_kind:"lost_card",bank_name:"",incident_date:"2026-12-30",masked_reference:"****1234",user_notes:""},null,2), boundary:"This does not block a card, stop a cheque or contact a bank." },
  { id:"mod-04", title:"House / Shop Rent Agreement Draft", endpoint:"/api/v1/modules/mod_04/draft", description:"Create an editable residential or commercial agreement draft from party, property and term details.", initial:JSON.stringify({agreement_kind:"residential",landlord_name:"",tenant_name:"",property_description:"",start_date:"2027-01-01",end_date:"2027-12-31",monthly_rent_inr:"10000.00",security_deposit_inr:"20000.00",notice_period_days:30},null,2), boundary:"Drafting aid only. No legal review, stamp-duty determination, signature or registration." },
  { id:"mod-05", title:"Lost Mobile / Document Police Complaint Draft", endpoint:"/api/v1/modules/mod_05/draft", description:"Prepare a factual lost-property report. Do not enter full IMEI or sensitive document numbers.", initial:JSON.stringify({incident_type:"mobile_phone",incident_date:"2026-12-30",location_description:"",item_description:"Mobile phone, make/model and distinguishing details",masked_reference:"****1234",facts_provided_by_user:"",actions_already_taken:""},null,2), boundary:"No police filing, FIR, device tracking, SIM blocking or case tracking." },
  { id:"mod-07", title:"Cash Memo / Retail Bill Preview", endpoint:"/api/v1/modules/mod_07/preview", description:"Calculate a local INR cash-memo preview from one or more item lines.", initial:JSON.stringify({seller_name:"",buyer_name:null,lines:[{description:"Item",quantity:"1",unit_price_inr:"100.00"}],currency:"INR"},null,2), boundary:"GST status is not calculated; no tax certification, durable invoice ledger or filing." },
  { id:"mod-08", title:"Customer Udhaar Ledger Preview", endpoint:"/api/v1/modules/mod_08/preview", description:"Enter customer alias and dated credit/repayment entries to calculate an outstanding balance.", initial:JSON.stringify({customer_alias:"Customer A",entries:[{entry_type:"credit",amount_inr:"500.00",entry_date:"2026-12-30",note:"User-entered credit"},{entry_type:"repayment",amount_inr:"100.00",entry_date:"2026-12-30",note:"User-entered repayment"}]},null,2), boundary:"Calculation only. No persistent ledger, reconciliation or reminder/message delivery." },
  { id:"mod-09", title:"Staff / Worker Salary Slip Preview", endpoint:"/api/v1/modules/mod_09/preview", description:"Prepare a pay-period calculation with decimal-string earnings and deductions.", initial:JSON.stringify({employee_label:"Employee A",pay_period_start:"2026-12-01",pay_period_end:"2026-12-31",earnings:[{label:"Basic pay",amount_inr:"15000.00"}],deductions:[{label:"Advance recovery",amount_inr:"1000.00"}]},null,2), boundary:"No payroll payment, statutory deduction determination or saved payslip." },
  { id:"mod-35", title:"LPG Gas & Water Connection Helper", endpoint:"/api/v1/modules/mod_35/prepare", description:"Prepare an LPG or water service request checklist using your locality and user-selected provider details.", initial:JSON.stringify({utility_type:"lpg",locality:"Kolkata",provider_name_user_selected:"",consumer_reference_masked:"**1234",request_category:"new_connection_information",contact_preference:"needs_official_channel_guidance",issue_summary:"Please explain the official new connection process and required documents.",language:"en"},null,2), boundary:"No live provider lookup, connection request, billing action or emergency response." },
  { id:"mod-36", title:"Income & Scholarship Certificate Preparation", endpoint:"/api/v1/modules/mod_36/prepare", description:"Prepare a user-reviewed scholarship/certificate checklist. All income details are self-reported.", initial:JSON.stringify({applicant_name:"",student_name:"",institution_name:"",institution_location:"",course_or_grade:"",academic_year:"2026-27",scholarship_or_scheme_name:"",state_or_union_territory:"West Bengal",district:"Kolkata",income_sources:["salary"],annual_household_income_band:"prefer_not_to_say",document_categories:["student_identity","academic_record","admission_or_fee_receipt"],applicant_notes:"",language:"en"},null,2), boundary:"Not an income certificate, eligibility decision or scholarship approval." },
  { id:"mod-37", title:"Family Budget & Expense Manager Preview", endpoint:"/api/v1/modules/mod_37/preview", description:"Calculate household totals from user-entered category budgets and entries. Use unique UUIDs for entry_id.", initial:JSON.stringify({currency:"INR",period_start:"2026-12-01",period_end:"2026-12-31",category_budgets:[{category:"Groceries",limit:"8000.00"},{category:"Utilities",limit:"3000.00"}],entries:[{entry_id:"11111111-1111-4111-8111-111111111111",entry_type:"expense",amount:"500.00",transaction_date:"2026-12-30",category:"Groceries",source_type:"user_entered",description:"Market"}]},null,2), boundary:"No bank connection, storage, sync, sharing or export. Imported values are not independently verified." },
  { id:"mod-38", title:"Medicine & Health Reminder Preparation", endpoint:"/api/v1/modules/mod_38/prepare", description:"Prepare a review-only reminder preview from instructions you have already received. Do not use this to decide a dose or treatment.", initial:JSON.stringify({medicine_label:"User-entered label",schedule_text:"Enter the exact clinician/package instruction",start_date:"2026-12-30",end_date:null,reminder_time:"09:00",timezone_name:"Asia/Kolkata",repeat_rule:"daily",weekdays:[],user_confirms_transcription:false},null,2), boundary:"No reminder is saved or scheduled. This does not interpret prescriptions, recommend doses or verify that medicine was taken." },
  { id:"mod-42", title:"Government Scheme Discovery Filter", endpoint:"/api/v1/modules/mod_42/search", description:"Filter listings that you supply. Each listing must include an HTTPS official source URL and publication/update date.", initial:JSON.stringify({query:"scholarship",jurisdiction:"West Bengal",category:"education",listings:[{scheme_name:"Example scheme — replace with verified listing",jurisdiction:"West Bengal",category:"education",official_source_url:"https://example.gov.in/",published_or_updated:"2026-12-01",effective_until:null}]},null,2), boundary:"No live government catalogue, independent source verification, eligibility decision or application submission." }
];

async function post(endpoint: string, body: unknown): Promise<Result> {
  const base = (import.meta.env.VITE_API_BASE_URL ?? "").replace(/\/$/, "");
  const response = await fetch(base + endpoint, { method:"POST", headers:{"Content-Type":"application/json"}, body:JSON.stringify(body) });
  const data = await response.json();
  if (!response.ok) {
    const detail = Array.isArray(data.detail) ? data.detail.map((item:{msg?:string})=>item.msg ?? "Invalid input").join("; ") : typeof data.detail === "string" ? data.detail : "The API could not prepare this workflow.";
    throw new Error(detail);
  }
  return data as Result;
}

function WorkflowCard({ workflow }: { workflow: Workflow }) {
  const [raw,setRaw] = useState(workflow.initial);
  const [result,setResult] = useState<Result|null>(null);
  const [error,setError] = useState("");
  const [loading,setLoading] = useState(false);
  async function submit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault(); setError(""); setResult(null);
    let body: unknown;
    try { body = JSON.parse(raw); } catch { setError("Enter valid JSON before preparing the preview."); return; }
    setLoading(true);
    try { setResult(await post(workflow.endpoint,body)); }
    catch (caught) { setError(caught instanceof Error ? caught.message : "Network error. Check the API connection."); }
    finally { setLoading(false); }
  }
  return <section id={workflow.id+"-title"} className="panel leave-panel" aria-labelledby={workflow.id+"-heading"}>
    <div className="panel-heading"><div><p className="eyebrow">SERVICE MODULE · {workflow.id.toUpperCase()}</p><h2 id={workflow.id+"-heading"}>{workflow.title}</h2></div></div>
    <p className="leave-description">{workflow.description}</p>
    <form className="leave-form" onSubmit={submit}>
      <label htmlFor={workflow.id+"-payload"}>Workflow details (JSON)</label>
      <textarea id={workflow.id+"-payload"} rows={10} spellCheck={false} required value={raw} onChange={event=>setRaw(event.target.value)} aria-describedby={workflow.id+"-help"} />
      <small id={workflow.id+"-help"}>Edit the sample values. Keep field names and value types as shown; the API validates required fields.</small>
      <button type="submit" disabled={loading}>{loading ? "Preparing…" : "Prepare review preview"}</button>
    </form>
    {error && <p className="leave-error" role="alert">{error}</p>}
    {result && <section className="leave-result" aria-live="polite"><h3>API response</h3><pre className="preview-output">{JSON.stringify(result,null,2)}</pre><p className="demo-note">{workflow.boundary}</p><button type="button" className="copy-draft" onClick={()=>void navigator.clipboard?.writeText(JSON.stringify(result,null,2)).catch(()=>setError("Clipboard unavailable; select and copy the result manually."))}>Copy response</button></section>}
    {!result && <p className="demo-note">{workflow.boundary}</p>}
  </section>;
}

export default function Modules03To42Missing() {
  return <div className="module-workflows">{workflows.map(workflow=><WorkflowCard key={workflow.id} workflow={workflow}/>)}</div>;
}
