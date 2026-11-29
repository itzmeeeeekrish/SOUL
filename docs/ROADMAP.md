# SOUL – Development Roadmap

**Current stage:** Milestone 2 – Data and baseline communication detector, with the local text-analysis API and safety-advisory layer implemented. The user reported **265 backend tests passed in 19.31s on 18 November 2026**, before the newly added 72-case synthetic benchmark evaluator and its tests. The evaluator's first local test-suite run and benchmark run are now the active acceptance checks. The live API still uses the historical Mendeley TF-IDF + Logistic Regression model; the multilingual and ScamShield experiments remain separate. Source/privacy approval, reliable multilingual coverage and independent campaign/source-held-out validation remain pending. The original Mendeley train/validation/test split and model artifact remain frozen. Milestones 0 and 1 are complete.
**Working rule:** Build small, testable increments. Do not mark a feature complete until its acceptance criteria have been checked and the work is documented.

## Product objective

Build an Android-first, privacy-conscious assistant that assesses individual suspicious digital events, optionally connects related evidence, analyses authorised financial records for anomalies, and explains safe next steps using verified knowledge.

A single event can be an incident. Cross-channel correlation is optional context, not a requirement for detection.

## Milestone 0 – Repository foundation

- [x] Create public GitHub repository.
- [x] Add initial README.
- [x] Add architecture, roadmap and learning documentation.
- [x] Add Python/Android ignore rules.
- [x] Agree on development workflow and commit conventions.

**Acceptance:** A newcomer can understand the project goal, boundaries, proposed architecture and next milestone from the repository.

## Milestone 1 – Backend foundation

- [x] Clone the repository locally and create a Python 3.13 virtual environment.
- [x] Pin the initial direct dependencies in backend/requirements.txt.
- [x] Create a minimal FastAPI application.
- [x] Add a /health endpoint.
- [x] Load configuration from environment variables / the local .env file.
- [x] Add a basic automated health-endpoint test.
- [x] Add a placeholder-only .env.example.
- [x] Document setup, run and test commands in backend/README.md.
- [x] Install dependencies and start the API on the local computer.
- [x] Run the automated tests locally and record the passing result (1 passed, no warnings).

**Acceptance met (10 November 2026):** The API started locally, the /health endpoint returned the expected response in a browser, pytest reported 1 passed with no warnings, and the local .env file is ignored by Git. No credentials or actual secrets were added to the repository.

## Milestone 2 – Data and baseline communication detector

- [x] Define a documented dataset schema in `data/dataset_schema.md`.
- [x] Download and structurally inspect the Mendeley 2022 candidate archive; document source, labels, licence and limitations in `data/source_review.md`.
- [x] Locally audit labels, exact duplicates, privacy-pattern candidates and source metadata flags; prepare a redacted derivative under Git-ignored `data/private/` and quarantine conflicting labels.
- [ ] Complete dataset/source approval after privacy, annotation and licence review; do not redistribute raw or prepared third-party messages without a separate permission check.
- [x] Create a synthetic starter dataset v1 (24 rows) and a grouped v2 dataset (84 rows) in `data/synthetic/`.
- [x] Define legitimate, spam and scam labels in `data/annotation_guide.md` and apply them to synthetic examples.
- [x] Assign synthetic v2 campaign groups to train/validation/test in `data/split_strategy.md`; verify that no campaign crosses splits. Real-source/campaign split still requires approved third-party data.
- [x] Build a local preprocessing utility for label mapping, exact-text deduplication, conflict quarantine and candidate-pattern redaction.
- [x] Preserve original `source_label` separately from the historical provisional `label`; add empty `soul_label`, `review_status=pending` and `annotation_note` fields without changing the frozen baseline target.
- [x] Extend prepared-data validation to check source-label mappings and human-review states.
- [x] Regenerate the local prepared CSV with provenance fields, run the validator and full test suite; do not regenerate or alter the frozen baseline split/model.
- [x] Create and validate a deterministic grouped train/validation/test split for the prepared Mendeley candidate; keep identical masked text within one partition.
- [x] Run the fixed text-only TF-IDF + Logistic Regression baseline and record validation/test metrics.
- [x] Report precision, recall, F1, confusion matrix and false-positive rate.
- [x] Run the validation-only error report; inspect masked misclassifications locally and share aggregate counts only (manual reason categorisation remains pending).

**Acceptance:** A repeatable training/evaluation script runs; the test split is not used for training; limitations and class balance are documented. Synthetic v2 validation passed on 10 November 2026. The Mendeley candidate exists only as a local ignored derivative; source/privacy approval remains pending. The grouped 70/15/15 split passed integrity checks. The first ML baseline was trained and evaluated locally, and the latest complete backend suite passes **57 tests in 14.21s**. Metrics and limitations are recorded in `data/model_baseline.md`. Dataset source/privacy approval and external campaign-independent validation remain pending.

| 2026-11-11 | Added and ran the validation-only baseline error-analysis utility; added eight unit tests | Validation: 856 rows, 825 correct, 31 misclassified (accuracy 0.9638). Error pairs: spam → scam 14; legitimate → spam 7; scam → spam 5; spam → legitimate 5. Script verifies the original validation split hash and did not read the test set. Eight focused error-analysis tests and the complete backend suite now pass (39 passed in 5.16s); message-level CSV remains local/private | Clarify source-label vs SOUL-label rules, preserve original source labels, and design a reviewable annotation workflow before any relabelling or model tuning; keep the initial test split frozen |

| 2026-11-11 | Manually reviewed the 31 validation misclassifications from the user-uploaded local report | Spam → scam: 14; legitimate → spam: 7; scam → spam: 5; spam → legitimate: 5. Nineteen errors cross the spam/scam boundary, indicating source-label overlap; 12 involve legitimate messages with short/context-poor or neutral/personal wording. No message content was committed | Clarify annotation definitions and preserve original source labels before model tuning; add reviewed hard negatives; keep the initial test split frozen |

| 2026-11-11 | Added source-label provenance and explicit SOUL review fields to the prepared-data workflow | Preparation output now keeps original `source_label`, retains the old provisional `label` for baseline compatibility, and adds blank `soul_label`, `review_status=pending` and `annotation_note`. Validator/tests check mapping and review-state consistency. Local execution pending | Pull, regenerate `mendeley_prepared.csv`, run its validator and full test suite. Do not overwrite existing split/model artifacts; review labels in a separate future dataset version |

