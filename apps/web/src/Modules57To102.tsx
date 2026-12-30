import { type FormEvent, type ReactNode, useState } from "react";

type FieldValue = string | boolean;
type Result = Record<string, unknown>;
type ModuleSpec = { title: string; fields: string; required: string };
const apiBase = (import.meta.env.VITE_API_BASE_URL ?? "").replace(/\/$/, "");
const SPECS: Record<number, ModuleSpec> = {
  58: { title: "Farm Equipment Rental Manager", fields: "equipment rental_start rental_end hours_estimate location provider_label quoted_cost", required: "equipment rental_start rental_end location" },
  59: { title: "Dairy & Livestock Manager", fields: "species animal_count record_date feed_note observation_note location", required: "species animal_count record_date" },
  60: { title: "Farmer Marketplace", fields: "item seller_label price currency location description listing_status", required: "item seller_label price location" },
  61: { title: "Fisheries & Poultry Manager", fields: "activity species stock_count record_date feed_note observation_note location", required: "activity species stock_count record_date" },
  62: { title: "Family Emergency Contact Manager", fields: "contact_label relationship_label sharing_opt_in preferred_language emergency_note", required: "contact_label relationship_label sharing_opt_in" },
  63: { title: "Family Document Vault", fields: "document_label document_category owner_label masked_reference expiry_date sharing_scope", required: "document_label document_category owner_label sharing_scope" },
  64: { title: "Household Maintenance Manager", fields: "asset_label maintenance_task due_date warranty_expiry provider_label estimated_cost notes", required: "asset_label maintenance_task due_date" },
  65: { title: "Home Inventory Manager", fields: "item category owner_label purchase_date purchase_price warranty_expiry masked_serial location", required: "item category owner_label" },
  66: { title: "Family Task & Responsibility Manager", fields: "task assignee_label due_date priority recurrence sharing_scope", required: "task assignee_label due_date priority" },
  67: { title: "Travel & Journey Planner", fields: "origin destination travel_date travel_mode traveller_count budget_amount accessibility_notes stops", required: "origin destination travel_date travel_mode traveller_count" },
  68: { title: "Personal Goal & Habit Tracker", fields: "goal habit frequency target_value start_date review_date reflection", required: "goal habit frequency start_date" },
  69: { title: "Birthday, Anniversary & Occasion Manager", fields: "occasion_label occasion_date calendar_system reminder_offsets_days language greeting_preference", required: "occasion_label occasion_date calendar_system" },
  70: { title: "Personal Loan & Debt Manager", fields: "obligation_label principal annual_rate_percent start_date due_date payment_amount payment_note", required: "obligation_label principal annual_rate_percent start_date" },
  71: { title: "Bank Transaction & Account Book", fields: "account_label transaction_date description direction amount category reference_masked source_type", required: "account_label transaction_date description direction amount source_type" },
  72: { title: "Personal Income & Tax Record Manager", fields: "period_label record_kind document_label record_date currency amount", required: "period_label record_kind record_date" },
  73: { title: "Small Business Stock & Inventory Manager", fields: "item_label sku_masked quantity unit reorder_threshold record_date", required: "item_label quantity unit" },
  74: { title: "Supplier & Vendor Management", fields: "vendor_label category contact_label terms_label review_date", required: "vendor_label category" },
  75: { title: "Business Customer CRM", fields: "customer_label segment contact_preference next_follow_up_date consent_to_contact", required: "customer_label segment" },
  76: { title: "Business Sales & Performance Dashboard", fields: "period_label metric_name metric_value currency source_label", required: "period_label metric_name metric_value" },
  77: { title: "Online Learning & Course Tracker", fields: "course_label provider_label start_date target_date progress_percent status", required: "course_label start_date" },
  78: { title: "Competitive Exam Preparation Centre", fields: "exam_label subject_label study_date topic_label target_score", required: "exam_label subject_label study_date" },
  79: { title: "Interview Preparation Assistant", fields: "role_label interview_date practice_topic practice_status", required: "role_label practice_topic" },
  80: { title: "Skill Development & Career Planner", fields: "skill_label target_role learning_action target_date progress_percent", required: "skill_label target_role" },
  81: { title: "Student Attendance & Academic Record Manager", fields: "class_label session_date attendance_status student_reference_masked", required: "class_label session_date attendance_status" },
  82: { title: "Doctor Appointment & Visit Manager", fields: "provider_label appointment_date appointment_mode visit_purpose_label", required: "provider_label appointment_date appointment_mode" },
  83: { title: "Health Record & Medical Report Vault", fields: "document_label document_kind document_date owner_reference_masked", required: "document_label document_kind" },
  84: { title: "Family Health & Vaccination Tracker", fields: "vaccine_label planned_date person_reference_masked status", required: "vaccine_label planned_date status" },
  85: { title: "Health Insurance & Claim Assistant", fields: "policy_label claim_reference_masked claim_date claim_stage", required: "policy_label claim_stage" },
  86: { title: "Fitness, Water & Wellness Tracker", fields: "activity_label activity_date duration_minutes water_ml self_reported_note", required: "activity_label activity_date" },
  87: { title: "Farm Land & Crop Planning Manager", fields: "plot_label area_value area_unit crop_label season_label sowing_date harvest_date soil_note", required: "plot_label area_value area_unit crop_label season_label" },
  88: { title: "Irrigation & Water Management Assistant", fields: "plot_label crop_stage irrigation_method water_source_label water_reading reading_unit observation_date schedule_preference", required: "plot_label irrigation_method water_source_label observation_date" },
  89: { title: "Farm Labour & Work Management", fields: "task_label plot_label worker_reference_masked assignment_date hours agreed_wage_note attendance_status completion_note", required: "task_label assignment_date attendance_status" },
  90: { title: "Agricultural Insurance & Claim Assistant", fields: "policy_reference_masked insurer_label crop_label season_label event_date observation_note evidence_label notice_date", required: "policy_reference_masked event_date observation_note" },
  91: { title: "Farmer Cooperative & Group Manager", fields: "group_label locality purpose member_reference_masked member_role membership_status meeting_date agenda_label", required: "group_label locality purpose" },
  92: { title: "Government Application Status Tracker", fields: "agency_label application_category reference_masked submission_date status_label observation_date source_label", required: "agency_label application_category status_label observation_date" },
  93: { title: "RTI Application Drafting Assistant", fields: "public_authority subject information_period question_text response_language applicant_reviewed", required: "public_authority subject question_text response_language applicant_reviewed" },
  94: { title: "Consumer Rights & Complaint Assistant", fields: "seller_or_provider_label product_or_service purchase_date issue_category issue_summary desired_resolution evidence_label", required: "seller_or_provider_label issue_category issue_summary desired_resolution" },
  95: { title: "Legal Notice & Reply Draft Assistant", fields: "document_type sender_role recipient_role issue_summary event_date requested_response_date source_reference", required: "document_type sender_role recipient_role issue_summary" },
  96: { title: "Public Service Directory", fields: "listing_name service_category locality public_contact hours_note source_reference verified_date listing_status", required: "listing_name service_category locality listing_status" },
  97: { title: "Email & Message Drafting Assistant", fields: "purpose audience tone language subject draft_text recipient_syntax_checked", required: "purpose audience tone language draft_text" },
  98: { title: "Image & Document Editing Studio", fields: "source_label operation output_format page_or_frame_count preview_confirmed", required: "source_label operation output_format" },
  99: { title: "QR Code & Barcode Utility", fields: "format payload_text human_label error_correction", required: "format payload_text human_label" },
  100: { title: "Password & Digital Account Safety Manager", fields: "service_nickname account_category safety_task completion_date review_date user_reported_complete", required: "service_nickname account_category safety_task" },
  101: { title: "Digital File Converter & Compressor", fields: "source_label input_format output_format operation quality_preset estimated_size_bytes output_previewed", required: "source_label input_format output_format operation" },
  102: { title: "Village-Specific Products & Artisan Marketplace", fields: "seller_display_label locality product_label category provenance_statement price_amount currency listing_state", required: "seller_display_label locality product_label category listing_state" },
};
const NUMERIC = new Set(["hours_estimate","quoted_cost","animal_count","stock_count","price","estimated_cost","purchase_price","traveller_count","budget_amount","target_value","principal","annual_rate_percent","payment_amount","amount","quantity","reorder_threshold","metric_value","target_score","progress_percent","duration_minutes","water_ml","area_value","water_reading","hours","price_amount","estimated_size_bytes","page_or_frame_count"]);
const BOOLEAN = new Set(["sharing_opt_in","consent_to_contact","applicant_reviewed","preview_confirmed","user_reported_complete","recipient_syntax_checked","output_previewed"]);
const ARRAY_FIELDS = new Set(["stops","reminder_offsets_days"]);
const DATE = new Set(["rental_start","rental_end","record_date","due_date","warranty_expiry","purchase_date","travel_date","start_date","review_date","occasion_date","transaction_date","next_follow_up_date","target_date","study_date","interview_date","session_date","appointment_date","document_date","planned_date","claim_date","activity_date","sowing_date","harvest_date","assignment_date","event_date","notice_date","meeting_date","submission_date","requested_response_date","verified_date","completion_date"]);
const CHOICES: Record<string,string[]> = {
 sharing_opt_in:["true","false"],sharing_scope:["private","explicit_grant_only"],priority:["low","normal","high"],
 travel_mode:["walk","cycle","transit","rail","bus","car","flight","other"],direction:["credit","debit"],
 attendance_status:["present","absent","excused","unknown"],membership_status:["invited","active","suspended","exited"],
applicant_reviewed:["true","false"],
 consent_to_contact:["true","false"],recipient_syntax_checked:["true","false"],
 preview_confirmed:["true","false"],user_reported_complete:["true","false"],output_previewed:["true","false"],
 listing_status:["draft","active","inactive","closed"],listing_state:["draft","preview_only","active","inactive"],
 status:["planned","in_progress","completed","cancelled","unknown"],currency:["INR","USD","BDT","OTHER"],
 source_type:["manual","statement","other"],calendar_system:["gregorian","bengali","hijri","other"],
 language:["bn","hi","en","other"],preferred_language:["bn","hi","en","other"],appointment_mode:["in_person","phone","video"],
 claim_stage:["not_started","submitted","under_review","resolved","rejected","unknown"],format:["QR","barcode"],
 error_correction:["low","medium","quartile","high"],quality_preset:["low","medium","high"],output_format:["pdf","jpg","png","webp","txt","csv","other"],
 input_format:["pdf","jpg","png","webp","docx","xlsx","txt","other"],operation:["prepare","convert","compress","draft","preview","record"],
};
function titleCase(s:string){return s.replaceAll("_"," ").replace(/\b\w/g,c=>c.toUpperCase());}
function Preview({value}:{value:Result|null}){return value?<section className="leave-result" aria-live="polite"><h3>Review preview</h3><pre className="preview-output">{JSON.stringify(value,null,2)}</pre><p className="demo-note">Validated input preview only. Nothing is saved, externally verified, submitted, paid or scheduled.</p></section>:null;}
export default function Modules57To102(){
 const [values,setValues]=useState<Record<number,Record<string,FieldValue>>>({});
 const [results,setResults]=useState<Record<number,Result|null>>({});
 const [quotes,setQuotes]=useState([{product:"Urea",market:"Local market",location:"Kolkata",seller_label:"Seller A",price:"",currency:"INR",quantity:"",unit:"kg",quote_date:""},{product:"Urea",market:"Local market",location:"Kolkata",seller_label:"Seller B",price:"",currency:"INR",quantity:"",unit:"kg",quote_date:""}]);
 const [error,setError]=useState(""); const [loading,setLoading]=useState(false);
 function val(n:number,k:string){return values[n]?.[k]??"";}
 function update(n:number,k:string,v:FieldValue){setValues(old=>({...old,[n]:{...(old[n]??{}),[k]:v}}));}
 async function submit(e:FormEvent,n:number){
  e.preventDefault();setLoading(true);setError("");
  try{
   let path:string,body:unknown;
   if(n===57){path="/api/v1/modules/mod_57/compare-quotes";body={quotes:quotes.map(q=>({...q,price:Number(q.price),quantity:Number(q.quantity)}))};}
   else{
    path=`/api/v1/modules/mod_${n}/prepare`;
    const fields:Record<string,unknown>={};
    for(const key of SPECS[n].fields.split(" ")){const v=val(n,key);if(v===""||v===false)continue;
      if(NUMERIC.has(key)) fields[key]=Number(v);
      else if(BOOLEAN.has(key)) fields[key]=v===true||v==="true";
      else if(ARRAY_FIELDS.has(key)) fields[key]=String(v).split(",").map(x=>x.trim()).filter(Boolean).map(x=>key==="reminder_offsets_days"?Number(x):x);
      else fields[key]=v;
    }
    body={fields};
   }
   const response=await fetch(apiBase+path,{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify(body)});
   const data=await response.json();
   if(!response.ok)throw new Error(typeof data.detail==="string"?data.detail:Array.isArray(data.detail)?data.detail.map((x:{msg?:string})=>x.msg??"Invalid input").join("; "):"Request failed");
   setResults(old=>({...old,[n]:data}));
  }catch(e){setError(e instanceof Error?e.message:"Network error. Check the API connection.");}
  finally{setLoading(false);}
 }
 function input(n:number,key:string){
  const choices=n===102&&key==="currency"?["INR"]:CHOICES[key];
  if(choices)return <label key={key}>{titleCase(key)}<select required={SPECS[n].required.split(" ").includes(key)} value={String(val(n,key))} onChange={e=>update(n,key,e.target.value)}><option value="">Select…</option>{choices.map(c=><option key={c} value={c}>{c.replaceAll("_"," ")}</option>)}</select></label>;
  if(BOOLEAN.has(key))return <label className="checkbox-label" key={key}><input type="checkbox" checked={Boolean(val(n,key))} onChange={e=>update(n,key,e.target.checked)}/>{titleCase(key)}</label>;
  const type=DATE.has(key)?"date":NUMERIC.has(key)?"number":"text";
  return <label key={key}>{titleCase(key)}{ARRAY_FIELDS.has(key)?<input type="text" placeholder="Comma-separated values" value={String(val(n,key))} onChange={e=>update(n,key,e.target.value)}/>:<input required={SPECS[n].required.split(" ").includes(key)} type={type} min={type==="number"?"0":undefined} step={type==="number"?"any":undefined} value={String(val(n,key))} onChange={e=>update(n,key,e.target.value)}/>}</label>;
 }
 function panel(n:number,title:string,fields:ReactNode){
  return <section className="panel" id={`mod-${n}-title`} aria-labelledby={`mod-${n}-heading`} key={n}>
   <div className="panel-heading"><div><p className="eyebrow">SERVICE MODULE · MOD_{n}</p><h2 id={`mod-${n}-heading`}>{title}</h2></div></div>
   <p className="leave-description">Enter only the requested planning or record metadata. This endpoint is a non-persistent preview and does not connect external providers.</p>
   <form className="leave-form" onSubmit={e=>submit(e,n)}>{fields}<button type="submit" disabled={loading}>Prepare preview</button></form><Preview value={results[n]??null}/>
  </section>;
 }
 return <div className="module-workflows">
  {panel(57,"Seed & Fertilizer Market Comparison",<>
   <p>Compare two or more user-entered quotes by price per unit. Seller identity and product quality are not verified.</p>
   {quotes.map((q,i)=><fieldset key={i}><legend>Quote {i+1}</legend>
    {(["product","market","location","seller_label","price","currency","quantity","unit","quote_date"] as const).map(k=><label key={k}>{titleCase(k)}<input required type={k==="quote_date"?"date":k==="price"||k==="quantity"?"number":"text"} min={k==="price"||k==="quantity"?"0.001":undefined} value={q[k]} onChange={e=>setQuotes(old=>old.map((x,j)=>j===i?{...x,[k]:e.target.value}:x))}/></label>)}
   </fieldset>)}
  </>)}
  {Object.entries(SPECS).map(([key,spec])=>{const n=Number(key);return panel(n,spec.title,spec.fields.split(" ").map(k=>input(n,k)));})}
  {error&&<p className="leave-error" role="alert">{error}</p>}
 </div>;
}
