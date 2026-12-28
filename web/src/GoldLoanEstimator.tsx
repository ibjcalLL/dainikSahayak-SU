import { useState, type FormEvent } from "react";

type Estimate = {
  purity_adjusted_gold_value: number;
  estimated_loan_amount: number;
  estimated_simple_interest: number;
  estimated_total_repayment: number;
  tenure_months: number;
  notice: string;
  persistence: "not_saved";
};

const money = (value: number) => new Intl.NumberFormat("en-IN", {
  style: "currency", currency: "INR", maximumFractionDigits: 2
}).format(value);

export default function GoldLoanEstimator() {
  const [weight, setWeight] = useState("20");
  const [purity, setPurity] = useState("22");
  const [price, setPrice] = useState("6000");
  const [ltv, setLtv] = useState("75");
  const [rate, setRate] = useState("12");
  const [months, setMonths] = useState("12");
  const [result, setResult] = useState<Estimate | null>(null);
  const [error, setError] = useState("");
  const [loading, setLoading] = useState(false);

  async function estimate(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    setError("");
    setResult(null);
    setLoading(true);
    try {
      const baseUrl = (import.meta.env.VITE_API_BASE_URL ?? "").replace(/\/$/, "");
      const response = await fetch(`${baseUrl}/api/v1/modules/mod_13/estimate`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          gold_weight_grams: Number(weight),
          purity_karat: Number(purity),
          market_price_per_gram: Number(price),
          loan_to_value_percent: Number(ltv),
          annual_interest_rate_percent: Number(rate),
          tenure_months: Number(months)
        })
      });
      const payload = await response.json();
      if (!response.ok) {
        const detail = Array.isArray(payload.detail)
          ? payload.detail.map((item: { msg?: string }) => item.msg ?? "Invalid input").join("; ")
          : typeof payload.detail === "string" ? payload.detail : "Unable to estimate the gold loan.";
        throw new Error(detail);
      }
      setResult(payload as Estimate);
    } catch (caught) {
      setError(caught instanceof Error ? caught.message : "Network error. Check the API connection and try again.");
    } finally {
      setLoading(false);
    }
  }

  return (
    <section id="gold-loan-estimator" className="panel loan-panel" aria-labelledby="gold-loan-title">
      <div className="panel-heading">
        <div><p className="eyebrow">SERVICE MODULE · MOD_13</p><h2 id="gold-loan-title">Gold Loan Value &amp; Interest Estimator</h2></div>
      </div>
      <p className="leave-description">Estimate purity-adjusted gold value, an illustrative loan ceiling and simple interest.</p>
      <form className="leave-form" onSubmit={estimate}>
        <label>Gold weight (grams)<input required type="number" min="0.01" max="100000" step="0.01" value={weight} onChange={event => setWeight(event.target.value)} /></label>
        <label>Gold purity (karat)<input required type="number" min="14" max="24" step="0.1" value={purity} onChange={event => setPurity(event.target.value)} /></label>
        <label>Indicative market price per gram (INR)<input required type="number" min="0.01" max="1000000" step="0.01" value={price} onChange={event => setPrice(event.target.value)} /></label>
        <label>Illustrative loan-to-value (%)<input required type="number" min="0.01" max="100" step="0.01" value={ltv} onChange={event => setLtv(event.target.value)} /></label>
        <label>Annual simple interest rate (%)<input required type="number" min="0" max="100" step="0.01" value={rate} onChange={event => setRate(event.target.value)} /></label>
        <label>Tenure (months)<input required type="number" min="1" max="600" step="1" value={months} onChange={event => setMonths(event.target.value)} /></label>
        <button type="submit" disabled={loading}>{loading ? "Estimating…" : "Estimate gold loan"}</button>
      </form>
      {error && <p className="leave-error" role="alert">{error}</p>}
      {result && <section className="leave-result" aria-live="polite">
        <h3>Illustrative gold-loan summary</h3>
        <dl className="loan-summary">
          <div><dt>Purity-adjusted gold value</dt><dd>{money(result.purity_adjusted_gold_value)}</dd></div>
          <div><dt>Estimated loan amount</dt><dd>{money(result.estimated_loan_amount)}</dd></div>
          <div><dt>Estimated simple interest</dt><dd>{money(result.estimated_simple_interest)}</dd></div>
          <div><dt>Estimated total repayment</dt><dd>{money(result.estimated_total_repayment)}</dd></div>
        </dl>
        <p className="demo-note">{result.notice} Calculation is not saved and is not a lender offer.</p>
      </section>}
    </section>
  );
}
