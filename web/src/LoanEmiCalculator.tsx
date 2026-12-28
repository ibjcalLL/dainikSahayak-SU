import { useState, type FormEvent } from "react";
import { readBoundedResponseText } from "./boundedResponse.ts";

type Calculation = {
  monthly_emi: number;
  total_payment: number;
  total_interest: number;
  principal_amount: number;
  tenure_months: number;
  currency: string;
  notice: string;
  persistence: "not_saved";
};

const money = (value: number) => new Intl.NumberFormat("en-IN", {
  style: "currency", currency: "INR", maximumFractionDigits: 2
}).format(value);

export default function LoanEmiCalculator() {
  const [principal, setPrincipal] = useState("100000");
  const [rate, setRate] = useState("12");
  const [months, setMonths] = useState("12");
  const [result, setResult] = useState<Calculation | null>(null);
  const [error, setError] = useState("");
  const [loading, setLoading] = useState(false);

  async function calculate(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    setError("");
    setResult(null);
    setLoading(true);
    const controller = new AbortController();
    const timeout = window.setTimeout(() => controller.abort(), 10_000);
    try {
      const baseUrl = (import.meta.env.VITE_API_BASE_URL ?? "").replace(/\/$/, "");
      const response = await fetch(`${baseUrl}/api/v1/modules/mod_10/calculate`, {
        method: "POST",
        signal: controller.signal,
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          principal_amount: Number(principal),
          annual_interest_rate_percent: Number(rate),
          tenure_months: Number(months)
        })
      });
      const responseBody = await readBoundedResponseText(response, 16_384);
      let payload: Record<string, unknown>;
      try {
        const parsed: unknown = JSON.parse(responseBody);
        if (!parsed || typeof parsed !== "object" || Array.isArray(parsed)) throw new Error("Invalid response shape");
        payload = parsed as Record<string, unknown>;
      } catch {
        throw new Error("The calculator returned an invalid response. Please retry.");
      }
      if (!response.ok) {
        const detail = Array.isArray(payload.detail)
          ? payload.detail.map((item: { msg?: string }) => item.msg ?? "Invalid input").join("; ")
          : typeof payload.detail === "string" ? payload.detail : "Unable to calculate EMI.";
        throw new Error(detail);
      }
      const numericFields = ["monthly_emi", "total_payment", "total_interest", "principal_amount", "tenure_months"] as const;
      if (numericFields.some(field => typeof payload[field] !== "number" || !Number.isFinite(payload[field]))
        || payload.currency !== "INR" || payload.persistence !== "not_saved"
        || typeof payload.notice !== "string" || payload.notice.length > 500) {
        throw new Error("The calculator returned incomplete or unsafe result data.");
      }
      setResult(payload as unknown as Calculation);
    } catch (caught) {
      setError(caught instanceof Error && caught.name === "AbortError"
        ? "The calculator request timed out. Please try again."
        : caught instanceof Error ? caught.message : "Network error. Check the API connection and try again.");
    } finally {
      window.clearTimeout(timeout);
      setLoading(false);
    }
  }

  return (
    <section id="loan-calculator" className="panel loan-panel" aria-labelledby="loan-title">
      <div className="panel-heading">
        <div><p className="eyebrow">SERVICE MODULE · MOD_10</p><h2 id="loan-title">Loan EMI &amp; Total Interest Calculator</h2></div>
      </div>
      <p className="leave-description">Estimate monthly instalments and total interest for a reducing-balance loan.</p>
      <form className="leave-form" onSubmit={calculate}>
        <label>Loan amount (INR)<input required type="number" min="0.01" max="1000000000" step="0.01" value={principal} onChange={event => setPrincipal(event.target.value)} /></label>
        <label>Annual interest rate (%)<input required type="number" min="0" max="100" step="0.01" value={rate} onChange={event => setRate(event.target.value)} /></label>
        <label>Loan tenure (months)<input required type="number" min="1" max="600" step="1" value={months} onChange={event => setMonths(event.target.value)} /></label>
        <button type="submit" disabled={loading}>{loading ? "Calculating…" : "Calculate EMI"}</button>
      </form>
      {error && <p className="leave-error" role="alert">{error}</p>}
      {result && <section className="leave-result" aria-live="polite">
        <h3>Estimated loan summary</h3>
        <dl className="loan-summary">
          <div><dt>Monthly EMI</dt><dd>{money(result.monthly_emi)}</dd></div>
          <div><dt>Total interest</dt><dd>{money(result.total_interest)}</dd></div>
          <div><dt>Total payment</dt><dd>{money(result.total_payment)}</dd></div>
        </dl>
        <p className="demo-note">{result.notice} Result is not saved.</p>
      </section>}
    </section>
  );
}
