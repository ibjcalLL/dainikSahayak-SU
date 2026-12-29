import { useState, type FormEvent } from "react";

type ApiResult = Record<string, unknown>;

function toZonedDateTime(value: string, zone: string): string {
  const match = /^(\\d{4})-(\\d{2})-(\\d{2})T(\\d{2}):(\\d{2})$/.exec(value);
  if (!match) throw new Error("Enter a valid local date and time.");
  const [, year, month, day, hour, minute] = match;
  const wall = Date.UTC(Number(year), Number(month) - 1, Number(day), Number(hour), Number(minute));
  const formatter = new Intl.DateTimeFormat("en-CA", {
    timeZone: zone, year: "numeric", month: "2-digit", day: "2-digit",
    hour: "2-digit", minute: "2-digit", second: "2-digit", hourCycle: "h23",
  });
  const parts = Object.fromEntries(formatter.formatToParts(new Date(wall)).map(part => [part.type, part.value]));
  const represented = Date.UTC(Number(parts.year), Number(parts.month) - 1, Number(parts.day), Number(parts.hour), Number(parts.minute), Number(parts.second));
  const offsetMinutes = Math.round((represented - wall) / 60000);
  const utc = new Date(wall - offsetMinutes * 60000);
  const check = Object.fromEntries(formatter.formatToParts(utc).map(part => [part.type, part.value]));
  if (check.year !== year || check.month !== month || check.day !== day || check.hour !== hour || check.minute !== minute) {
    throw new Error("This local time is ambiguous or does not exist in the selected timezone.");
  }
  const sign = offsetMinutes >= 0 ? "+" : "-";
  const absolute = Math.abs(offsetMinutes);
  const offset = `${sign}${String(Math.floor(absolute / 60)).padStart(2, "0")}:${String(absolute % 60).padStart(2, "0")}`;
  return `${year}-${month}-${day}T${hour}:${minute}:00${offset}`;
}

async function postPreview(path: string, body: unknown): Promise<ApiResult> {
  const baseUrl = (import.meta.env.VITE_API_BASE_URL ?? "").replace(/\/$/, "");
  const response = await fetch(`${baseUrl}${path}`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(body),
  });
  const payload = await response.json();
  if (!response.ok) {
    const detail = Array.isArray(payload.detail)
      ? payload.detail.map((item: { msg?: string }) => item.msg ?? "Invalid input").join("; ")
      : typeof payload.detail === "string" ? payload.detail : "Unable to prepare this preview.";
    throw new Error(detail);
  }
  return payload as ApiResult;
}

function Result({ value }: { value: ApiResult | null }) {
  if (!value) return null;
  return <section className="leave-result" aria-live="polite">
    <h3>Review preview</h3>
    <pre className="preview-output">{JSON.stringify(value, null, 2)}</pre>
    <p className="demo-note">Preview only. Nothing has been saved, shared, purchased, paid or scheduled.</p>
  </section>;
}

