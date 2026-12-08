# Reference-price experiment runbook

## Prepare the prediction lock

1. Start on `main` with the approved preparation commit at HEAD and a clean working tree. Record its full SHA from `git rev-parse HEAD`. That revision contains the blank template, approved protocol, runner, and unchanged inputs.
2. With AI off, independently complete all seven sections in [LOCKED_PREDICTION.md](LOCKED_PREDICTION.md). Enter your actual authorship timestamp as ISO 8601 with seconds and a numeric timezone offset. Preserve the headings and approved specification. Keep the prediction, reasoning, decision implications, declaration, and signature in your own words. Complete the record before any run or preview.
3. Review the diff locally, then make the prediction-only commit. Its immediate parent must be the preparation revision. These are instructions for the student to perform later.

   ```sh
   git diff -- docs/experiments/LOCKED_PREDICTION.md
   git add -- docs/experiments/LOCKED_PREDICTION.md
   git diff --cached --name-only
   git commit -m "Phase 5 - Lock independent reference price prediction"
   git rev-parse HEAD
   ```

4. Verify the staged list contains only the prediction file **before** committing. Push the prediction commit to GitHub `main` with GitHub Desktop's **Push origin**. Confirm GitHub displays the full SHA on `main`, and retain the commit URL and SHA. Leave `main` at that lock through the formal run. The preparation commit can travel with it in the same push. The runner checks publication itself and accepts neither a manually supplied SHA nor a cached remote-tracking ref as proof.

## Run only after authorization

At the repository root, use the existing Python 3.9.6 environment and dependencies in `requirements-lock.txt`. If needed, set up the pinned environment with the [README procedure](../../README.md#run-locally) before the formal run. Do not launch the dashboard or any AI service for this experiment. Use the approved post-lock command once:

```sh
.venv/bin/python -I -B scripts/run_reference_price_experiment.py
```

The runner requires a clean checkout and checks that HEAD is a single-parent commit whose only change from its parent is the completed prediction. It checks that the preparation parent directly follows the approved Phase 4 model revision and changes only the five designated preparation files. It compares the committed prediction structure with the parent's blank template and verifies that the anonymous public GitHub `main` ref equals local HEAD. The runner stops before loading the valuation if GitHub cannot be queried or any lock check fails. It performs no fetch, uses no API or Git credentials for remote verification, and does not consult the local tracking ref. The public lookup checks commit publication. Student authorship and prior execution history remain matters of human attestation.

If the checkout or remote ref does not match, stop and preserve the lock. Resolve the discrepancy through the project process before rerunning anything. Do not bypass the safeguard or edit the prediction after viewing results.

The command writes `results.json` and `comparison.md` to a new timestamped directory under `artifacts/reference-price-experiment/`. The JSON records the run timestamp, GitHub prediction SHA, code and infrastructure revision, input revision, policy, sleeve inputs, environment versions, and both cases. The report compares the cases. Review both files before relying on the run. A write failure may leave a partial directory, which should be retained and documented as incomplete.

## Preserve the experiment record

Keep the prediction commit intact. After the run, create a separate results record with the prediction commit URL and SHA, execution timestamp, exact command, actual outputs, comparison against the locked prediction, and implications for the investment decision and system governance. The raw files are Git-ignored by default. Review them for publication suitability and copy the intended evidence into the later results record. Report any failed or partial run instead of replacing its record with a clean narrative.