| 2026-11-11 | Regenerated and validated the prepared dataset with source-label provenance fields | 5,797 records; source labels: ham 4,834, smishing 528, spam 435; provisional labels: legitimate 4,834, scam 528, spam 435; all 5,797 review states pending; zero invalid mappings or review-state inconsistencies; residual known regex candidates 0. Full suite: 45 passed in 5.25s. Existing baseline split/model were not regenerated | Generate the blinded 31-error review queue; keep its label/prediction key separate until independent annotation is complete |

| 2026-11-11 | Added a blinded validation label-review queue builder and 12 tests; locally verified the complete test suite on 12 November | Blind file hides source labels and model predictions; separate key contains labels/scores but no message text. Script verifies validation fingerprint and source-provenance mapping. Full local suite: **57 passed in 14.21s**, including the 12 queue tests. Queue-generation script still needs a local run | Run `python data\build_validation_label_review_queue.py`; inspect the blind sheet first and keep both outputs local/private |

- [x] Run the full suite after adding the 12 blinded-review-queue tests: **57 passed in 14.21s** (12 November 2026).

| 2026-11-12 | Completed an assistant-assisted, text-only preliminary assessment of the 31 blind validation errors | Suggested labels: spam 15, legitimate 6, scam 3, needs_review 7. SOUL labels remain blank and review_status remains pending in the delivered suggestion CSV. At that stage the separate model/source key had not yet been inspected; it was later compared against the completed assistant text-only suggestion sheet on 12 November 2026. This error-selected subset is not representative and suggestions are not human ground truth | User/human reviewer should accept, amend or leave each suggestion pending; only then should approved `soul_label` values be recorded. Do not train on assistant suggestions directly or change the frozen baseline |

| 2026-11-12 | Compared the assistant's 31 text-only label suggestions with the uploaded source/model key | All 31 review IDs matched one-to-one. The 31 source-mapped labels were legitimate 7, scam 5, spam 19. Assistant suggestions: legitimate 6, spam 15, scam 3, needs_review 7. Of 24 definitive suggestions, 11 matched the source mapping and 13 differed; 7 were left unresolved. All five source-smishing/scam cases were suggested as spam. The key was opened only after the blind text-only suggestions had been produced. These are advisory suggestions, not human ground truth | Do not relabel automatically. Human adjudication or a second independent reviewer is required; preserve the source/model key and frozen baseline. Investigate the five smishing→spam suggestions and 14 spam→scam errors as separate cases |

| 2026-11-12 | Built SOUL Master Dataset v1 from the uploaded prepared data, baseline splits, quarantines and review files | Master: 5,797 unique prepared records. 5,795 map to existing splits (expanded prepared-record counts: train 4,049; validation 872; test 874); 2 are in one post-redaction split quarantine. Original baseline split files (4,004/856/861 model rows) copied unchanged. Source quarantine: 34 groups / 68 occurrences. 31 validation review IDs joined to 33 prepared rows; uploaded review file marks 24 IDs reviewed and 7 needs_review. All 31 labels match assistant suggestions; 30/31 notes match, so independent human adjudication is not established. Package integrity checks passed; no message-level data committed to GitHub | Keep the package local/private; human-adjudicate assistant-suggestion-derived labels, verify source licence/privacy approval, and run the 12 new blinded-review tests locally before the next code milestone |

## Milestone 2.1 – Message pipeline evaluation and reliability

- [x] Add a version-controlled 72-case constructed synthetic challenge benchmark.
- [x] Balance the raw-model-eligible cases across legitimate, spam and scam (22 per class).
- [x] Include benign KYC, payment, OTP-expiry, URL and promotional-urgency hard negatives.
- [x] Include six protective-credential-warning cases and six unsupported Hindi/Hinglish cases with expected abstention behaviour.
- [x] Add an evaluator that reports raw model predictions separately from final API decisions.
- [x] Report per-class precision, recall, F1, confusion matrices, false-positive rates, analysis-status matches, indicator precision/recall and guard behaviour.
- [x] Keep outputs aggregate or case-ID-only under Git-ignored `data/private/evaluation/`; do not export message text.
- [x] Ensure the evaluator does not train a model, modify artifacts or read the frozen Mendeley test partition.
- [ ] Run the expanded backend test suite locally after pulling the evaluator tests.
- [ ] Run `python data/evaluate_message_benchmark.py` with the user's existing trusted local model artifact and review the aggregate report.
- [ ] Record model failures and rule false positives separately; do not tune the classifier against this fixed challenge set alone.

**Acceptance boundary:** The benchmark is a constructed synthetic regression set with scenario-defined labels and signal annotations. It is not independently human-verified ground truth, a representative sample of real messages, or a real-world accuracy benchmark. Acceptance requires a successful local run and a report whose claims preserve those limitations.

## Milestone 3 – Supported evidence processing

- [ ] Implement URL parsing and safe canonicalisation.
- [ ] Add QR decoding in a controlled workflow.
- [ ] Add OCR for user-selected images/screenshots.
- [ ] Validate file type, size and malformed inputs.
- [ ] Ensure decoded URLs are analysed, never automatically opened.
- [ ] Add tests for benign, suspicious and malformed examples.

**Acceptance:** Each input type returns structured data and a clear, testable assessment. The app does not claim access to content it cannot observe.

## Milestone 4 – Individual event assessment and incident model

- [ ] Define event and incident schemas.
- [ ] Allow an incident to contain exactly one event.
- [ ] Store detector outputs with model/version and timestamps.
- [ ] Produce an explainable event-level risk result.
- [ ] Add controlled incident history and deletion behaviour.

**Acceptance:** One suspicious event can be assessed and shown as a standalone incident.

## Milestone 5 – Cross-channel correlation

- [ ] Extract and normalise selected entities.
- [ ] Define explicit relationship types and provenance.
- [ ] Implement explainable exact-match rules first.
- [ ] Add time-aware context without assuming causation.
- [ ] Include unrelated hard-negative examples.
- [ ] Compare independent detection with correlation-assisted assessment.
- [ ] Measure relationship precision/recall and incident-level precision/recall.

