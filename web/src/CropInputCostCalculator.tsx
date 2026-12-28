import { useState, type FormEvent } from "react";

type Estimate = {
  estimated_seed_quantity_kg: number;
  estimated_fertilizer_quantity_kg: number;
  estimated_seed_cost: number;
  estimated_fertilizer_cost: number;
  other_cost: number;
  estimated_total_input_cost: number;
  estimated_cost_per_acre: number;
  notice: string;
};

const money = (value: number) => new Intl.NumberFormat("en-IN", {
  style: "currency", currency: "INR", maximumFractionDigits: 2
}).format(value);

export default function CropInputCostCalculator() {
  const [area, setArea] = useState("2");
  const [seedRate, setSeedRate] = useState("8");
  const [seedPrice, setSeedPrice] = useState("120");
  const [fertilizerRate, setFertilizerRate] = useState("50");
  const [fertilizerPrice, setFertilizerPrice] = useState("30");
  const [otherCost, setOtherCost] = useState("500");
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
      const response = await fetch(`${baseUrl}/api/v1/modules/mod_14/estimate`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          land_area_acres: Number(area),
          seed_rate_kg_per_acre: Number(seedRate),
          seed_price_per_kg: Number(seedPrice),
          fertilizer_rate_kg_per_acre: Number(fertilizerRate),
          fertilizer_price_per_kg: Number(fertilizerPrice),
          other_cost_per_acre: Number(otherCost)
        })
      });
      const payload = await response.json();
      if (!response.ok) {
        const detail = Array.isArray(payload.detail)
          ? payload.detail.map((item: { msg?: string }) => item.msg ?? "Invalid input").join("; ")
          : typeof payload.detail === "string" ? payload.detail : "Unable to estimate crop input costs.";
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
    <section id="crop-input-cost-calculator" className="panel loan-panel" aria-labelledby="crop-input-title">
      <div className="panel-heading">
        <div><p className="eyebrow">SERVICE MODULE · MOD_14</p><h2 id="crop-input-title">Crop Fertilizer &amp; Seed Cost Calculator</h2></div>
      </div>
      <p className="leave-description">Estimate seed and fertilizer quantities and an indicative input budget for your land area.</p>
      <form className="leave-form" onSubmit={estimate}>
        <label>Land area (acres)<input required type="number" min="0.01" max="10000" step="0.01" value={area} onChange={event => setArea(event.target.value)} /></label>
        <label>Seed rate (kg per acre)<input required type="number" min="0.01" max="10000" step="0.01" value={seedRate} onChange={event => setSeedRate(event.target.value)} /></label>
        <label>Seed price (INR per kg)<input required type="number" min="0.01" max="1000000" step="0.01" value={seedPrice} onChange={event => setSeedPrice(event.target.value)} /></label>
        <label>Fertilizer rate (kg per acre)<input required type="number" min="0" max="100000" step="0.01" value={fertilizerRate} onChange={event => setFertilizerRate(event.target.value)} /></label>
        <label>Fertilizer price (INR per kg)<input required type="number" min="0" max="1000000" step="0.01" value={fertilizerPrice} onChange={event => setFertilizerPrice(event.target.value)} /></label>
        <label>Other input cost (INR per acre)<input required type="number" min="0" max="10000000" step="0.01" value={otherCost} onChange={event => setOtherCost(event.target.value)} /></label>
        <button type="submit" disabled={loading}>{loading ? "Estimating…" : "Estimate crop input budget"}</button>
      </form>
      {error && <p className="leave-error" role="alert">{error}</p>}
      {result && <section className="leave-result" aria-live="polite">
        <h3>Illustrative crop input budget</h3>
        <dl className="loan-summary">
          <div><dt>Seed quantity</dt><dd>{result.estimated_seed_quantity_kg.toLocaleString("en-IN")} kg</dd></div>
          <div><dt>Fertilizer quantity</dt><dd>{result.estimated_fertilizer_quantity_kg.toLocaleString("en-IN")} kg</dd></div>
          <div><dt>Seed cost</dt><dd>{money(result.estimated_seed_cost)}</dd></div>
          <div><dt>Fertilizer cost</dt><dd>{money(result.estimated_fertilizer_cost)}</dd></div>
          <div><dt>Other costs</dt><dd>{money(result.other_cost)}</dd></div>
          <div><dt>Total estimated input cost</dt><dd>{money(result.estimated_total_input_cost)}</dd></div>
          <div><dt>Estimated cost per acre</dt><dd>{money(result.estimated_cost_per_acre)}</dd></div>
        </dl>
        <p className="demo-note">{result.notice} This estimate is not saved.</p>
      </section>}
    </section>
  );
}
