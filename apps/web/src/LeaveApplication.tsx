import { useState, type FormEvent } from "react";
import { buildLeaveDraftExport } from "./leaveDraftExport.ts";
import { buildLeaveDraftFilename } from "./leaveDraftFilename.ts";
import { readLeaveDraftImport } from "./leaveDraftImport.ts";
import { buildLeaveDraftPrintDocument } from "./leaveDraftPrint.ts";
import { countLeaveDraftCodePoints, isLeaveDraftWithinLimit, LEAVE_DRAFT_MAX_CODE_POINTS } from "./leaveDraftLength.ts";
import { parseLeaveDraftResponse, type LeaveDraftResponse } from "./leaveDraftResponse.ts";
import { reviewLeaveDraftDates, type LeaveDateSnapshot } from "./leaveDraftDateReview.ts";
import {
  createLeaveDraftHistory,
  redoLeaveDraftHistory,
  undoLeaveDraftHistory,
  updateLeaveDraftHistory
} from "./leaveDraftHistory.ts";

type DraftLanguage = "en" | "bn" | "bn-Latn" | "hi" | "hi-Latn";

const languageCodes: Record<string, DraftLanguage> = {
  English: "en",
  "বাংলা": "bn",
  Banglish: "bn-Latn",
  "हिन्दी": "hi",
  Hinglish: "hi-Latn"
};