**Acceptance:** Every proposed link can be traced to supporting evidence; unrelated events are not automatically grouped; correlation can be skipped when evidence is insufficient.

## Milestone 6 – Financial account integrity prototype

- [ ] Define a synthetic bank statement and FD-record schema.
- [ ] Parse sample CSV/PDF-derived structured records (no real customer data in Git).
- [ ] Reconcile opening balance, credits, debits and closing balance where fields permit.
- [ ] Flag unrecognised or unexplained transaction patterns for user review.
- [ ] Compare expected FD state with a later authorised/sample record.
- [ ] Add tests for missing rows, duplicates, reversals and legitimate unusual activity.
- [ ] Document that customer-side records do not expose internal bank audit logs.

**Acceptance:** The prototype explains the exact rows and rules behind each anomaly and does not claim to prove fraud.

## Milestone 7 – RAG knowledge engine

- [ ] Select a small set of official public guidance sources.
- [ ] Record issuer, URL, publication date, retrieval date and version.
- [ ] Build ingestion, chunking and retrieval.
- [ ] Add keyword + vector retrieval.
- [ ] Return source-linked answers.
- [ ] Test citation correctness, relevance and unsupported-claim rate.
- [ ] Add abstention when no relevant source is retrieved.
- [ ] Test prompt injection in submitted and retrieved content.

**Acceptance:** Answers display traceable sources and can decline to answer when evidence is insufficient.

## Milestone 8 – Android application and supported monitoring

- [ ] Create the Kotlin/Jetpack Compose application.
- [ ] Build an incident and warning screen.
- [ ] Implement a user-initiated share/import fallback.
- [ ] Evaluate the permitted Android integration for each data source.
- [ ] Request permissions just in time with clear explanations.
- [ ] Add Hindi/Hinglish text-to-speech.
- [ ] Add notification settings, consent review and deletion controls.
- [ ] Test on real devices and document unsupported cases.

**Acceptance:** Only supported signals are monitored; permission denial does not break unrelated functionality; the user can see and control monitoring.

## Milestone 9 – Evaluation and demonstration

- [ ] Compare baseline and correlation-assisted models.
- [ ] Report precision, recall, F1, false positives and latency.
- [ ] Evaluate RAG retrieval and citation correctness.
- [ ] Run usability tasks with informed consent.
- [ ] Document device/Android version and permission limitations.
- [ ] Prepare reproducible demo scenarios using synthetic data.
- [ ] Write final technical report and viva notes.

**Acceptance:** Results are reproducible, claims match evidence, and all known limitations are presented honestly.

## Prioritisation

For the first working prototype, prioritise:

1. Backend and clean data schemas.
2. One individual-event detector.
3. One-event incident record.
4. QR/URL or screenshot workflow.
5. Explainable correlation as a later layer.
6. Synthetic financial-record reconciliation.
7. RAG only after detection and evidence structures are stable.

Do not start with live banking integrations, unrestricted background monitoring, live call interception or deepfake video detection.

## Progress log

Update this section after each meaningful development session.

| Date | Work completed | Tests/evidence | Next step |
|---|---|---|---|
| 2026-11-09 | Created repository, expanded README, added architecture, roadmap, Hinglish learning notes and ignore rules | Documentation files verified on GitHub; application tests not applicable yet | Begin backend foundation |
| 2026-11-10 | Added FastAPI app, /health endpoint, environment configuration, pinned dependencies, test and setup docs; cloned locally, created Python 3.13 venv, started API, verified /health in browser and ran pytest | `python -m pytest -q` → `1 passed in 0.70s`, no warnings; browser health response confirmed | Begin Milestone 2 dataset design |
| 2026-11-10 | Defined schema/annotation guide; added v1 (24 rows) and v2 (84 rows, 21 campaign groups), fixed campaign-aware train/validation/test assignments and updated the validator | Local v1 validation passed earlier; local v2 validation passed: 84 rows, 28 per class, 60/12/12 split, 21 groups, no campaign crosses splits. No third-party dataset imported | Inspect and approve primary three-class data, then deduplicate and privacy-scan before model training |

| 2026-11-11 | Ran the enhanced Mendeley privacy audit; recorded label-wise counts and pattern combinations; added a local masked-review CSV generator | Enhanced local audit: 907/5,971 rows flagged; at least one candidate in 20 ham, 605 smishing and 282 spam rows. 5,064 rows had no candidate. Counts are regex flags, not confirmed PII. Masked-review generator committed but not yet run | Run the masked-review generator locally and inspect the masked candidate rows without sharing the output; report aggregate classifications only |
| 2026-11-11 | Generated the local masked privacy review CSV (907 rows: 20 ham, 605 smishing, 282 spam); added a count-only summary helper and made the masked CSV annotation-ready with spreadsheet formula-prefix protection | Candidate counts exactly match the audit's label-wise "ANY" counts. The masked file remains under Git-ignored `data/private/`; no manual classification or summary run yet | Pull and rerun `python data\\create_masked_privacy_review.py`, classify rows locally in the new manual_review_category column, then run `python data\\summarize_privacy_review.py` and share aggregate counts only |

| 2026-11-11 | Added grouped masked-template privacy review queue and four unit tests | Code and test files committed; unit tests and local queue generation have not yet been run | Pull, run `python data\\build_privacy_review_queue.py`, then run the backend pytest suite and share aggregate counts only |

| 2026-11-11 | Added `data/build_privacy_review_queue.py` to group flagged messages by normalised masked template; added four unit tests | Code and test files verified on GitHub; local queue generation and tests are still pending | Pull, run the grouped queue generator and execute the backend tests; inspect one representative per masked template and prioritise label conflicts/ambiguous cases |

| 2026-11-11 | Ran grouped privacy-review queue and backend tests locally | 5,971 source rows; 907 flagged; 705 unique masked templates; 202 occurrences grouped; 35 masked templates with multiple source labels. Backend pytest: 5 passed in 1.43s. The 35 template collisions are not necessarily the 34 exact-text label conflicts identified earlier | Pull and rerun the enhanced queue and pytest; then filter `has_exact_text_label_conflict=yes` and review only genuine exact-text conflicts locally |

| 2026-11-11 | Enhanced grouped privacy queue to distinguish exact-text label conflicts from different messages merged by masking; expanded unit tests to five cases | Code and tests committed; the earlier local suite was 5 passed before this refinement. Latest version still needs local execution | Pull, rerun the grouped queue, run pytest, then review only groups with `has_exact_text_label_conflict=yes` first |

