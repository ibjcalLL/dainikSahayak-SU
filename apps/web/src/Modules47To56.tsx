import { type FormEvent, useState } from "react";

type Result = Record<string, unknown>;
type Values = Record<string, string | boolean>;
const apiBase = (import.meta.env.VITE_API_BASE_URL ?? "").replace(/\/$/, "");
const defaults: Record<string, Values> = {
  mod47: { exam_name: "Board examination", board_or_institution: "State Board", application_deadline: "", admit_card_expected: "", exam_date: "", source_url: "", candidate_reference_masked: "XXXX1234" },
  mod48: { grade_level: "Class 10", syllabus_source: "", daily_available_minutes: "90", subject: "Mathematics", topic: "Algebra", minutes: "45", due_date: "" },
  mod49: { application_name: "Scholarship application", issuing_authority: "Education Department", jurisdiction: "West Bengal", requirements: "Identity proof\nIncome certificate", source_url: "" },
  mod50: { letter_type: "Request letter", recipient: "The Head Teacher", language: "en", user_facts: "I need assistance with the following matter.", requested_action: "Please review my request." },
  mod51: { extracted_text: "", source_label: "User-provided text", language_hint: "" },
  mod52: { transcript: "", language: "en", source: "user_typed" },
  mod53: { topic: "phishing", description: "", clicked_link_or_shared_otp: false, financial_loss_reported: false },
  mod54: { category: "wifi", symptom: "", steps_already_tried: "" },
  mod55: { crop: "Rice", growth_stage: "Tillering", coarse_location: "West Bengal", observed_date: new Date().toISOString().slice(0,10), symptoms: "", image_consent: false },
  mod56: { location_label: "West Bengal", forecast_horizon_days: "3", rainfall_threshold_mm: "25", severe_alerts_enabled: true, approximate_location_only: true },
};
const endpoints: Record<string,string> = {
  mod47: "/api/v1/modules/mod_47/prepare", mod48: "/api/v1/modules/mod_48/plan",
  mod49: "/api/v1/modules/mod_49/checklist", mod50: "/api/v1/modules/mod_50/draft",
  mod51: "/api/v1/modules/mod_51/review-extraction", mod52: "/api/v1/modules/mod_52/review-transcript",
  mod53: "/api/v1/modules/mod_53/assess", mod54: "/api/v1/modules/mod_54/guide",
  mod55: "/api/v1/modules/mod_55/observe", mod56: "/api/v1/modules/mod_56/prepare-alert",
};
const titles: Record<string,string> = {
  mod47:"Exam & Admit Card Reminder",mod48:"Student Study Assistant",mod49:"Online Application Assistant",
  mod50:"Translation & Letter Assistant",mod51:"OCR Document Reader",mod52:"Voice Typing & Dictation",
  mod53:"Digital Safety Assistant",mod54:"Device Troubleshooting",mod55:"Crop Observation",mod56:"Weather & Rainfall Alert",
};
function Preview({value}:{value:Result|null}) {
  return value ? <section className="leave-result" aria-live="polite"><h3>Review preview</h3><pre className="preview-output">{JSON.stringify(value,null,2)}</pre><p className="demo-note">Preview only. No provider operation, durable save, external submission or notification is claimed.</p></section> : null;
}
export default function Modules47To56() {
  const [values,setValues]=useState<Record<string,Values>>(defaults);
  const [results,setResults]=useState<Record<string,Result|null>>({});
  const [error,setError]=useState("");
  const [loading,setLoading]=useState(false);
  function update(module:string,key:string,value:string|boolean) {
    setValues(current=>({...current,[module]:{...current[module],[key]:value}}));
  }
  async function submit(event:FormEvent,module:string,payload:Record<string,unknown>) {
    event.preventDefault();setLoading(true);setError("");
    try {
      const response=await fetch(apiBase+endpoints[module],{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify(payload)});
      const data=await response.json();
      if(!response.ok) throw new Error(Array.isArray(data.detail)?data.detail.map((x:{msg?:string})=>x.msg??"Invalid input").join("; "):typeof data.detail==="string"?data.detail:"Request failed");
      setResults(current=>({...current,[module]:data}));
    } catch(e) {setError(e instanceof Error?e.message:"Network error. Check the API connection.");}
    finally {setLoading(false);}
  }
  function field(module:string,key:string,label:string,opts:{type?:string;required?:boolean;multiline?:boolean;placeholder?:string}={}) {
    const value=String(values[module][key]??"");
    return <label key={key}>{label}{opts.multiline?<textarea required={opts.required} value={value} placeholder={opts.placeholder} onChange={e=>update(module,key,e.target.value)}/>:<input required={opts.required} type={opts.type??"text"} value={value} placeholder={opts.placeholder} onChange={e=>update(module,key,e.target.value)}/>}</label>;
  }
  function check(module:string,key:string,label:string) {
    return <label className="checkbox-label" key={key}><input type="checkbox" checked={Boolean(values[module][key])} onChange={e=>update(module,key,e.target.checked)}/>{label}</label>;
  }
  function panel(module:string,content:React.ReactNode,payload:(v:Values)=>Record<string,unknown>) {
    const id=module.replace("_","-");
    return <section className="panel" id={id+"-title"} aria-labelledby={id+"-heading"} key={module}>
      <div className="panel-heading"><div><p className="eyebrow">SERVICE MODULE · {module.toUpperCase()}</p><h2 id={id+"-heading"}>{titles[module]}</h2></div></div>
      <form className="leave-form" onSubmit={e=>submit(e,module,payload(values[module]))}>{content}<button type="submit" disabled={loading}>Prepare preview</button></form>
      <Preview value={results[module]??null}/>
    </section>;
  }
  return <div className="module-workflows">
    {panel("mod_47",<>{field("mod47","exam_name","Exam name",{required:true})}{field("mod47","board_or_institution","Board / institution",{required:true})}{field("mod47","application_deadline","Application deadline",{type:"date"})}{field("mod47","admit_card_expected","Admit card expected",{type:"date"})}{field("mod47","exam_date","Exam date",{type:"date"})}{field("mod47","source_url","Official source URL (HTTPS)")}{field("mod47","candidate_reference_masked","Masked candidate reference")}</>,v=>({exam_name:v.exam_name,board_or_institution:v.board_or_institution,application_deadline:v.application_deadline||null,admit_card_expected:v.admit_card_expected||null,exam_date:v.exam_date||null,source_url:v.source_url||null,candidate_reference_masked:v.candidate_reference_masked||null}))}
    {panel("mod_48",<>{field("mod48","grade_level","Grade / level",{required:true})}{field("mod48","syllabus_source","Syllabus source URL (HTTPS)")}{field("mod48","daily_available_minutes","Daily available minutes",{type:"number",required:true})}{field("mod48","subject","Subject",{required:true})}{field("mod48","topic","Topic",{required:true})}{field("mod48","minutes","Planned minutes",{type:"number",required:true})}{field("mod48","due_date","Due date",{type:"date"})}</>,v=>({grade_level:v.grade_level,syllabus_source:v.syllabus_source||null,daily_available_minutes:Number(v.daily_available_minutes),tasks:[{subject:v.subject,topic:v.topic,minutes:Number(v.minutes),due_date:v.due_date||null}]}))}
    {panel("mod_49",<>{field("mod49","application_name","Application name",{required:true})}{field("mod49","issuing_authority","Issuing authority",{required:true})}{field("mod49","jurisdiction","Jurisdiction",{required:true})}{field("mod49","requirements","Requirements (one per line)",{multiline:true,required:true})}{field("mod49","source_url","Source URL (HTTPS)")}</>,v=>({application_name:v.application_name,issuing_authority:v.issuing_authority,jurisdiction:v.jurisdiction,requirements:String(v.requirements).split("\n").map(x=>x.trim()).filter(Boolean),source_url:v.source_url||null}))}
    {panel("mod_50",<>{field("mod50","letter_type","Letter type",{required:true})}{field("mod50","recipient","Recipient",{required:true})}<label>Language<select value={String(values.mod50.language)} onChange={e=>update("mod50","language",e.target.value)}><option value="bn">বাংলা</option><option value="hi">हिन्दी</option><option value="en">English</option></select></label>{field("mod50","user_facts","Your facts",{multiline:true,required:true})}{field("mod50","requested_action","Requested action",{multiline:true,required:true})}</>,v=>({letter_type:v.letter_type,recipient:v.recipient,language:v.language,user_facts:v.user_facts,requested_action:v.requested_action}))}
    {panel("mod_51",<>{field("mod51","source_label","Source label",{required:true})}{field("mod51","language_hint","Language hint")}{field("mod51","extracted_text","Text to review (paste OCR output)",{multiline:true,required:true})}</>,v=>({source_label:v.source_label,language_hint:v.language_hint||null,extracted_text:v.extracted_text}))}
    {panel("mod_52",<>{field("mod52","transcript","Transcript",{multiline:true,required:true})}<label>Language<select value={String(values.mod52.language)} onChange={e=>update("mod52","language",e.target.value)}>{["bn","hi","en","other"].map(x=><option key={x} value={x}>{x}</option>)}</select></label><label>Transcript source<select value={String(values.mod52.source)} onChange={e=>update("mod52","source",e.target.value)}><option value="user_typed">Typed</option><option value="device_speech_recognition">Device speech recognition</option></select></label></>,v=>({transcript:v.transcript,language:v.language,source:v.source}))}
    {panel("mod_53",<><label>Safety topic<select value={String(values.mod53.topic)} onChange={e=>update("mod53","topic",e.target.value)}>{["phishing","account_takeover","payment_scam","malware","harassment","privacy","other"].map(x=><option key={x} value={x}>{x.replaceAll("_"," ")}</option>)}</select></label>{field("mod53","description","Describe what happened",{multiline:true,required:true})}{check("mod53","clicked_link_or_shared_otp","I clicked a link or shared an OTP")}{check("mod53","financial_loss_reported","I reported financial loss")}</>,v=>({topic:v.topic,description:v.description,clicked_link_or_shared_otp:v.clicked_link_or_shared_otp,financial_loss_reported:v.financial_loss_reported}))}
    {panel("mod_54",<><label>Device issue<select value={String(values.mod54.category)} onChange={e=>update("mod54","category",e.target.value)}>{["wifi","mobile_data","calls","battery","storage","app","other"].map(x=><option key={x} value={x}>{x.replaceAll("_"," ")}</option>)}</select></label>{field("mod54","symptom","Describe the symptom",{multiline:true,required:true})}{field("mod54","steps_already_tried","Steps already tried (one per line)",{multiline:true})}</>,v=>({category:v.category,symptom:v.symptom,steps_already_tried:String(v.steps_already_tried).split("\n").map(x=>x.trim()).filter(Boolean)}))}
    {panel("mod_55",<>{field("mod55","crop","Crop",{required:true})}{field("mod55","growth_stage","Growth stage",{required:true})}{field("mod55","coarse_location","Coarse location only",{required:true})}{field("mod55","observed_date","Observation date",{type:"date",required:true})}{field("mod55","symptoms","Observed symptoms",{multiline:true,required:true})}{check("mod55","image_consent","I consent to image upload (no image upload is provided in this preview)")}</>,v=>({crop:v.crop,growth_stage:v.growth_stage,coarse_location:v.coarse_location,observed_date:v.observed_date,symptoms:v.symptoms,image_consent:v.image_consent}))}
    {panel("mod_56",<>{field("mod56","location_label","Approximate location label",{required:true})}{field("mod56","forecast_horizon_days","Forecast horizon (days)",{type:"number",required:true})}{field("mod56","rainfall_threshold_mm","Rainfall threshold (mm)",{type:"number",required:true})}{check("mod56","severe_alerts_enabled","Severe alerts preference")}{check("mod56","approximate_location_only","Use approximate location only")}</>,v=>({location_label:v.location_label,forecast_horizon_days:Number(v.forecast_horizon_days),rainfall_threshold_mm:Number(v.rainfall_threshold_mm),severe_alerts_enabled:v.severe_alerts_enabled,approximate_location_only:v.approximate_location_only}))}
    {error&&<p className="leave-error" role="alert">{error}</p>}
  </div>;
}
