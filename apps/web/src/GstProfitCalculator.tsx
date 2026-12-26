import { useState, type FormEvent } from "react";

type Result = {
  illustrative_gst_amount: number;
  customer_total_including_gst: number;
  total_cost: number;
  profit_before_tax_adjustments: number;
  sales_margin_percent: number;
  cost_markup_percent: number;
  notice: string;
};

const money = (value: number) => new Intl.NumberFormat("en-IN", {
  style: "currency", currency: "INR", maximumFractionDigits: 2
}).format(value);

export default function GstProfitCalculator() {
  const [purchase, setPurchase] = useState("600");
  const [sale, setSale] = useState("1000");
  const [expenses, setExpenses] = useState("100");
  const [rate, setRate] = useState("18");
  const [result, setResult] = useState<Result | null>(null);
  const [error, setError] = useState("");
  const [loading, setLoading] = useState(false);

  async function calculate(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    setError("");
    setResult(null);
    setLoading(true);
    try {
      const baseUrl = (import.meta.env.VITE_API_BASE_URL ?? "").replace(/\/$/, "");
      const response = await fetch(`${baseUrl}/api/v1/modules/mod_12/calculate`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          purchase_cost: Number(purchase),
          selling_price_before_tax: Number(sale),
          additional_expenses: Number(expenses),
          gst_rate_percent: Number(rate)
        })
      });
      const payload = await response.json();
      if (!response.ok) {
        const detail = Array.isArray(payload.detail)
          ? payload.detail.map((item: { msg?: string }) => item.msg ?? "Invalid input").join("; ")
          : typeof payload.detail === "string" ? payload.detail : "Unable to calculate this shop scenario.";
        throw new Error(detail);
      }
      setResult(payload as Result);
    } catch (caught) {
      setError(caught instanceof Error ? caught.message : "Network error. Check the API connection and try again.");
    } finally {
      setLoading(false);
    }
  }

  return (
    <section id="gst-profit-calculator" className="panel loan-panel" aria-labelledby="gst-profit-title">
      <div className="panel-heading">
        <div><p className="eyebrow">SERVICE MODULE · MOD_12</p><h2 id="gst-profit-title">GST Tax &amp; Shop Profit Margin Calculator</h2></div>
      </div>
      <p className="leave-description">Estimate GST on a taxable selling price and compare it with purchase cost and additional shop expenses.</p>
      <form className="leave-form" onSubmit={calculate}>
        <label>Purchase cost (INR)<input required type="number" min="0.01" max="1000000000" step="0.01" value={purchase} onChange={event => setPurchase(event.target.value)} /></label>
        <label>Selling price before GST (INR)<input required type="number" min="0.01" max="1000000000" step="0.01" value={sale} onChange={event => setSale(event.target.value)} /></label>
        <label>Additional expenses (INR)<input required type="number" min="0" max="1000000000" step="0.01" value={expenses} onChange={event => setExpenses(event.target.value)} /></label>
        <label>Assumed GST rate (%)<input required type="number" min="0" max="100" step="0.01" value={rate} onChange={event => setRate(event.target.value)} /></label>
        <button type="submit" disabled={loading}>{loading ? "Calculating…" : "Calculate GST and shop margin"}</button>
      </form>
      {error && <p className="leave-error" role="alert">{error}</p>}
      {result && <section className="leave-result" aria-live="polite">
        <h3>Illustrative shop calculation</h3>
        <dl className="loan-summary">
          <div><dt>GST amount (separate)</dt><dd>{money(result.illustrative_gst_amount)}</dd></div>
          <div><dt>Customer total including GST</dt><dd>{money(result.customer_total_including_gst)}</dd></div>
          <div><dt>Total shop cost</dt><dd>{money(result.total_cost)}</dd></div>
          <div><dt>Profit before tax adjustments</dt><dd>{money(result.profit_before_tax_adjustments)}</dd></div>
          <div><dt>Sales margin</dt><dd>{result.sales_margin_percent.toFixed(2)}%</dd></div>
          <div><dt>Cost markup</dt><dd>{result.cost_markup_percent.toFixed(2)}%</dd></div>
        </dl>
        <p className="demo-note">Result is not saved. GST is not counted as shop profit.</p>
        <p className="demo-note">{result.notice}</p>
      </section>}
    </section>
  );
}