| 2026-11-11 | Reran the enhanced grouped privacy queue and backend tests after adding exact-text conflict detection | Queue: 5,971 source rows, 907 flagged, 705 masked templates, 202 repeated occurrences grouped, 35 multi-label masked templates, 34 templates containing exact-text conflicts. Earlier raw-text audit: 34 exact conflict groups / 68 rows. Pytest: 6 passed in 1.14s | Preserve the 68 conflicting rows in quarantine; define conservative redaction and duplicate-safe data preparation before training |

| 2026-11-11 | Added local Mendeley preparation utility and seven unit tests | Script reads nested ZIP, maps source labels, quarantines exact-text conflicts, deduplicates same-label messages, masks regex candidates and compares metadata flags. Code/test files verified on GitHub; not yet run locally | Pull, run `python data\\prepare_mendeley_dataset.py` and backend pytest; inspect aggregate output only before deciding on a model split |

| 2026-11-11 | Refined local preparation utility to check source metadata mismatches across every duplicate occurrence and avoid selecting inconsistent metadata arbitrarily | Updated script committed; local execution and the new preparation tests are still pending | Pull latest changes, run the preparation utility, then run full pytest; share aggregate output only |

| 2026-11-11 | Ran local Mendeley preparation and full backend tests | 5,971 source rows; 34 conflicting groups / 68 rows quarantined; 99 same-label duplicate groups / 106 duplicate rows collapsed; 5,797 prepared records. Class counts: 4,834 legitimate, 528 scam, 435 spam. Source-flag mismatches: URL 58, EMAIL 9, PHONE 180; duplicate groups with inconsistent flags: 5, 2, 6 respectively. Pytest: 13 passed in 1.22s | Validate prepared CSV for schema, residual pattern matches, duplicate masked-text collisions and class counts; then design leakage-aware split. First baseline text-only; metadata deferred |

| 2026-11-11 | Added prepared-data validator and five tests | Preparation output previously verified: 5,797 records; classes 4,834/528/435; 68 conflict rows quarantined; backend suite 13 passed. New validator/test files committed but not yet run locally | Run `python data\\validate_prepared_dataset.py`, then full pytest; inspect masked-text collisions before designing the split; use text-only baseline initially |

| 2026-11-11 | Ran prepared-data validator and full backend tests locally | 5,797 records; IDs unique; no blank text/invalid labels/metadata values; 5,903 source occurrences represented; zero residual matches for current regex set; 5,722 unique masked texts; 37 repeated groups / 112 records; 1 cross-label masked-text collision. Pytest: 18 passed in 0.92s | Build deterministic stratified split by final masked text; quarantine cross-label masked-text collision and keep identical model inputs in one partition |

| 2026-11-11 | Added deterministic 70/15/15 stratified split utility and six tests | Groups on final masked text, collapses same-label repeated inputs, quarantines cross-label masked-text groups, uses fixed seed 42 and checks exact text/group separation. Code/tests committed; not yet run locally | Pull, run `python data\\create_mendeley_splits.py` and full pytest; share aggregate split counts only |

| 2026-11-11 | Generated the Mendeley 70/15/15 grouped split and ran the full test suite | 5,797 prepared inputs → 5,722 masked-text groups; 74 duplicate prepared rows collapsed; 2 rows in one cross-label masked group quarantined; 5,721 split rows. Train 4,004; validation 856; test 861. Integrity: no identical text/group crosses splits. Pytest: 24 passed in 1.16s | Install pinned ML requirements, run the fixed text-only TF-IDF + Logistic Regression script, and record validation/test metrics once; do not tune on test |

| 2026-11-11 | Added fixed TF-IDF + Logistic Regression baseline and seven unit tests; pinned scikit-learn 1.9.1 and joblib 1.6.0 | Local training completed; validation macro-F1 0.8682 and test macro-F1 0.8915; full backend suite: 31 passed in 4.54s. Test metrics are initial holdout results only, not for tuning | Use validation-only experiments for error analysis and threshold studies; preserve the initial test set for a later documented comparison |
| 2026-11-11 | Trained the first text-only TF-IDF + Logistic Regression baseline and reran the full backend test suite | Validation: accuracy 0.9638, balanced accuracy 0.8733, macro-F1 0.8682. Initial test holdout: accuracy 0.9675, balanced accuracy 0.8920, macro-F1 0.8915. Test per-class recall: legitimate 0.9904, scam 0.9130, spam 0.7727. Pytest: 31 passed in 4.54s. Model and metrics saved locally under Git-ignored `data/private/model_artifacts/` | Review validation errors and improve spam recall without tuning against the initial test set; obtain campaign-separated and language-diverse evaluation data |

| 2026-11-11 | Verified the validation error-analysis test suite locally | `python -m pytest -q` → 39 passed in 5.16s, including eight new error-analysis tests. Validation analysis is complete and an assistant-generated text-only suggestion sheet has been provided; human adjudication is pending. No message text is stored in GitHub | Refine label definitions and provenance tracking before preparing any revised labels or model experiment |


| 2026-11-12 | Verified all 57 backend tests locally and checked repository privacy hygiene | `python -m pytest -q` → **57 passed in 14.21s**. `git status --short` was empty; `git check-ignore` confirmed the prepared dataset, train split and model artifact are ignored. The blinded review queue generator itself has not yet been confirmed as run. | Generate the two local review-queue files and inspect the blind sheet before opening the separate key; keep all message-level artifacts private |

## 12 November 2026 — AI-led workflow and local message API

- Added an AI annotation policy with explicit silver-label provenance, abstention rules and safeguards against contaminating the frozen validation/test partitions.
- Added a local exporter for the 31-row AI review pilot. It keeps the original source label and official SOUL review fields unchanged; it does not read the separate source/model key.
- Added POST /v1/messages/analyze, which loads only the local TF-IDF + Logistic Regression artifact and returns a provisional text-only suggestion with uncalibrated scores and safe next-step guidance.
- Added tests for the detector, API endpoint, AI silver-label exporter and resumable batch annotator. The complete local backend suite passed **82 tests in 5.05s** on 12 November 2026.
- The AI silver-label pilot contains 7 legitimate, 14 spam, 3 scam and 7 needs_review rows. It is an error-selected sample and must not be used as an independent evaluation set.
- Next: smoke-test POST /v1/messages/analyze against the locally stored model artifact; then decide whether to configure an external AI provider for the opt-in full-dataset silver-label run.

