# Purdue GenAI Studio live review evidence

All five exports came from the Purdue GenAI Studio API using `gpt-oss:120b` on December 8, 2026. They represent four runs and seven distinct completions. The last two exports share the same submitted case and full attempt history. The legacy contract version is inferred from the embedded schema, and v2 is recorded explicitly. Times below are completion times in UTC. The challenge export does not contain a separate challenge timestamp.

| Export | Contract | UTC | Attempts and outcome | Human verification and committee gate |
|---|---|---|---|---|
| [Original rejection](live_review_rejected.json) | Legacy v1 | 17:13:17 | 1. Same-topic citation rule failed. | Pending. Invalid AI output. |
| [Second rejection](live_review_rejected_attempt_2.json) | Legacy v1 | 17:27:18 | 1. The seventh finding had an empty citations array. | Pending. Invalid AI output. |
| [Third rejection](live_review_rejected_attempt_3.json) | Legacy v1 | 17:38:09–17:39:12 | 3. The first completion failed the same-topic citation rule. Both corrections returned classifications that conflicted with material missing-evidence findings. | Pending. Invalid AI output. |
| [Validated review](live_review_validated.json) | v2 | 17:49:33–17:50:03 | 2. The first completion failed the quantitative-claim check. The correction validated. Python derived `reviewed` and `material_concerns`. | Pending. Material concerns. |
| [Recorded human challenge](live_review_human_challenge.json) | v2 | Same completions as the validated review | Same two attempts. The accepted model output and Python classification are unchanged. | Challenge raised. Human challenge pending resolution. |

All five audits report `can_advance: false`, a financially blocked case, a zero direct Deere cap and a zero modeled direct Deere allocation. The recorded challenge addresses a chronology error in a validated finding. ChatGPT assisted with drafting the challenge. Independent student verification remains pending.

## Integrity and publication review

The exports were checked for credential and authorization patterns, opaque tokens, private identifiers, sensitive configuration, and restricted course material. The review identified project model inputs, public-filing summaries, model outputs, and the challenge note. No sensitive or restricted content was identified. The original JSON bytes were preserved. Local replays checked the recorded outcomes and used no live provider calls.

| File | SHA-256 |
|---|---|
| `live_review_rejected.json` | `2ddc8c91938b8cc5a319e3b189a41a821f10faee45b1eac1ff545a908f737787` |
| `live_review_rejected_attempt_2.json` | `84114703c4e850c1f4a2f03553e36208b1fb829f772836bb8cc9ce07936aebaa` |
| `live_review_rejected_attempt_3.json` | `644f652e4c8168ed9ee9d7978c1c5cff063e33ded00cb7fff12186a7c368e59f` |
| `live_review_validated.json` | `ea73afac91d06c3afb0c093d3f4df2e5ebe47e778b7a74138d4d7779080adac0` |
| `live_review_human_challenge.json` | `de8858b8417b9fa0f289ed11474bf0c4b73ab556e96f5c391760329450e8246c` |
