# Video 2 — Technical Overview

**Maximum 10:00 · Rehearsal target 8:00–9:00 · Keep your face visible on camera.** Personally confirm the ownership wording. Read the narration and use the silent screen cues.

## 0:00–0:55 · README and startup

> **Screen cue.** Face visible beside the public README. Show Run locally and the public test command, then switch to the prepared loopback app. Show `app.py` and `corporate/historical.py::load_historical_valuation()` as file references.

OpenAI ChatGPT and Codex assisted with software development, financial research, tests, documentation, and preparation of this presentation. Purdue GenAI Studio supplied the optional guarded qualitative review.

[Student confirms before speaking] The analysis and decision are mine. This project is for education and is not investment advice.

I start from a clean checkout of the public repository. The README specifies Python 3.9.6 and pinned dependencies. On the tested Mac, the matching interpreter was available as the system Python three, although Python three point nine was absent from the path. After creating the virtual environment and installing the lock file, I start Streamlit on loopback with credentials excluded. I can operate the financial views without calling any external AI service.

## 0:55–1:45 · Executive Command Center and architecture

> **Screen cue.** Select **Executive Command Center**. Show current assessment date versus historical valuation date, then show the source status and the two decisions.

The entry point is app dot py. It loads archived financials through corporate historical dot py, in load historical valuation, and calls assess in integration dot py. The app displays the financial result and the qualitative advancement state separately. The historical valuation is dated September 1, 2026. The current dashboard applies its freshness policy against the actual assessment date. This is why the current dashboard can show additional evidence warnings while displaying the same archived values.

## 1:45–3:05 · Corporate Valuation

> **Screen cue.** Select **Corporate Valuation**. Show scenario chart, threshold table, bridge and sensitivity. Open the source map and reconciliation briefly. Refer to `corporate/deere_project.py::forecast(), wacc(), dcf(), valuation()`.

The historical close was $676.08. WACC was 9.6705%. The downside, base and upside intrinsic values were $198.96, $283.93, and $345.51 per share. The engine in corporate Deere project dot py computes the forecast, wacc, dcf and valuation functions. Equipment cash flows cover the remaining fiscal 2026 stub and fiscal years 2027 through 2031. The value beyond that forecast depends on terminal growth and reinvestment. Terminal value accounts for 67.33 percent of base Equipment Operations enterprise value.

The bridge adjusts for net debt, intercompany receivables, separate Financial Services equity, and claims. The share count uses a diluted quarterly average. The source map distinguishes reported data from modeled assumptions. The amortization convention still needs reconciliation to the consolidated filing schedule, and the archived source verification flag remains false despite the AI-assisted tie-out.

The valuation gap compares intrinsic value with price. The margin of safety uses base intrinsic value as its denominator. Modeled downside loss compares the downside case with price, and the policy price ceiling comes from the tighter of the two economic tests.

## 3:05–4:25 · Portfolio Construction and the handoff

> **Screen cue.** Open **Portfolio Construction**. Show the weight table and the cap separately. Point out the Treasury note sleeve. Show `integration.py::corporate_gate(), assess()` and `analytics.py::optimize()`.

Corporate gate in integration dot py checks valuation economics and evidence. Assess checks whether there are compatible Deere risk inputs and passes the effective cap to optimize in analytics dot py. It is a hard upper bound on Deere. The optimizer minimizes portfolio variance while keeping weights long-only and fully invested, gross expected annual return at or above 6.50 percent, and Treasury reserve at or above 3 percent. The policy maximum for an eligible Deere position is 5 percent. Missing compatible one-year Deere return, volatility and covariance inputs keep the effective cap at zero here.

The modeled portfolio returns 6.50 percent gross expected annual return, 8.67 percent annual volatility, and a 22.18 percent Treasury reserve. Actual direct Deere weight is zero. The sleeve inputs are illustrative, and Treasury notes have duration risk. I use the portfolio result to check feasibility under assumptions. It does not describe a realized return or authorize deployment.

## 4:25–5:35 · Integrated Scenario Analysis

> **Screen cue.** Open **Integrated Scenario Analysis**, first the completed experiment and then the synthetic table. Use the pinned lock and results tabs without running the experiment.

The original prediction was signed, publicly locked, and discloses AI-assisted preparation and my report of an instructor exception. Original approval and official rubric treatment are open. The formal run itself used deterministic calculations with AI review turned off. It changed just the reference price, from $676.08 to $540.86, and kept the date, valuation assumptions and portfolio controls fixed.

All eight grouped predictions were confirmed. The base valuation gap moved from negative 58.00 to negative 47.50 percent. Margin of safety improved by 47.62 percentage points and modeled downside loss fell by 7.36 points. Both cases still failed the economic thresholds, kept Deere at zero, and retained DEFER and REVISE. The synthetic tests answer a different question. With a 9.2 percent target a qualifying change makes a positive bound material to feasibility. A separate test shows that attractive corporate economics cannot overcome an infeasible portfolio mandate.

## 5:35–6:55 · AI Committee Review

> **Screen cue.** Open **AI Committee Review**. Show case version and archived attempts. Leave both submission controls unused. Point to `ai_risk_reviewer.py::invoke_purdue(), prepare_case(), build_prompt(), validate_response(), evaluate_committee_gate()` and `ai_review_dashboard.py::render_ai_review()`.

Invoke Purdue in ai risk reviewer dot py is the live entry. Prepare case binds the financial and evidence snapshot. Build prompt creates the exact prompt, and validate response checks JSON structure, matched citations, same-topic support and the financial-state echo. Python derives the qualitative status. It allows an initial completion and up to two corrections. If access fails, the documented manual route captures the exact prompt and pasted actual output and uses the same validation.

Render AI review in ai review dashboard dot py displays the case, attempts and human source-check record. Evaluate committee gate holds a stale, invalid, or disputed review. Passing the schema and citation checks does not settle source interpretation. The archived review had material concerns and remains blocked. I separately verified the chronology sources and signed the corrected interpretation. The AI does not change financial inputs or weights.

## 6:55–8:35 · Validation and Governance

> **Screen cue.** Open **Validation and Governance**. Show the public test and clean-checkout evidence. Scroll to the open human actions.

The tests address the highest-risk claims. There are known answers for financial diagnostics and a closed-form portfolio case. Failure fixtures cover malformed valuation data, nonfinite inputs, invalid covariance and missing risk evidence. When the mandate is infeasible, the app explains that result and shows the actual optimized weight as unavailable. The test suite also checks AI output rejection, correction, and challenge handling with mocked transport.

The development suite passed 141 tests, with 112 available publicly. The documented clean checkout used two fresh environments and included a cache-free dependency install. The app started without credentials, served its root and health endpoints, and rendered all six sections in AppTest. The recorded public evidence is readable even without running the app. This is AI-assisted technical reproduction. The independent cold run, manual browser review and independent model checks are still open.

[Application](../../app.py) · [Historical loader](../../corporate/historical.py) · [Financial engine](../../corporate/deere_project.py) · [Integration](../../integration.py) · [Optimizer](../../analytics.py) · [AI reviewer](../../ai_risk_reviewer.py) · [AI UI](../../ai_review_dashboard.py) · [Public lock](https://github.com/zachalvin14-design/FIN439-Final-Project-/commit/aa1d8d3a890403522d68c405855706cc14be82dc) · [Public results](https://github.com/zachalvin14-design/FIN439-Final-Project-/commit/dc6ae4616ea48546716fbdf4d938e4d8069b3622)