- Added an optional resumable batch annotator for the full prepared dataset. It sends only record_id and text, requires an explicit external-processing flag, records provider/model provenance, converts low self-assessed confidence to needs_review and keeps resumable checkpoints local. No external annotation request has been run.


| 2026-11-12 | Pulled latest AI workflow and endpoint changes and reran the complete backend suite locally | **82 passed in 5.05s**. The earlier malformed CSV test fixture was corrected; the targeted batch-response-ID check is now included in the passing suite. No full-dataset provider calls have been made. | Smoke-test the message-analysis endpoint against the local model artifact; then choose and configure a privacy-appropriate AI provider only if external processing is explicitly approved |


## 12 November 2026 — First live detector smoke test and language guard

- The user successfully called the local `POST /v1/messages/analyze` endpoint against the saved TF-IDF + Logistic Regression artifact. Swagger returned **HTTP 200** and a provisional `scam` candidate for the OTP-threat example. The displayed top model score was 0.6420 and score margin 0.3801; these are uncalibrated model outputs, not fraud probabilities.
- Added a pre-classification script/lexical guard. Devanagari, mixed non-Latin text and a small list of Romanized-Hindi markers now cause the detector to abstain with `needs_review` instead of using the current model.
- Added an aggregate-only language-coverage audit. It prints script/lexical indicator counts only and never outputs message text or IDs.
- Added focused tests for English-like Latin text, Devanagari, Romanized Hinglish, mixed script and audit counts. These new language tests have not yet been run on the user's local environment; rerun the full suite after pulling.
- This is not Hindi/Hinglish model support. The guard is heuristic, and Latin text without a detected marker can still be a non-English language. Do not train or claim multilingual support until language coverage and suitable training/evaluation data are established.
- The user ran the aggregate language audit: 5,797 prepared messages; 5,785 Latin-script rows without selected Hinglish markers; 11 with Romanized-Hindi lexical signals; 1 mixed-script row; 0 non-Latin-only rows. These are heuristic indicators, not language ground truth.
- Next: use this coverage result to plan a sourced, privacy-reviewed Hindi/Hinglish corpus and a campaign-aware language evaluation set without changing the frozen baseline/test set.


| 2026-11-12 | Verified language-aware abstention and audited prepared dataset language/script indicators | **93 passed in 4.95s**. Aggregate audit: 5,797 rows; 5,785 Latin/no selected Romanized-Hindi markers; 11 Romanized-Hindi lexical-signal rows; 1 mixed-script row; 0 non-Latin-only rows. Audit prints counts only. These indicators are heuristic and do not prove language identity. | Build a separately sourced, privacy-reviewed multilingual dataset and evaluate English, Hindi and Hinglish separately; preserve the historical test split |


## 12 November 2026 — Multilingual source review and audit utility

- Reviewed new public candidates for Hindi/Hinglish and broader Indic-language SMS/call text.
- Added a source-by-source risk assessment for a 14-language synthetic scam/ham dataset, an 85,680-row mixed real/synthetic corpus, a 1,580-row AI-generated audited corpus, a Hindi IEEE DataPort dataset with licence still unverified, and the INDICA audio/text call-fraud benchmark.
- Added a multilingual data strategy and provenance-aware schema. The existing Mendeley three-class baseline, split and metrics remain frozen. Binary scam/ham and spam/ham sources must not be silently collapsed into SOUL's legitimate/spam/scam categories.
- Added an aggregate-only importer/auditor for the 14-language synthetic candidate. It preserves publisher source labels, language/script tags, original train/test partition, exact-text hashes and privacy-pattern flags. It does not train a model, create a new split or print message text.
- The previous local full suite passed **93 tests in 4.95s** before this new audit module was added. The 12 new audit tests are pending local verification.
- Next: pull the changes, run the full test suite, install the optional Hugging Face Datasets package, then run the candidate audit. Use its aggregate output to decide whether to create a separate multilingual binary development experiment; do not merge it into the current three-class model.


## 12 November 2026 — 14-language candidate audit results and safe preparation

- The user ran `data/audit_multilingual_candidate.py` successfully. It imported 14,000 synthetic rows: 7,000 ham and 7,000 scam, with 1,000 per each of 14 publisher language tags.
- Script profiles: 2,000 Latin-only, 1,352 Devanagari, 1,082 Bengali/Assamese, 681 Gujarati, 661 Gurmukhi, 525 Kannada, 525 Malayalam, 525 Telugu, 519 Arabic, 463 Tamil, 418 Odia and 5,249 mixed Latin/non-Latin.
- Exact normalized texts: 12,889 unique; 272 duplicate groups; 87 duplicate groups cross the publisher train/test partitions; no duplicate group has conflicting original labels.
- Broad privacy-pattern indicators: 4,356 rows with at least one candidate, including phone/long-number 2,231, URL/domain 2,199, 12-digit 756 and email/UPI 76. These counts are not confirmed personal-data findings; the source is labelled synthetic.
- Added a separate preparation utility to mask candidate values, regroup by final masked model text, quarantine any post-mask label conflict and create deterministic approximately 80/10/10 StratifiedGroupKFold partitions by language x source label.
- The new preparation utility does not train a model or alter the original Mendeley baseline/test split. Twelve new preparation tests are pending local verification.
- Next: pull, rerun the complete suite, run the local preparation utility, and inspect its aggregate split/quarantine/residual-pattern report before training a separate multilingual binary model.


## 12 November 2026 — Multilingual preparation test-fixture correction

- The first local test run after adding multilingual preparation returned 113 passed and 4 failed.
- All four failures came from the grouped-split test helper passing source-like rows directly into a function whose contract requires prepared rows containing record_id, group_id, model_text_sha256, language and source_label.
- Updated test fixtures to include deterministic group IDs and final-text hashes, matching the prepared-row schema.
- Improved split input validation so missing prepared fields produce an explicit ValueError, and the minimum-group check is evaluated before split construction.
- No model, real dataset, original Mendeley split or production detector logic was changed.
- Fix is committed; rerun the targeted preparation tests and full backend suite locally. Expected full suite: 117 tests.


