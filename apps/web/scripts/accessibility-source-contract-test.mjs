import assert from "node:assert/strict";
import { readFileSync } from "node:fs";

const app = readFileSync("src/App.tsx", "utf8");
const directory = readFileSync("src/ModuleDirectory.tsx", "utf8");
const html = readFileSync("index.html", "utf8");
const css = readFileSync("src/styles.css", "utf8");

const checks = [
  ["document shell declares a language and responsive viewport", /<html lang="en">/.test(html) && /name="viewport"/.test(html)],
  ["application has a main landmark with a stable skip-link target", /<main id="main-content"/.test(app) && /href="#main-content"/.test(app)],
  ["skip link is keyboard-revealed", /\.skip-link:focus\s*\{[^}]*transform:\s*translateY\(0\)/s.test(css)],
  ["primary navigation has an accessible landmark label", /<nav className="dashboard-nav" aria-label="Main navigation">/.test(app)],
  ["navigation links target named page sections", /href="#home"/.test(app) && /href="#module-directory-title"/.test(app) && /id="module-directory-title"/.test(directory) && /href="#my-tasks"/.test(app) && /href="#ai-mitra"/.test(app) && /href="#privacy-controls"/.test(app)],
  ["text scaling controls have distinct accessible names", /aria-label="Decrease text size"/.test(app) && /aria-label="Increase text size"/.test(app)],
  ["text scaling feedback is announced politely", /aria-live="polite"[^>]*aria-label=/.test(app)],
  ["connection status uses a polite live region", /role="status" aria-live="polite" aria-atomic="true"/.test(app)],
  ["task completion summary exposes live updates", /aria-live="polite" aria-atomic="true">\{completedCount\}/.test(app)],
  ["language selector has an associated visible or screen-reader label", /<label className="language-picker">[\s\S]*?<span className="sr-only">/.test(app)],
  ["interactive controls retain visible keyboard focus styling", /:focus-visible\s*\{[^}]*outline:\s*3px/s.test(css)],
  ["mobile layout breakpoint is defined", /@media\s*\(max-width:\s*680px\)/.test(css)],
  ["minimum common control target height is at least 44px", /button,\s*(?:input,\s*select|select,\s*input)\s*\{[^}]*min-height:\s*44px/s.test(css)],
  ["reduced-motion preference disables smooth scrolling and transitions", /@media\s*\(prefers-reduced-motion:\s*reduce\)[\s\S]*?scroll-behavior:\s*auto[\s\S]*?transition:\s*none/s.test(css)],
  ["text resize controls respect bounded minimum and maximum values", /Math\.max\(0\.9/.test(app) && /Math\.min\(2\.0/.test(app)],
  ["decorative brand image is hidden from assistive technology", /className="brand-mark"[^>]*alt="" aria-hidden="true"/.test(app)]
];

let failures = 0;
for (const [name, passed] of checks) {
  if (passed) console.log(`PASS ${name}`);
  else { failures += 1; console.error(`FAIL ${name}`); }
}
assert.equal(failures, 0, `${failures} accessibility source contract(s) failed`);
console.log(`Result: ${checks.length}/${checks.length} accessibility source contracts passed.`);
console.log("NOTE: Static source contracts only; automated browser accessibility scans and manual assistive-technology testing remain necessary.");
