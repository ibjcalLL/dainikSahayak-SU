import { useState, type FormEvent } from "react";

type Scenario = {
  total_contributions: number;
  illustrative_scenarios: { assumed_return: number; zero_return: number };
  illustrative_gain_or_loss: number;
  notice: string;
  calculation: string;
};

const money = (value: number) => new Intl.NumberFormat("en-IN", {
  style: "currency", currency: "INR", maximumFractionDigits: 2
}).format(value);

export default function SavingsEstimator() {
  const [monthly, setMonthly] = useState("1000");
  const [rate, setRate] = useState("12");
  const [months, setMonths] = useState("60");
  const [scenario, setScenario] = useState<Scenario | null>(null);
  const [error, setError] = useState("");
  const [loading, setLoading] = useState(false);

  async function calculate(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    setError("");
    setScenario(null);
    setLoading(true);
    try {
      const baseUrl = (import.meta.env.VITE_API_BASE_URL ?? "").replace(/\/$/, "");
      const response = await fetch(`${baseUrl}/api/v1/modules/mod_11/sip-scenario`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          monthly_contribution: Number(monthly),
          annual_assumed_return_percent: Number(rate),
          tenure_months: Number(months)
        })
      });
      const payload = await response.json();
      if (!response.ok) {
        const detail = Array.isArray(payload.detail)
          ? payload.detail.map((item: { msg?: string }) => item.msg ?? "Invalid input").join("; ")
          : typeof payload.detail === "string" ? payload.detail : "Unable to calculate this scenario.";
        throw new Error(detail);
      }
      setScenario(payload as Scenario);
    } catch (caught) {
      setError(caught instanceof Error ? caught.message : "Network error. Check the API connection and try again.");
    } finally {
      setLoading(false);
    }
  }

  return (
    <section id="savings-estimator" className="panel loan-panel" aria-labelledby="savings-title">
      <div className="panel-heading">
        <div><p className="eyebrow">SERVICE MODULE · MOD_11</p><h2 id="savings-title">Post Office RD / SIP Savings Estimator</h2></div>
      </div>
      <p className="leave-description">Explore a hypothetical monthly-investment scenario using your own return assumption. Compare it with a zero-return contribution baseline.</p>
      <form className="leave-form" onSubmit={calculate}>
        <label>Monthly contribution (INR)<input required type="number" min="0.01" max="10000000" step="0.01" value={monthly} onChange={event => setMonthly(event.target.value)} /></label>
        <label>Assumed annual return (%)<input required type="number" min="-100" max="100" step="0.01" value={rate} onChange={event => setRate(event.target.value)} /></label>
        <label>Duration (months)<input required type="number" min="1" max="600" step="1" value={months} onChange={event => setMonths(event.target.value)} /></label>
        <button type="submit" disabled={loading}>{loading ? "Calculating…" : "Compare savings scenario"}</button>
      </form>
      {error && <p className="leave-error" role="alert">{error}</p>}
      {scenario && <section className="leave-result" aria-live="polite">
        <h3>Illustrative scenario</h3>
        <dl className="loan-summary">
          <div><dt>Total contributions</dt><dd>{money(scenario.total_contributions)}</dd></div>
          <div><dt>At your assumed return</dt><dd>{money(scenario.illustrative_scenarios.assumed_return)}</dd></div>
          <div><dt>At zero return</dt><dd>{money(scenario.illustrative_scenarios.zero_return)}</dd></div>
          <div><dt>Illustrative gain / loss</dt><dd>{money(scenario.illustrative_gain_or_loss)}</dd></div>
        </dl>
        <p className="demo-note">{scenario.calculation} Result is not saved.</p>
        <p className="demo-note">{scenario.notice}</p>
      </section>}
    </section>
  );
}