## 12 November 2026 — Multilingual split audit and separate baseline implementation
- The local preparation utility completed successfully: 14,000 source rows became 11,365 prepared records; 2,635 repeated rows were collapsed; no post-mask conflicting-label group was quarantined; 0 configured residual privacy-pattern matches remained. Regex checks are not proof of anonymity.
- The grouped 80/10/10 partitions contain 9,091 train, 1,138 validation and 1,136 test rows. Exact masked text/group leakage check passed; the historical three-class Mendeley model/split was not modified.
- The user inspected language-label counts. Odia has 4 scam examples in test and Tamil has 5; these subgroup estimates must be marked low-support. Other languages have more test examples, but all results remain synthetic-data experiments.
- Added a separate character n-gram TF-IDF + Logistic Regression binary baseline. It uses message text only; language tags are used for subgroup reporting, not as model features. It preserves the source `ham` / `scam` task and writes separate local-only model/metrics artifacts.
- Added language-wise evaluation, per-class false-positive rates, support warnings and split/hash integrity checks, plus a dedicated test module and experiment documentation.
- The user has locally confirmed the full pre-baseline suite: **117 passed in 5.67s**. The new 15 baseline tests have not yet been run locally; expected suite total after pulling is **132 tests**.
- Next: pull, run the complete test suite, then run `python data/train_multilingual_baseline.py` from the repository root. Preserve the test set as a fixed initial holdout; do not tune against test results.


## 12 November 2026 — First multilingual binary baseline result and shortcut audit
- The user ran `data/train_multilingual_baseline.py` successfully. Training used 9,091 rows; validation 1,138; initial holdout test 1,136. The saved model uses 129,265 character n-gram features.
- Validation: accuracy **0.9991**, balanced accuracy **0.9990**, macro F1 **0.9991**. Initial test: accuracy **0.9991**, balanced accuracy **0.9990**, macro F1 **0.9991**. The test partition had one error. These are results on a synthetic binary dataset only—not real-world accuracy.
- Per-language results were near-perfect, with low support for Odia (4 scam test examples) and Tamil (5 scam test examples). Their subgroup scores are preliminary. The candidate is explicitly tagged synthetic; public examples show strong class contrasts such as direct OTP/PIN/payment demands versus ordinary reminders and safety advisories.
- These unusually high scores trigger a synthetic-template/shortcut investigation. Exact-text group separation does not eliminate paraphrased-template overlap or generator-specific label cues.
- Added `data/audit_multilingual_baseline.py`, a validation-only diagnostic that reads train and validation partitions plus the saved model, but does not read the test partition, retrain, tune or alter artifacts. It reports validation-to-training nearest character-TF-IDF similarity and the model's top alphabetic character n-gram coefficients without printing message text.
- Added 5 automated diagnostic tests. Previously 117 tests were locally verified; the 15 baseline tests and 5 diagnostic tests have not yet been locally verified. Expected full suite after pulling: **137 tests**.
- Next: pull, run the complete backend suite, then run `python data/audit_multilingual_baseline.py`. Interpret similarity and coefficient patterns as diagnostic clues, not proof of leakage. Keep this model separate from the existing three-class detector pending stronger evaluation on independently sourced, non-synthetic data.


## 12 November 2026 — Multilingual similarity diagnostic findings
- The user ran `data/audit_multilingual_baseline.py` successfully. It read 9,091 training and 1,138 validation rows; did not read the test partition, retrain the model or modify the model artifact. Exact group/hash overlap remained absent.
- Validation nearest-training character-TF-IDF similarity: mean **0.9062**, median **0.9512**, P90 **0.9743**, P95 **0.9788**. **74.2%** of validation rows had a nearest training similarity >=0.90; **50.8%** were >=0.95.
- The nearest training message had the same label for **99.91%** of validation rows. This strongly suggests close same-label synthetic wording/template neighbours, but it does not prove exact leakage or identify the generator's process.
- Strongest model character fragments included `url`, `num`, `number`, `upi` and `domain`. The local masking utility intentionally replaces candidate values with markers `[URL]`, `[DOMAIN]`, `[EMAIL_OR_UPI]`, `[PAN_LIKE]`, `[12_DIGIT_NUMBER]` and `[LONG_NUMBER]`. These marker strings may be predictive shortcuts if their prevalence differs by class.
- Added `data/audit_multilingual_mask_tokens.py` to measure placeholder prevalence by label in train and validation, with a per-language breakdown. It does not read the test partition, train a model or print complete messages.
- Added five tests for the placeholder audit. The last user-verified suite was 117 tests; 25 new baseline/diagnostic tests have not yet been locally verified. Expected full suite after pulling: **142 tests**.
- Next: pull, run the suite, then run `python data/audit_multilingual_mask_tokens.py`. Use the result to determine whether marker prevalence is class-associated. Keep the synthetic model experimental; the eventual validation standard should use campaign/template-separated, independently sourced data.


## 12 November 2026 — Redaction-marker prevalence and validation ablation
- The user ran `data/audit_multilingual_mask_tokens.py`. URL placeholder prevalence: train ham **0.0%**, scam **17.4%**; validation ham **0.0%**, scam **18.6%**. DOMAIN: train ham **0.0%**, scam **6.3%**; validation ham **0.0%**, scam **6.5%**. LONG_NUMBER: train ham **3.0%**, scam **12.1%**; validation ham **2.6%**, scam **11.5%**. Twelve-digit markers are similar in aggregate (train 1.3% vs 3.6%; validation 2.5% vs 2.6%). EMAIL_OR_UPI and PAN_LIKE markers are absent from both labels in both partitions.
- Marker prevalence patterns are consistent across train/validation, so the associations are not merely a one-partition fluctuation. URL/domain/long-number markers are potentially useful shortcuts for this synthetic source, but they appear in only a subset of scam rows and do not by themselves explain 99.91% validation performance.
- Added `data/ablate_multilingual_mask_markers.py`. It compares the existing saved baseline on original validation text with the same fixed model recipe retrained on training text after removing only the six explicit redaction placeholders, then evaluates the ablation on similarly stripped validation text. It does not read the initial holdout test, change or overwrite the original model, or save a second artifact.
- Added 7 tests for marker stripping, metric comparison, validation-only scope and protection of the original model object. The most recently user-verified full suite was 117 tests; 25 baseline/diagnostic tests and 7 ablation tests are pending local verification. Expected current suite after pull: **149 tests**.
- Next: pull, run full tests, then run `python data/ablate_multilingual_mask_markers.py`. Interpret changes as a validation-set ablation, not causal proof or a new independent performance estimate. Continue to keep the synthetic binary model separate from SOUL's live detector.


