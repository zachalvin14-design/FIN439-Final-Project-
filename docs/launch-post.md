OpenAI ChatGPT and Codex assisted with development, research, preparing the prediction, validation, documentation, and drafting this post. Purdue GenAI Studio provided the separate guarded qualitative review.

**Student statement for personal confirmation:** “The analysis and decision are mine. This project is for education and is not investment advice.”

# Meridian Integrated Financial Intelligence

*Unpublished FIN 439 launch-post draft for student review.*

My FIN 439 capstone began with a question that an investment committee could act on: should a one-year portfolio hold a direct position in Deere? A second question follows from the first. Is the system producing that recommendation ready to support a decision involving capital? Meridian Integrated Financial Intelligence connects those questions without merging them. The proposed answers are **DEFER** the direct investment and **REVISE** the system before live decision use.

A corporate valuation can explain what a business may be worth, and an optimizer can show what fits within a mandate. I wanted each part to affect the other in a way a reviewer could inspect. I reused the Deere forecast, discounted cash flow model, and equity bridge from prior corporate work and the optimization, mandate, and stress methods from earlier portfolio work. The integration passes a material input between them: the effective upper bound on the direct Deere weight.

The corporate component starts with a September 1, 2026 historical close of $676.08. At a 9.6705% weighted average cost of capital, modeled intrinsic value was $198.96 in the downside case, $283.93 in the base case, and $345.51 in the upside. The base margin of safety was negative and modeled downside loss exceeded policy. The corporate gate uses those diagnostics and evidence checks to determine eligibility. The investment component also needs compatible one-year risk and return evidence before the optimizer can receive a positive Deere cap.

The minimum-variance model enforces long-only and fully invested weights, a 6.50% modeled gross expected return floor, and a 3% combined Treasury reserve. With the Deere bound at zero, the illustrative allocation achieved 6.50% expected gross return, 8.67% annual volatility, and a 22.18% Treasury reserve. The reserve includes Treasury notes with duration exposure. Those outputs describe the model's feasible allocation. They do not show a realized return or authorize an investment.

AI helped with implementation, research and testing. A particularly useful lesson came from distinguishing the permitted cap from actual optimized weight. When a mandate is infeasible, the optimizer has no verified weight to report, even if the effective cap is positive. A synthetic regression now exercises that case. Making these states visible helps a reviewer see where the system stops and why.

The application also has a guarded AI reviewer for qualitative evidence. It reviews whether source passages support interpretations about demand, operating risks and financing. The system checks the response structure, financial case identity and citation passages, and limits correction attempts. The archived chronology challenge shows why those controls need a human counterpart. A weaker FY2026 outlook and a subsequent FY2027 recovery forecast compare different periods and can coexist. Passing the citation checks does not settle the interpretation. I checked the original outlooks and signed the corrected interpretation on December 8, 2026. The archived gate remains blocked, and independent financial verification remains open.

The locked experiment asked whether an approximately 20% reference-price reduction changed the decision. The signed public prediction disclosed AI-assisted preparation and a student-reported instructor exception. The original approval and its treatment under the official rubric remain open. The actual run was deterministic with AI review off. It changed the price from $676.08 to $540.86 and held other assumptions constant. All eight grouped predictions were confirmed. Valuation diagnostics improved, but the direct Deere allocation and both recommendations stayed the same. Separate synthetic tests demonstrate that the integration can change feasibility under qualifying inputs. The historical experiment did not cross those gates.

The repository includes the published prediction and results, source reconciliation, and archived review evidence. The public suite passed 112 automated tests. An AI-assisted fresh checkout installed the pinned dependencies, reproduced the financial outputs, and exercised all six views functionally. An external human cold run, manual browser acceptance and independent financial review remain outstanding. The financial inputs also retain important limitations, including terminal value concentration, unresolved amortization scope, and absent compatible Deere risk data.

The next review should start with the evidence most likely to change a decision. That means refreshing the historical inputs, testing whether the equipment and financing assumptions are defensible, and obtaining verified one-year Deere risk information before reconsidering direct exposure.

The biggest lesson for me was that each piece of evidence has a job. A price sensitivity shows how a diagnostic responds. A model test shows whether a financial constraint behaves as intended. A traceable AI citation helps someone check the interpretation. A decision needs those pieces brought together with verified inputs, clear limits, and human judgment. Meridian is an academic prototype and the preserved evidence is available for review.

[Meridian Integrated Financial Intelligence repository](https://github.com/zachalvin14-design/FIN439-Final-Project-)