export default function Modules39To41() {
  const [item, setItem] = useState("Rice");
  const [quantity, setQuantity] = useState("1");
  const [unit, setUnit] = useState("kg");
  const [price, setPrice] = useState("");
  const [budget, setBudget] = useState("");
  const [shoppingResult, setShoppingResult] = useState<ApiResult | null>(null);
  const [title, setTitle] = useState("");
  const [startsAt, setStartsAt] = useState("");
  const [endsAt, setEndsAt] = useState("");
  const [timezone, setTimezone] = useState("Asia/Kolkata");
  const [recurrence, setRecurrence] = useState("once");
  const [calendarResult, setCalendarResult] = useState<ApiResult | null>(null);
  const [biller, setBiller] = useState("");
  const [category, setCategory] = useState("electricity");
  const [maskedReference, setMaskedReference] = useState("XXXX1234");
  const [dueDate, setDueDate] = useState("");
  const [amount, setAmount] = useState("");
  const [billRecurrence, setBillRecurrence] = useState("once");
  const [billResult, setBillResult] = useState<ApiResult | null>(null);
  const [error, setError] = useState("");
  const [loading, setLoading] = useState(false);

  async function submit(event: FormEvent, path: string, body: unknown, setResult: (value: ApiResult) => void) {
    event.preventDefault(); setLoading(true); setError("");
    try { setResult(await postPreview(path, body)); }
    catch (caught) { setError(caught instanceof Error ? caught.message : "Network error. Check the API connection."); }
    finally { setLoading(false); }
  }

  const shoppingItems = [{ item, quantity, unit, category: "other", ...(price ? { estimated_unit_price_inr: price } : {}) }];

  return <div className="module-workflows">
    <section id="mod-39-title" className="panel" aria-labelledby="mod-39-heading">
      <div className="panel-heading"><div><p className="eyebrow">SERVICE MODULE · MOD_39</p><h2 id="mod-39-heading">Grocery &amp; Household Shopping Manager</h2></div></div>
      <p className="leave-description">Prepare a household list and compare user-entered estimates. Prices and stock are not verified; no retailer order or payment is created.</p>
      <form className="leave-form" onSubmit={event => submit(event, "/api/v1/modules/mod_39/preview", { items: shoppingItems, ...(budget ? { budget_inr: budget } : {}) }, setShoppingResult)}>
        <label>Item<input required maxLength={100} value={item} onChange={e => setItem(e.target.value)} /></label>
        <label>Quantity<input required inputMode="decimal" value={quantity} onChange={e => setQuantity(e.target.value)} /></label>
        <label>Unit<input required maxLength={24} value={unit} onChange={e => setUnit(e.target.value)} /></label>
        <label>Estimated unit price (INR, optional)<input inputMode="decimal" value={price} onChange={e => setPrice(e.target.value)} /></label>
        <label>Budget (INR, optional)<input inputMode="decimal" value={budget} onChange={e => setBudget(e.target.value)} /></label>
        <button type="submit" disabled={loading}>{loading ? "Preparing…" : "Preview shopping estimate"}</button>
      </form>
      <Result value={shoppingResult} />
    </section>

    <section id="mod-40-title" className="panel" aria-labelledby="mod-40-heading">
      <div className="panel-heading"><div><p className="eyebrow">SERVICE MODULE · MOD_40</p><h2 id="mod-40-heading">Family Calendar &amp; Reminder Centre</h2></div></div>
      <p className="leave-description">Prepare a private event preview with an explicit timezone. This does not create a calendar entry or schedule/deliver a notification.</p>
      <form className="leave-form" onSubmit={event => submit(event, "/api/v1/modules/mod_40/event/preview", { title, starts_at: toZonedDateTime(startsAt, timezone), ends_at: toZonedDateTime(endsAt, timezone), timezone_name: timezone, recurrence, visibility: "private" }, setCalendarResult)}>
        <label>Event title<input required maxLength={160} value={title} onChange={e => setTitle(e.target.value)} /></label>
        <label>Starts at (local time)<input required type="datetime-local" value={startsAt} onChange={e => setStartsAt(e.target.value)} /></label>
        <label>Ends at (local time)<input required type="datetime-local" value={endsAt} onChange={e => setEndsAt(e.target.value)} /></label>
        <label>IANA timezone<input required maxLength={80} value={timezone} onChange={e => setTimezone(e.target.value)} /></label>
        <label>Recurrence<select value={recurrence} onChange={e => setRecurrence(e.target.value)}><option value="once">Once</option><option value="daily">Daily</option><option value="weekly">Weekly</option></select></label>
        <button type="submit" disabled={loading}>{loading ? "Preparing…" : "Preview private event"}</button>
      </form>
      <Result value={calendarResult} />
    </section>

    <section id="mod-41-title" className="panel" aria-labelledby="mod-41-heading">
      <div className="panel-heading"><div><p className="eyebrow">SERVICE MODULE · MOD_41</p><h2 id="mod-41-heading">All-in-One Bill Reminder</h2></div></div>
      <p className="leave-description">Prepare a bill reminder record using a masked reference only. No biller lookup, payment, settlement or notification delivery is performed.</p>
      <form className="leave-form" onSubmit={event => submit(event, "/api/v1/modules/mod_41/prepare", { biller_label: biller, bill_category: category, masked_reference: maskedReference, due_date: dueDate, ...(amount ? { amount_inr: amount } : {}), recurrence: billRecurrence }, setBillResult)}>
        <label>Biller label<input required maxLength={120} value={biller} onChange={e => setBiller(e.target.value)} /></label>
        <label>Bill category<select value={category} onChange={e => setCategory(e.target.value)}>{["electricity", "water", "gas", "telecom", "rent", "insurance", "other"].map(value => <option key={value} value={value}>{value}</option>)}</select></label>
        <label>Masked reference only<input required minLength={4} maxLength={32} value={maskedReference} onChange={e => setMaskedReference(e.target.value)} /><small>Do not enter a full consumer/account number.</small></label>
        <label>Due date<input required type="date" value={dueDate} onChange={e => setDueDate(e.target.value)} /></label>
        <label>Amount in INR (optional)<input inputMode="decimal" value={amount} onChange={e => setAmount(e.target.value)} /></label>
        <label>Recurrence<select value={billRecurrence} onChange={e => setBillRecurrence(e.target.value)}><option value="once">Once</option><option value="monthly">Monthly</option><option value="quarterly">Quarterly</option><option value="yearly">Yearly</option></select></label>
        <button type="submit" disabled={loading}>{loading ? "Preparing…" : "Prepare bill reminder"}</button>
      </form>
      <Result value={billResult} />
    </section>
    {error && <p className="leave-error" role="alert">{error}</p>}
  </div>;
}
