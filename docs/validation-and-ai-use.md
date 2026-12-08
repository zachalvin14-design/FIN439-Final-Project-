OpenAI ChatGPT and Codex assisted with implementation, debugging, tests, and documentation. ChatGPT assisted in drafting the recorded human challenge, and independent student source verification remains pending. The student retains responsibility for the analysis and final decisions. This project is for educational purposes and is not investment advice.

# AI verification and independent challenge record

## Current evidence

Four December 8 live Purdue runs returned `gpt-oss:120b` responses. The first three runs exhausted their recorded attempts without a valid result. The fourth run's first v2 completion failed the quantitative-claim check. Its correction passed structural and citation validation, and Python derived `material_concerns`. The fourth run has two exports showing the same accepted response, first with verification pending and then with a recorded human challenge. [Live audit index](../evidence/ai_reviews/README.md)

The validated response labeled August demand weakness and November forward-looking recovery projections as a material contradiction. The recorded challenge identified the chronological interpretation problem. Earlier weakness and a later forecast can coexist, and their relationship warrants scrutiny of the timing and durability of the recovery. ChatGPT assisted in drafting this challenge. Independent student verification against the original sources remains pending, and the challenge is unresolved. The committee gate recorded **Human challenge pending resolution** and blocked advancement. [Recorded challenge audit](../evidence/ai_reviews/live_review_human_challenge.json)

When you run a genuine review, download the audit JSON from the AI Committee Review page. Review the raw findings alongside the validated output, Python-derived classification and final committee gate. Compare August historical observations and November projections in their respective periods and check whether any causal claim is established by the original sources. A traceable citation can still support a narrower claim than the model makes. Keep raw evidence in a permission-appropriate location such as the ignored `artifacts/` directory.

## Independent student source verification template

| Evidence to record | Student entry |
|---|---|
| Review date, route, service, model, evidence version and case ID | Pending |
| Exact prompt location | Pending |
| Actual original response location and problematic claim verbatim | Pending |
| Original source and passage demonstrating the issue | Pending |
| Your independent challenge and reasoning | Pending |
| Your revised interpretation, or actual corrected response | Pending |
| First and revised validation outcomes | Pending |
| Effect on the qualitative gate and committee action | Pending |

Enter your reviewer name or identifier and a source-check note. The app records the UTC timestamp. Use **Challenge raised** and record the disposition or next action to keep a disputed response blocked. The timeline retains prior entries for the submitted review. Export the audit for a durable record. If you request a revised response, preserve the original export first. Compare the new response with the source and revalidate it under the current case. A guardrail test fixture does not count as the required genuine challenge. This review record is separate from the Locked Changed-Input Record.
