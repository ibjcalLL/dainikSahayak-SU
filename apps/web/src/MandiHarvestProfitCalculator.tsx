import { useState, type FormEvent } from "react";

type Estimate = {
  estimated_harvest_quantity_quintals: string;
  estimated_gross_revenue: string;
  estimated_cultivation_cost: string;
  estimated_harvesting_cost: string;
  estimated_transport_cost: string;
  market_fees_total: string;
  other_cost_total: string;
  estimated_total_cost: string;
  estimated_net_profit: string;
  estimated_profit_per_acre: string;
  notice: string;
};

const groupedDecimal = (value: string) => {
  const negative = value.startsWith("-");
  const unsigned = negative ? value.slice(1) : value;
  const [whole = "0", fraction] = unsigned.split(".");
  const grouped = new Intl.NumberFormat("en-IN", { maximumFractionDigits: 0 }).format(BigInt(whole || "0"));
  return (negative ? "-" : "") + grouped + (fraction === undefined ? "" : "." + fraction);
};
const money = (value: string) => "₹" + groupedDecimal(value);
const quantity = (value: string) => groupedDecimal(value);

export default function MandiHarvestProfitCalculator() {
  const [area, setArea] = useState("2");
  const [yieldRate, setYieldRate] = useState("10");
  const [price, setPrice] = useState("2500");
  const [cultivation, setCultivation] = useState("5000");
  const [harvesting, setHarvesting] = useState("100");
  const [transport, setTransport] = useState("50");
  const [fees, setFees] = useState("500");
  const [other, setOther] = useState("300");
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
      const response = await fetch(`${baseUrl}/api/v1/modules/mod_15/estimate`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          land_area_acres: Number(area),
          yield_quintals_per_acre: Number(yieldRate),
          sale_price_per_quintal: Number(price),
          cultivation_cost_per_acre: Number(cultivation),
          harvesting_cost_per_quintal: Number(harvesting),
          transport_cost_per_quintal: Number(transport),
          market_fees_total: Number(fees),
          other_cost_total: Number(other)
        })
      });
      const payload = await response.json();
      if (!response.ok) {
        const detail = Array.isArray(payload.detail)
          ? payload.detail.map((item: { msg?: string }) => item.msg ?? "Invalid input").join("; ")
          : typeof payload.detail === "string" ? payload.detail : "Unable to estimate mandi profit.";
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
    <section id="mandi-profit-calculator" className="panel loan-panel" aria-labelledby="mandi-profit-title">
      <div className="panel-heading"><div><p className="eyebrow">SERVICE MODULE · MOD_15</p><h2 id="mandi-profit-title">Mandi Harvest Profit &amp; Transport Calculator</h2></div></div>
      <p className="leave-description">Estimate harvest revenue after cultivation, harvesting, transport and market charges. Loss scenarios are supported.</p>
      <form className="leave-form" onSubmit={estimate}>
        <label>Land area (acres)<input required type="number" min="0.01" max="10000" step="0.01" value={area} onChange={e => setArea(e.target.value)} /></label>
        <label>Yield (quintals per acre)<input required type="number" min="0.01" max="100000" step="0.01" value={yieldRate} onChange={e => setYieldRate(e.target.value)} /></label>
        <label>Expected sale price (INR/quintal)<input required type="number" min="0.01" max="10000000" step="0.01" value={price} onChange={e => setPrice(e.target.value)} /></label>
        <label>Cultivation cost (INR/acre)<input required type="number" min="0" max="100000000" step="0.01" value={cultivation} onChange={e => setCultivation(e.target.value)} /></label>
        <label>Harvesting cost (INR/quintal)<input required type="number" min="0" max="1000000" step="0.01" value={harvesting} onChange={e => setHarvesting(e.target.value)} /></label>
        <label>Transport cost (INR/quintal)<input required type="number" min="0" max="1000000" step="0.01" value={transport} onChange={e => setTransport(e.target.value)} /></label>
        <label>Market fees total (INR)<input required type="number" min="0" max="100000000" step="0.01" value={fees} onChange={e => setFees(e.target.value)} /></label>
        <label>Other costs total (INR)<input required type="number" min="0" max="100000000" step="0.01" value={other} onChange={e => setOther(e.target.value)} /></label>
        <button type="submit" disabled={loading}>{loading ? "Estimating…" : "Estimate harvest profit"}</button>
      </form>
      {error && <p className="leave-error" role="alert">{error}</p>}
      {result && <section className="leave-result" aria-live="polite">
        <h3>Illustrative mandi estimate</h3>
        <dl className="loan-summary">
          <div><dt>Estimated harvest</dt><dd>{quantity(result.estimated_harvest_quantity_quintals)} quintals</dd></div>
          <div><dt>Gross revenue</dt><dd>{money(result.estimated_gross_revenue)}</dd></div>
          <div><dt>Cultivation cost</dt><dd>{money(result.estimated_cultivation_cost)}</dd></div>
          <div><dt>Harvesting cost</dt><dd>{money(result.estimated_harvesting_cost)}</dd></div>
          <div><dt>Transport cost</dt><dd>{money(result.estimated_transport_cost)}</dd></div>
          <div><dt>Market fees</dt><dd>{money(result.market_fees_total)}</dd></div>
          <div><dt>Other costs</dt><dd>{money(result.other_cost_total)}</dd></div>
          <div><dt>Total costs</dt><dd>{money(result.estimated_total_cost)}</dd></div>
          <div><dt>Estimated net profit / loss</dt><dd>{money(result.estimated_net_profit)}</dd></div>
          <div><dt>Profit / loss per acre</dt><dd>{money(result.estimated_profit_per_acre)}</dd></div>
        </dl>
        <p>{result.notice}</p>
      </section>}
    </section>
  );
}