export default function LeaveApplication({ language }: { language: string }) {
  const [context, setContext] = useState<"school" | "office">("school");
  const [reasonCategory, setReasonCategory] = useState<"personal" | "family" | "health" | "academic" | "other">("personal");
  const [applicantName, setApplicantName] = useState("");
  const [recipientName, setRecipientName] = useState("");
  const [institutionName, setInstitutionName] = useState("");
  const [reason, setReason] = useState("");
  const [startDate, setStartDate] = useState("");
  const [endDate, setEndDate] = useState("");
  const [additionalDetails, setAdditionalDetails] = useState("");
  const [result, setResult] = useState<LeaveDraftResponse | null>(null);
  const [generatedDateSnapshot, setGeneratedDateSnapshot] = useState<LeaveDateSnapshot | null>(null);
  const [draftHistory, setDraftHistory] = useState(() => createLeaveDraftHistory(""));
  const [error, setError] = useState("");
  const [loading, setLoading] = useState(false);
  const editableDraft = draftHistory.present;

  async function createDraft(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    setError("");
    setLoading(true);
    const requestedDates = { startDate, endDate };
    try {
      const baseUrl = (import.meta.env.VITE_API_BASE_URL ?? "").replace(/\/$/, "");
      const response = await fetch(`${baseUrl}/api/v1/modules/mod_01/draft`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          applicant_name: applicantName,
          context,
          reason_category: reasonCategory,
          recipient_name: recipientName,
          institution_name: institutionName,
          reason,
          start_date: startDate,
          end_date: endDate,
          draft_language: languageCodes[language] ?? "en",
          additional_details: additionalDetails || null
        })
      });
      const payload = await response.json();
      if (!response.ok) {
        const detail = Array.isArray(payload.detail)
          ? payload.detail.map((item: { msg?: string }) => item.msg ?? "Invalid input").join("; ")
          : typeof payload.detail === "string" ? payload.detail : "Unable to create the draft.";
        throw new Error(detail);
      }
      const draftResponse = parseLeaveDraftResponse(payload);
      setResult(draftResponse);
      setGeneratedDateSnapshot(requestedDates);
      setDraftHistory(createLeaveDraftHistory(draftResponse.draft));
    } catch (caught) {
      setError(caught instanceof Error ? caught.message : "Network error. Check the API connection and try again.");
    } finally {
      setLoading(false);
    }
  }

  return (
    <section id="leave-application" className="panel leave-panel" aria-labelledby="leave-title">
      <div className="panel-heading">
        <div><p className="eyebrow">SERVICE MODULE · MOD_01</p><h2 id="leave-title">Leave Application (School / Office)</h2></div>
      </div>
      <p className="leave-description">Create an editable leave-letter draft in your selected dashboard language. The draft is not saved or submitted.</p>
      <form className="leave-form" onSubmit={createDraft}>
        <label>Application type<select value={context} onChange={(event) => setContext(event.target.value as "school" | "office")}><option value="school">School</option><option value="office">Office</option></select></label>
        <label>Applicant name<input required maxLength={120} value={applicantName} onChange={(event) => setApplicantName(event.target.value)} /></label>
        <label>Recipient name<input required maxLength={120} value={recipientName} onChange={(event) => setRecipientName(event.target.value)} /></label>
        <label>School / office name<input required maxLength={180} value={institutionName} onChange={(event) => setInstitutionName(event.target.value)} /></label>
        <label>Reason category<select required value={reasonCategory} onChange={(event) => setReasonCategory(event.target.value as typeof reasonCategory)}><option value="personal">Personal</option><option value="family">Family</option><option value="health">Health-related</option><option value="academic">Academic</option><option value="other">Other</option></select></label>
        <label>Optional explanation (avoid unnecessary medical details)<textarea maxLength={1000} rows={3} value={reason} onChange={(event) => setReason(event.target.value)} /></label>
        <div className="leave-date-grid">
          <label>Start date<input required type="date" value={startDate} onChange={(event) => setStartDate(event.target.value)} /></label>
          <label>End date<input required type="date" min={startDate || undefined} value={endDate} onChange={(event) => setEndDate(event.target.value)} /></label>
        </div>
        <label>Additional details (optional)<textarea maxLength={1000} rows={2} value={additionalDetails} onChange={(event) => setAdditionalDetails(event.target.value)} /></label>
        <button type="submit" disabled={loading}>{loading ? "Creating draft…" : "Generate leave application"}</button>
      </form>
      {error && <p className="leave-error" role="alert">{error}</p>}
      {result && <section className="leave-result" aria-live="polite">
        <div className="panel-heading"><h3>Editable draft</h3><div className="leave-draft-actions"><button type="button" className="copy-draft" disabled={draftHistory.past.length === 0} onClick={() => setDraftHistory((current) => undoLeaveDraftHistory(current))}>Undo edit</button><button type="button" className="copy-draft" disabled={draftHistory.future.length === 0} onClick={() => setDraftHistory((current) => redoLeaveDraftHistory(current))}>Redo edit</button><button type="button" className="copy-draft" onClick={() => {
          void navigator.clipboard?.writeText(editableDraft).catch(() => {
            setError("Clipboard access is unavailable. Select and copy the draft text manually.");
          });
        }}>Copy draft</button><button type="button" className="copy-draft" onClick={() => {
          try {
            const url = URL.createObjectURL(buildLeaveDraftExport(editableDraft));
            const anchor = document.createElement("a");
            anchor.href = url;
            anchor.download = buildLeaveDraftFilename(institutionName);
            anchor.hidden = true;
            document.body.appendChild(anchor);
            anchor.click();
            anchor.remove();
            window.setTimeout(() => URL.revokeObjectURL(url), 0);
          } catch (caught) {
            setError(caught instanceof Error ? caught.message : "Unable to export this draft.");
          }
        }}>Export .txt</button><button type="button" className="copy-draft" onClick={() => { try { const url = URL.createObjectURL(buildLeaveDraftPrintDocument(editableDraft, result.draft_language)); const anchor = document.createElement("a"); anchor.href = url; anchor.download = buildLeaveDraftFilename(institutionName).replace(/\.txt$/, ".html"); anchor.hidden = true; document.body.appendChild(anchor); anchor.click(); anchor.remove(); window.setTimeout(() => URL.revokeObjectURL(url), 0); } catch (caught) { setError(caught instanceof Error ? caught.message : "Unable to create a printable export."); } }}>Export printable .html</button><button type="button" className="copy-draft" onClick={() => { try { const url = URL.createObjectURL(buildLeaveDraftPrintDocument(editableDraft, result.draft_language)); const anchor = document.createElement("a"); anchor.href = url; anchor.target = "_blank"; anchor.rel = "noopener noreferrer"; anchor.hidden = true; document.body.appendChild(anchor); anchor.click(); anchor.remove(); window.setTimeout(() => URL.revokeObjectURL(url), 60000); } catch (caught) { setError(caught instanceof Error ? caught.message : "Unable to open the print view."); } }}>Open print view / Save as PDF</button></div></div>
        <label htmlFor="leave-draft-import">Import a previously exported .txt draft<input id="leave-draft-import" type="file" accept=".txt,text/plain" onChange={async (event) => { const file = event.currentTarget.files?.[0]; event.currentTarget.value = ""; if (!file) return; try { const imported = await readLeaveDraftImport(file); setDraftHistory(createLeaveDraftHistory(imported)); setError(""); } catch (caught) { setError(caught instanceof Error ? caught.message : "Unable to import this draft."); } }} /></label>
        <label htmlFor="leave-draft-editor">Review and edit your draft</label>
        <textarea
          id="leave-draft-editor"
          aria-label="Editable leave application draft"
          rows={14}
          value={editableDraft}
          onChange={(event) => { if (!isLeaveDraftWithinLimit(event.target.value)) { setError(`Draft limit is ${LEAVE_DRAFT_MAX_CODE_POINTS.toLocaleString()} characters.`); return; } setError(""); setDraftHistory((current) => updateLeaveDraftHistory(current, event.target.value)); }}
        />
        <p id="leave-draft-character-count" aria-live="polite">{countLeaveDraftCodePoints(editableDraft).toLocaleString()} / {LEAVE_DRAFT_MAX_CODE_POINTS.toLocaleString()} characters</p>
        <p className="demo-note">{result.inclusive_days} day(s), counted inclusively. {result.notice} This draft has not been saved or sent.</p>
        {generatedDateSnapshot && (() => { const review = reviewLeaveDraftDates(generatedDateSnapshot, { startDate, endDate }, result.inclusive_days); return review === "unchanged" ? null : <p className="leave-error" role="status">{review === "changed" ? "The form dates have changed since this draft was generated. Regenerate the draft and review it before use." : review === "mismatch" ? "The generated draft day count does not match the dates used to create it. Regenerate and review before use." : "The generated date snapshot is invalid. Regenerate and review before use."}</p>; })()}
      </section>}
    </section>
  );
}
