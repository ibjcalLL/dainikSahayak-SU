import { useState, type FormEvent } from "react";

type Draft = { editable_copy: string; notice: string; persistence: "not_saved" };

export default function ShopOfferBanner() {
  const [shop, setShop] = useState("");
  const [title, setTitle] = useState("");
  const [description, setDescription] = useState("");
  const [price, setPrice] = useState("");
  const [from, setFrom] = useState("");
  const [until, setUntil] = useState("");
  const [terms, setTerms] = useState("");
  const [draft, setDraft] = useState<Draft | null>(null);
  const [error, setError] = useState("");
  const [loading, setLoading] = useState(false);

  async function createDraft(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    setLoading(true); setError(""); setDraft(null);
    try {
      const baseUrl = (import.meta.env.VITE_API_BASE_URL ?? "").replace(/\/$/, "");
      const response = await fetch(`${baseUrl}/api/v1/modules/mod_34/draft`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          shop_name: shop, offer_title: title, offer_description: description,
          price_text: price, valid_from: from, valid_until: until, terms: terms || null
        })
      });
      const payload = await response.json();
      if (!response.ok) throw new Error(Array.isArray(payload.detail)
        ? payload.detail.map((item: { msg?: string }) => item.msg ?? "Invalid input").join("; ")
        : "Unable to prepare offer copy.");
      setDraft(payload as Draft);
    } catch (caught) {
      setError(caught instanceof Error ? caught.message : "Network error. Check the API connection.");
    } finally { setLoading(false); }
  }

  return (
    <section id="offer-banner" className="panel offer-panel" aria-labelledby="offer-title">
      <div className="panel-heading"><div><p className="eyebrow">SERVICE MODULE · MOD_34</p><h2 id="offer-title">Shop Offer &amp; Festival WhatsApp Banner</h2></div></div>
      <p className="leave-description">Prepare editable promotional copy. This first slice is English-only and does not create an image or send a message.</p>
      <form className="leave-form" onSubmit={createDraft}>
        <label>Shop name<input required maxLength={120} value={shop} onChange={e => setShop(e.target.value)} /></label>
        <label>Offer title<input required minLength={3} maxLength={120} value={title} onChange={e => setTitle(e.target.value)} /></label>
        <label>Offer description<textarea required minLength={3} maxLength={500} value={description} onChange={e => setDescription(e.target.value)} /></label>
        <label>Price / offer text<input required maxLength={80} value={price} onChange={e => setPrice(e.target.value)} placeholder="e.g. INR 499" /></label>
        <label>Valid from<input required type="date" value={from} onChange={e => setFrom(e.target.value)} /></label>
        <label>Valid until<input required type="date" min={from || undefined} value={until} onChange={e => setUntil(e.target.value)} /></label>
        <label>Terms (optional)<textarea maxLength={500} value={terms} onChange={e => setTerms(e.target.value)} /></label>
        <button type="submit" disabled={loading}>{loading ? "Preparing…" : "Prepare editable copy"}</button>
      </form>
      {error && <p className="leave-error" role="alert">{error}</p>}
      {draft && <section className="leave-result" aria-live="polite"><h3>Editable promotional copy</h3><textarea aria-label="Editable promotional copy" rows={8} value={draft.editable_copy} onChange={e => setDraft({ ...draft, editable_copy: e.target.value })} /><p className="demo-note">{draft.notice} Result is not saved.</p></section>}
    </section>
  );
}
