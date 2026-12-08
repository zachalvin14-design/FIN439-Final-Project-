# Recording and rehearsal guide

**Status · Preparation only.** The three-video plan and 3–5 minute windows are provisional. Confirm the official count, duration, format, disclosure, and submission requirements before recording. Review the wording in your own voice and retain any open verification or decision status.

## Suggested recording sequence

| Video | Prepare these views | Finish on |
|---|---|---|
| [1. Executive overview](video-scripts/video-1-executive-overview.md) | Executive Command Center → Corporate Valuation → Portfolio Construction | Executive Command Center and the two proposed decisions |
| [2. Experiment and validation](video-scripts/video-2-experiment-and-validation.md) | Public lock → published result table → Integrated Scenario Analysis | Validation and Governance and the clean-checkout report |
| [3. AI and governance](video-scripts/video-3-ai-and-governance.md) | AI Committee Review archive → published AI evidence → chronology worksheet | Executive brief and reversal conditions |

Record in this order so each clip has a distinct purpose. Start every clip with its spoken AI-use and student-responsibility disclosure. Rehearse transitions and check timing with the screen navigation included.

## Credential-free setup

From the repository root, follow the [README setup instructions](../README.md#run-locally). With the pinned environment installed, launch using a cleared process environment:

```sh
env -i PATH=/usr/bin:/bin PYTHONDONTWRITEBYTECODE=1 .venv/bin/python -m streamlit run app.py --server.address 127.0.0.1 --server.headless true --browser.gatherUsageStats false
```

Open the loopback URL printed by Streamlit. Use a clean browser window with account pages, mail, password managers, terminal history, and personal tabs closed. Share only the recording window and silence notifications. Keep environment files and credential settings out of view. Leave the Purdue and manual submission controls unused. Demonstrate the preserved AI evidence and the published experiment comparison instead of generating a new response or running the experiment.

Use a readable landscape layout with the sidebar visible when navigating. Fit the chart title, units, and relevant table rows on screen; enlarge browser text if the preview looks small. Keep default policy settings and leave a short pause at each chart or decision card. Show the historical valuation date separately from the current dashboard assessment date.

## Financial cue card

| Topic | Figures and labels to verify on screen |
|---|---|
| Historical Deere valuation | September 1, 2026 close $676.08 and WACC 9.6705%. Downside $198.96, base $283.93, upside $345.51 per share. |
| Economic gate | Base gap −58.00%, base margin of safety −138.11%, modeled downside loss 70.57%, historical policy ceiling $241.34. Policy minimum margin 15% and maximum downside loss 30%. |
| Portfolio | 6.50% gross expected annual return, 8.67% annual volatility, and 22.18% combined Treasury reserve. Effective Deere cap and optimized direct Deere weight both 0.00%. |
| Locked experiment | $676.08 to $540.86. All eight grouped predictions confirmed. Base gap +10.50 percentage points, margin +47.62 points, downside loss −7.36 points. Weight and recommendations remained unchanged. |
| Decisions and validation | Proposed DEFER and REVISE. 141 local and 112 publicly runnable automated tests passed. Independent human verification remains open. |

Use “percentage points” for changes between percentage metrics, “modeled gross expected return” for the portfolio output, and “Treasury reserve” for the combined bill and note sleeves. Say WACC as “weighted average cost of capital” on first use.

## Evidence tabs to stage before recording

- [Audited public application revision](https://github.com/zachalvin14-design/FIN439-Final-Project-/tree/e477f89d41d97722855918f07fab418c4267294d) · [Permanent prediction lock](https://github.com/zachalvin14-design/FIN439-Final-Project-/commit/aa1d8d3a890403522d68c405855706cc14be82dc) · [Permanent results commit](https://github.com/zachalvin14-design/FIN439-Final-Project-/commit/dc6ae4616ea48546716fbdf4d938e4d8069b3622)
- [Archived AI evidence](https://github.com/zachalvin14-design/FIN439-Final-Project-/blob/65a84f50e862f82bd8c99e4ec9498073901d94ec/evidence/ai_reviews/README.md) · [Chronology worksheet](https://github.com/zachalvin14-design/FIN439-Final-Project-/blob/66f4bb450dd2edef6cae2efe3cd043bb6df35278/docs/ai-challenge-review-worksheet.md)
- [Clean-checkout validation](https://github.com/zachalvin14-design/FIN439-Final-Project-/blob/66f4bb450dd2edef6cae2efe3cd043bb6df35278/docs/clean-checkout-validation.md) · [Executive brief](https://github.com/zachalvin14-design/FIN439-Final-Project-/blob/53afbda5a12267557c26c0f4ae22d90bd31895c8/docs/executive-decision-brief.md)

## After recording

Generate captions from the actual recording or transcribe its audio. Compare the transcript against playback, correct recognition and punctuation errors, and check company names, numerical signs, percentages, and financial terminology against the audio and evidence. If a spoken number is wrong, rerecord the segment or supply a visible correction and preserve the meaning of the recording in the transcript. Keep the opening disclosure and associate each corrected transcript with its verified recording URL. [Transcript preparation](transcripts/README.md)

- [ ] Official format and duration confirmed, with the opening disclosure audible.
- [ ] Financial figures and decision labels agree with the screens and published evidence.
- [ ] Audio is intelligible, screen text is readable, and transitions are easy to follow.
- [ ] Capture contains no credentials, private pages, or live provider calls.
- [ ] Historical sensitivity, synthetic tests, and open human review are accurately distinguished.
- [ ] Final recording and corrected transcript agree, and links work for the intended audience.