## 12 November 2026 — Placeholder ablation result and similarity-family audit
- The user ran `data/ablate_multilingual_mask_markers.py` successfully. Original vs placeholder-stripped validation metrics were identical: accuracy **0.9991**, balanced accuracy **0.9990**, macro F1 **0.9991**, weighted F1 **0.9991**. Per-language accuracy and scam recall were unchanged, including low-support Odia.
- Interpretation: explicit SOUL redaction placeholders do not measurably contribute to validation performance under this fixed recipe. This does not mean all preprocessing is neutral; masking may change context, and synthetic wording/template similarity remains a stronger concern.
- Added `data/audit_multilingual_template_families.py`: approximate character-TF-IDF top-5 neighbour graph over training + validation only, with connected-component summaries at cosine similarity thresholds 0.90, 0.95 and 0.98. It reports component sizes, cross-partition edges/components, mixed labels and mixed languages. It does not read the initial holdout test, train a classifier or alter any model artifact. The output is aggregate-only.
- Added seven unit tests for the graph, connected components, threshold validation and report scope.
- The last user-provided test-count confirmation remains the earlier **117 passed**; later added diagnostic tests have not all been locally confirmed in a user-provided output. After pulling all additions from the placeholder audit, ablation and template-family audit stages, run the full backend suite; the expected count is 156 if all 39 added tests are present.
- Next: pull, run full pytest, then run `python data/audit_multilingual_template_families.py`. Use these similarity clusters as candidate template families only—not verified campaigns. A truly independent evaluation still requires a new, separately sourced non-synthetic holdout.


### Implementation detail

Updated the candidate-family audit to use a bipartite top-five validation-to-training neighbour graph rather than an all-pairs graph over the combined corpus. This reduces the comparison workload and focuses directly on near-similar messages crossing the train/validation boundary.


## 12 November 2026 — Similarity-family-separated multilingual development experiment

- Added `data/create_multilingual_family_splits.py`: reads only the original multilingual train and validation partitions, uses the saved training-only character TF-IDF representation to form approximate top-K cosine-similarity components, then allocates whole components to a new 90/10 train/validation split at thresholds 0.95 or 0.98.
- Added `data/train_multilingual_family_baseline.py`: runs the same fixed binary character n-gram + Logistic Regression recipe on the new family-separated development split. It reports validation-only overall and language-wise metrics; it does not write another model, read a test partition or modify the live three-class detector.
- Added 15 tests in `backend/tests/test_multilingual_family_split.py` and a dedicated protocol note in `data/template_family_validation.md`.
- The original initial-holdout test partition is intentionally not read or changed by this experiment. The original validation rows have appeared in previous diagnostics, so the new family-separated validation is a development diagnostic, not an untouched independent final evaluation.
- These new scripts/tests have been committed but still require a local `git pull`, full pytest run and local execution. Do not mark the experiment complete until the user reports those results.


## 12 November 2026 — Synthetic family split results and next data-source audit

- User ran the new family-separated development experiments locally. At threshold 0.95: 9,206 train / 1,023 validation; validation accuracy 0.9990, balanced accuracy 0.9989. At threshold 0.98: same row counts; validation accuracy and balanced accuracy 1.0000. Original initial holdout test was not read or modified; neither experiment saved a model or changed the live detector.
- The threshold 0.95 validation partition has language slices without both classes (Assamese has no ham; Odia has no scam) and Tamil is low support. Those subgroup figures are incomplete and must not be interpreted as balanced performance. At threshold 0.98, Odia has only 7 scam examples and Tamil 5; subgroup metrics remain preliminary.
- Since high scores persisted after approximate family separation, cross-partition template similarity alone is not a sufficient explanation for the synthetic results. Strong label wording/source-generation regularities remain plausible. No real-world performance is established.
- Added data/audit_scamshield_candidate.py and 19 tests. First local audit completed: 85,680 rows; 24,312 source-positive records are General Spam / Telemarketing; 6,770 source-positive records have specific scam-intent categories; 175 masked-text duplicate groups cross publisher splits; 6 masked-text duplicate groups have conflicting binary labels; 6 of 7 source buckets have only one split_group ID; and 4 rows have residual regex-pattern matches after masking. Follow-up audit fields now include unverified record-ID prefix hints, a three-class taxonomy preview, intent-by-source counts and residual-pattern breakdowns. Latest changes need local pytest and rerun of audit. No training approved. It preserves source intent taxonomy and split_group metadata, masks likely identifiers, reports source/intent/duplicate/split/privacy statistics, and does not train or merge data.
- ScamShield's public card lists MIT metadata and source fields, but its displayed positive label taxonomy includes General Spam / Telemarketing. Source-specific upstream licence rights and label semantics remain unapproved. Local audit and new tests are pending.


## 12 November 2026 — Cross-source audit enhancement (committed; local run pending)

The ScamShield audit now adds:
- source × language × original binary-label counts;
- source × binary-label × intent counts;
- source-wise unverified record-ID prefix counts;
- exact and masked duplicate groups spanning distinct source_dataset values;
- cross-source duplicate groups where original is_scam values conflict.

This is necessary because publisher split_group is often only a source-level bucket. A real_ record ID prefix is not evidence that a message was personally received or independently verified. The dataset card declares both machine-generated and expert-annotated creators but does not document row-level source provenance or independent annotation procedure in sufficient detail. Do not treat the MIT dataset-card tag as per-upstream-source rights clearance.

Two additional tests cover cross-source duplicate detection. Expected full backend suite after pulling: 190 tests. Local result pending.


## 14 November 2026 — Safe message assessment increment (implementation committed; local verification pending)

