OpenAI ChatGPT and Codex assisted with implementation, debugging, tests, and documentation. The analysis and final decisions are the student's own. This project is for educational purposes and is not investment advice.

# AI verification and independent challenge record

## Current evidence

Phase 4 implements the Purdue route and manual fallback. Automated tests use synthetic responses and mocked transport. On December 8, 2026, Purdue GenAI Studio returned two genuine `gpt-oss:120b` responses. The first had two topic mismatches, and the second had an empty citation array on a missing-evidence finding. Both exports record blocked gates and no human source review. A repeat live response that passes automated validation and the student-authored source verification and challenge remain pending. [Live audits and rejection details](phase-4-validation.md#december-8-live-api-validation-and-prompt-refinement)

When you run a genuine review, download the audit JSON from the AI Committee Review page. That record includes the exact prompts, raw responses, route, model label, timestamps, validation outcomes, snapshot, and a place to capture human notes. Review the complete attempt history when identifying claims to challenge. Keep raw evidence in a permission-appropriate location such as the ignored `artifacts/` directory. Submit the record without secrets or private account details.

## Student-authored challenge template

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

Use **Challenge raised** in the review form to keep a disputed response blocked. If you request a revised response, preserve the original export first. Compare the new response with the source and revalidate it under the current case. A guardrail test fixture does not count as the required genuine challenge. This review record is separate from the Locked Changed-Input Record.