Added a first safety-advisory increment to the existing text-only \`POST /v1/messages/analyze\` endpoint:
- Category-level keyword indicators for credential-request language, urgency/account threats, KYC/account update, URL presence, remote access/app-install wording and payment wording.
- A negation guard for common safety-warning phrases such as “Never share your OTP”.
- Curated official-source guidance retrieval from RBI, NPCI, DoT/Chakshu and the National Cyber Crime Reporting Portal / I4C.
- The response preserves the model candidate class; text indicators do not override the classifier.
- The 1930 guidance explicitly applies only if money was actually lost or an unauthorised transaction occurred.

New services: \`backend/app/services/message_signals.py\` and \`backend/app/services/safety_guidance.py\`. The message detector now adds \`risk_indicators\`, \`indicator_notice\`, \`official_guidance\` and \`guidance_retrieval_note\` to its existing response.

This is curated keyword-based retrieval, not a completed vector-search / LLM RAG pipeline. URL reputation checking, OCR/QR, incident correlation, financial-record analysis and Android end-to-end integration remain future work. The live endpoint still loads the historical Mendeley model; the ScamShield three-class research artifact remains separate. Scores are uncalibrated; every result still requires review. Local full-suite tests are pending. Fourteen tests have been added for the indicator, guidance and response integration modules. A synthetic-only PowerShell runner `backend/demo_safe_message_assessment.ps1` demonstrates three repeatable API cases.

Next acceptance checks:
1. Pull and run the full backend test suite.
2. Start FastAPI and verify \`/health\` plus \`POST /v1/messages/analyze\` in Swagger.
3. Test safe wording (“Never share your OTP”), suspicious synthetic KYC wording, URL presence and unsupported Devanagari/Hinglish abstention.
4. Confirm guidance cards show issuer, source URL, retrieval method and conditional 1930 text.
5. Do not present the keyword indicators as proof or the guidance catalogue as full RAG.


## 18 November 2026 — Standalone protective-warning abstention

A synthetic hard-negative demo showed that the live historical model could label “Never share your OTP” as `scam` even though the keyword negation rule correctly found no credential-request indicator. Added a narrow context safeguard: when a standalone protective credential warning is detected and no other configured risk indicator matched, the API returns `needs_review` rather than a user-facing model class. The raw model candidate remains visible in a debug field; it is not a calibrated probability. Mixed messages with additional configured risk indicators still follow the normal provisional path. This is a rule-based abstention, not a retrained classifier or proof of safety.

Acceptance checks after pull:
1. Run the complete backend test suite.
2. Confirm the protective-warning example returns `abstained_protective_warning_context`, `candidate_label=needs_review`, and a `protective_credential_warning` context flag.
3. Confirm suspicious KYC wording still returns provisional analysis with indicators and source-backed guidance.
4. Confirm unsupported Devanagari text still abstains through the language guard.
5. Inspect mixed warning + urgent KYC/link wording to ensure the protective-only rule does not suppress other configured risk indicators.

The safeguard remains heuristic and requires evaluation on a broader hard-negative set before stronger claims are made.


## 18 November 2026 — Synthetic message challenge benchmark and evaluator added

Added `data/synthetic/message_evaluation_v1.csv` with 72 constructed cases:
- 22 raw-model-eligible cases per class (legitimate, spam, scam);
- six standalone protective-credential warnings expected to become `needs_review`;
- six Devanagari/Romanized-Hindi cases expected to abstain before model prediction.

Added `data/evaluate_message_benchmark.py` to score raw `model_candidate_label`, final `candidate_label`, analysis statuses, language/protective abstentions, risk indicators and context flags separately. Reports are aggregate JSON and case-ID-only CSV under Git-ignored `data/private/evaluation/`. The evaluator does not train, edit model artifacts or read the original Mendeley test split. Eight new tests were added in `backend/tests/test_evaluate_message_benchmark.py`.

The user-reported 265-test result predates these evaluator tests. The next acceptance step is a fresh local `python -m pytest -q` followed by `python data/evaluate_message_benchmark.py`. Expected labels are constructed scenario annotations, not independent ground truth; synthetic metrics must not be presented as production accuracy or used alone to tune a model.


## 18 November 2026 — Independent risk evidence layer committed; local verification pending

Added `backend/app/services/risk_assessment.py` and integrated its result into the existing message-analysis response as a separate `risk_assessment` object. It does not override the ML label, raw model suggestion or model scores.

The conservative English-oriented rules identify combinations such as credential disclosure requests, remote access in a financial context, payment under authority/delivery/service pressure, family impersonation with transfer pressure, and upfront fees tied to a promised job or benefit. Urgent KYC with a URL is elevated. A URL, payment term, UPI mention, KYC reference or urgency word alone cannot produce a high-concern result.

The response uses non-probabilistic concern levels (`high`, `elevated`, `limited`, `no_strong_signal`, `needs_review`) with evidence codes and explanations. Unsupported-language and protective-warning cases remain `needs_review`. Absence of a rule match is explicitly not evidence of safety.

Added `backend/tests/test_risk_assessment.py` for known scam-shaped synthetic cases, benign lookalikes, low-specificity signals, unsupported-language abstention and message/URL non-echo. Added detector integration coverage proving the ML prediction remains unchanged even when the separate evidence layer reports high concern.

No model training, model artifact, Mendeley split, original test partition or benchmark-v1 labels were changed. The code and docs are committed, but no claim is made that the new tests have passed on the user's local machine. Next acceptance step: pull `main`, run the full backend suite, fix any failures, then inspect the new `risk_assessment` response using synthetic examples in Swagger.


## 29 November 2026 — UPI Intent–Action Mismatch Guard prototype

Added a small user-triggered endpoint at `POST /v1/upi/intent-check`. The user selects whether they are trying to receive money, make a payment or are unsure; the endpoint checks the supplied text for a conflicting action request such as UPI PIN entry or collect-request approval to receive a refund. QR-to-receive language produces an elevated advisory rather than the highest concern level.

This is a narrow decision-support feature, not a claim of a novel global fraud-detection algorithm. Existing products already provide broad pre-action scam checks. The intended distinction is to make the user's stated money-flow intent an explicit input and test it against the action requested in the message.

The endpoint does not inspect live UPI screens, verify QR destinations/payees/amounts, access bank systems, block payments or prove fraud. Added unit tests for PIN requests, collect requests, QR-to-receive instructions, expected payments, protective warnings and invalid inputs. Local test execution is pending.
