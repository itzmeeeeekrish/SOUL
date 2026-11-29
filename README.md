# SOUL

**A privacy-first digital and financial safety intelligence assistant.**

SOUL is a proposed Android-first assistant intended to help people—especially elderly and less technically confident smartphone users—recognise suspicious digital activity, understand the evidence, and take safer next steps.

> **Project status: Milestone 2 — text-only message-analysis API and safety-advisory prototype**
>
> The live API uses the historical Mendeley three-class TF-IDF + Logistic Regression model. It adds a language/script guard, transparent message indicators, curated official-source guidance and a narrow protective-warning abstention. The separate 14-language and ScamShield experiments are not integrated. The latest user-reported local verification was **265 tests passed in 19.31s on 18 November 2026**, before the synthetic evaluation benchmark and evaluator tests in the current commit series; rerun pytest to verify those additions. A new 72-case constructed benchmark measures raw classifier output, final API decisions, signal matching and abstention separately. Its scenario labels are constructed annotations, not independently verified ground truth or real-world accuracy. Dataset source/privacy approval and independent campaign/source-held-out evaluation remain pending. Full RAG, Android, QR/OCR, incident correlation and financial-record analysis are not implemented.

## The problem

Digital fraud does not happen through one channel alone. People may encounter suspicious SMS messages, app notifications, links, QR codes, fake payment screenshots, impersonation attempts, or unexpected changes in their financial records.

Many tools inspect one item at a time. SOUL aims to combine:

1. **Proactive detection where Android makes the data available and the user has granted the required permission.**
2. **Individual risk analysis**, so one suspicious message or transaction can be investigated on its own.
3. **Contextual intelligence**, which can connect multiple events only when the available evidence supports a relationship.
4. **Clear and accessible guidance**, including simple Hindi/Hinglish explanations and verified safety instructions.
5. **Privacy and user control**, rather than unrestricted collection of personal data.

## What SOUL is intended to do

### 1. Communication risk detection

Analyse supported digital signals such as:

- Suspicious SMS or notification text.
- URLs and potentially phishing websites.
- QR-code destinations.
- User-provided screenshots or images through supported workflows.

Each item should be assessed independently first. A single suspicious item can be enough to create a case and trigger a warning.

### 2. Context and incident intelligence

An *incident* is simply a case SOUL is investigating. It may contain only one suspicious event or several related events.

When multiple events exist, SOUL may compare identifiers and context—such as a domain, sender, phone number, UPI ID, claimed organisation, or event timing—to determine whether there is evidence that they are connected.

A shared name or keyword alone is not proof of a connection. SOUL should show why it linked evidence and preserve uncertainty when the relationship is unclear.

### 3. Financial account integrity monitoring

SOUL is also intended to help users notice unexpected changes in financial records, such as:

- Unrecognised debits or credits.
- Unexpected changes in balances.
- Fixed-deposit closure or maturity discrepancies.
- Other unusual changes visible in records the user has authorised SOUL to process.

The initial prototype will use synthetic records and/or user-provided sample statements. Live bank or Account Aggregator integrations are future work and must use authorised, consent-based access. SOUL cannot inspect a bank's internal Core Banking System or prove employee misconduct from customer-side records.

### 4. Verified safety guidance with RAG

A Retrieval-Augmented Generation (RAG) component is planned to retrieve relevant information from traceable, trusted sources—such as official regulator, bank, telecom and cybersecurity guidance.

The detection engine decides what signals are suspicious. RAG supplies relevant knowledge and procedures; it does not independently prove that fraud occurred.

### 5. Voice-first, accessible assistance

The intended experience includes simple Hindi/Hinglish explanations, voice output, clear warnings, and optional trusted-family escalation with the user's consent.


## Consolidated master dataset

A local **SOUL Master Dataset v1** package has been assembled from the prepared derivative, original grouped baseline partitions, quarantine files and validation-review artifacts. The master contains 5,797 unique prepared records; the original baseline train/validation/test CSVs are included unchanged. It preserves source labels, provisional baseline labels, submitted SOUL review fields, assistant suggestions and split provenance separately.

The review fields cover only 31 selected validation errors (33 prepared rows due to duplicate masked-text grouping). The uploaded completion file's labels match assistant suggestions for all 31 IDs, so independent human ground truth is not established. These annotations must not be treated as a representative or independently verified relabelled dataset. The master package and message content remain local/private; no message-level records are committed to this repository.

## Dataset and first baseline

The repository contains the documented three-class schema, annotation guide, 24-row and 84-row synthetic development sets, and local-only scripts for auditing and preparing a Mendeley 2022 SMS candidate. The local prepared derivative contains 5,797 records before final masked-text grouping; 68 exact-text conflict rows are quarantined. The deterministic split contains 4,004 training, 856 validation and 861 test rows. The split is grouped by identical final masked text, not by near-duplicate campaign, so results will be exploratory only.

The raw third-party archive, prepared messages, split CSVs and model artefacts are kept under Git-ignored `data/raw/` and `data/private/`; they are not committed. The candidate's licence and source are documented in [data/source_review.md](data/source_review.md), but this does not itself approve redistribution or establish that the data is anonymous.

The first text-only TF-IDF + Logistic Regression implementation is in [data/train_text_baseline.py](data/train_text_baseline.py), with its fixed recipe, initial validation/test metrics and limitations in [data/model_baseline.md](data/model_baseline.md). The model and aggregate metrics are stored locally under Git-ignored `data/private/model_artifacts/`; they are not committed. At this historical baseline checkpoint, 57 tests had passed. The suite has since expanded; see [docs/ROADMAP.md](docs/ROADMAP.md) for the latest locally verified count. The queue-generation script status is tracked in the roadmap. The synthetic CSV validator remains available via `python data/validate_dataset.py`.

See [data/ai_annotation_policy.md](data/ai_annotation_policy.md), [data/dataset_schema.md](data/dataset_schema.md), [data/annotation_guide.md](data/annotation_guide.md), [data/ai_annotation_policy.md](data/ai_annotation_policy.md), [data/source_review.md](data/source_review.md), [data/split_strategy.md](data/split_strategy.md) and [data/model_baseline.md](data/model_baseline.md).

## Current backend starter

The first backend increment includes a FastAPI application, environment-based configuration, a GET /health endpoint, one automated test, pinned direct dependencies and a placeholder .env.example.

Follow [backend/README.md](backend/README.md) to recreate the local Python environment, start the API and run tests. The first local verification has passed; repeat these steps on a new setup.

## Proposed architecture

```mermaid
flowchart TD
    A["Supported Android events and authorised financial records"] --> B["Input processing and data minimisation"]
    B --> C["Communication Risk Engine"]
    B --> D["Financial Integrity Engine"]
    C --> E["Individual event assessment"]
    D --> E
    E --> F["Context and incident correlation (when evidence exists)"]
    F --> G["Verified knowledge retrieval (RAG)"]
    G --> H["Risk explanation and recommended next steps"]
    H --> I["Android interface, voice guidance and optional family alert"]
    J["Consent, privacy, access control and auditability"] -. governs .-> B
    J -. governs .-> F
    J -. governs .-> I
```

See [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md) for design details and implementation boundaries.

## Planned technology stack

The stack below is a **proposal**. Tools will be introduced only when the relevant milestone begins.

| Area | Planned technology | Intended role |
|---|---|---|
| Android | Kotlin, Android SDK, Jetpack Compose | Mobile application and supported device integrations |
| Backend | Python, FastAPI | API layer and orchestration |
| Classical ML | Scikit-learn | Baseline message classifier |
| NLP | Hugging Face Transformers | Multilingual text classification experiments |
| Image / QR | ML Kit and/or OpenCV | Supported OCR, image and QR processing |
| Correlation | NetworkX initially | Explainable entity and event relationships |
| Database | PostgreSQL | Incidents, evidence metadata and analysis results |
| RAG retrieval | PostgreSQL full-text search + pgvector | Keyword and vector retrieval over verified documents |
| Voice | Android Text-to-Speech; speech input evaluated separately | Accessible voice interaction |
| Testing | Pytest and Android tests | Automated checks and regression tests |

## Important scope and safety boundaries

SOUL is a defensive assistant, not a bank, antivirus replacement, law-enforcement system, or guarantee against fraud.

- Android does not provide unrestricted access to every other app's private content. Automatic monitoring must use supported APIs, user-granted permissions and applicable platform policies.
- User-initiated sharing or import is a fallback when automatic access is unavailable—not a reason to request excessive permissions.
- Bank statements, notifications and other customer-side records can reveal anomalies, but cannot expose all internal bank activity. SOUL must not claim to detect internal staff credential misuse without authorised bank-side evidence.
- A screenshot is not proof that a payment succeeded. The bank or payment provider's authorised record is the source of truth.
- A suspicious indicator is not proof of fraud. Risk explanations must communicate uncertainty and avoid unsupported accusations.
- Do not commit real personal messages, bank statements, account numbers, phone numbers, credentials, API keys or other sensitive information. Use synthetic or properly anonymised examples.
- No financial transaction, account change, or message is to be executed automatically by SOUL.

## Development roadmap

1. **Project foundation:** documentation, repository structure and development environment.
2. **Backend foundation:** FastAPI application, configuration, health endpoint and tests.
3. **Data and baseline detection:** curated/synthetic examples, preprocessing and a baseline classifier.
4. **Evidence processing:** supported URL, QR and image workflows.
5. **Incident intelligence:** entity extraction, explainable correlation and case history.
6. **Financial integrity prototype:** synthetic statement and FD-record analysis.
7. **RAG:** verified document ingestion, retrieval, citations and abstention.
8. **Android integration:** user interface, supported monitoring, voice guidance and permissions.
9. **Evaluation:** compare baselines, measure false positives, test privacy and usability, and document limitations.

Track detailed work in [docs/ROADMAP.md](docs/ROADMAP.md).

## Current repository structure

```text
SOUL/
├── README.md
├── .env.example
├── backend/
│   ├── app/
│   │   └── services/
│   └── tests/
├── data/
│   ├── synthetic/
│   ├── prepare_* / audit_* / train_* scripts
│   └── evaluation and dataset protocols
└── docs/
    ├── ARCHITECTURE.md
    ├── ROADMAP.md
    ├── LEARNING_NOTES.md
    └── SAFE_MESSAGE_ASSESSMENT.md

Local raw data, prepared messages, model artifacts and evaluation outputs
are stored below Git-ignored data/raw/ and data/private/.
```

Folders for implementation will be added as their milestones begin.

## Learning and contribution approach

This is also a learning project. Each module should include:

- A simple explanation of the problem and design.
- Small, understandable implementation steps.
- Tests or a reproducible manual test.
- Notes on limitations and security.
- Short Hinglish revision notes and likely viva questions.

See [docs/LEARNING_NOTES.md](docs/LEARNING_NOTES.md).

## Disclaimer

SOUL is an educational project and prototype under development. It must not be relied on as the sole basis for financial or security decisions. Users should verify suspicious activity directly through official bank, telecom or government channels.


## Separate multilingual development experiment
A separate binary multilingual pilot is prepared from the synthetic 14-language scam/ham candidate. Its local grouped split contains 9,091 train, 1,138 validation and 1,136 test rows with exact masked-text/group separation. The pilot keeps the source `ham` / `scam` labels and does not modify the existing three-class Mendeley baseline.

The separate [multilingual baseline](data/multilingual_model_baseline.md) uses character n-gram TF-IDF + Logistic Regression, text-only model input and language-wise evaluation. Language metadata is not a model feature. Current test support is low for Odia (4 scam) and Tamil (5 scam), so those subgroup metrics must be labelled preliminary. The candidate is synthetic; its results cannot be presented as real-world fraud-detection accuracy.

Run it only after the backend tests pass:

    cd backend
    python -m pytest -q
    cd ..
    python data/train_multilingual_baseline.py

Model and metrics remain local under the Git-ignored `data/private/model_artifacts/` directory. The test partition is for the initial fixed-recipe evaluation only and must not be used for tuning.


### First multilingual experiment result
The first fixed-recipe run returned 99.91% accuracy on validation and 99.91% on the initial synthetic holdout (1,136 rows). Treat these as synthetic benchmark results, not real-world fraud-detection accuracy. Strong scores may reflect generated-template similarity or label-specific wording. Odia and Tamil scam test supports are especially small (4 and 5 examples respectively).

Before considering any integration, run the validation-only shortcut diagnostic:

    python data/audit_multilingual_baseline.py

It checks nearest training-message similarity and top character n-gram cues without reading the test partition or changing the trained model. The model remains an isolated binary experiment.


### Multilingual model shortcut investigation
A validation-only nearest-neighbour diagnostic found mean maximum training similarity 0.9062 and median 0.9512; 50.8% of validation messages had a nearest training message with similarity >=0.95, with 99.91% nearest-label agreement. Exact group/hash overlap was not found. This suggests close synthetic template/paraphrase families may explain part of the near-perfect score, but it does not prove data leakage.

The strongest model fragments also include terms present in SOUL's privacy-redaction placeholders (`URL`, `DOMAIN`, `EMAIL_OR_UPI`, numeric markers). A train/validation-only audit checks whether placeholder prevalence differs by label:

    python data/audit_multilingual_mask_tokens.py

The synthetic model remains experimental and is not integrated into the live detector.


### Redaction marker audit and ablation
A train/validation audit found URL placeholders in 0% of ham versus 17.4% of scam training messages, and DOMAIN placeholders in 0% versus 6.3%; LONG_NUMBER markers occurred in 3.0% versus 12.1%. The same pattern appears in validation. These markers may contribute shortcuts, but they appear in only a subset of scam records.

The controlled validation-only ablation removes the six SOUL privacy placeholders from train/validation text, retrains the same fixed recipe on train only, and compares validation metrics with the original saved model:

    python data/ablate_multilingual_mask_markers.py

It never reads the already-used initial test partition and does not overwrite the original model.


### Placeholder ablation result
Removing all six explicit SOUL masking placeholders from the training/validation texts and retraining the same model recipe produced no change in validation metrics. The placeholders therefore do not measurably explain the 99.91% score by themselves. High train/validation nearest-neighbour similarity remains a concern.

An approximate top-five character-TF-IDF template-family audit is available:

    python data/audit_multilingual_template_families.py

It reads train and validation only, not the initial holdout test, and reports aggregate similarity-connected components at cosine thresholds 0.90, 0.95 and 0.98.


### Multilingual data research

A separate audit utility for the ScamShield multilingual candidate has been added at data/audit_scamshield_candidate.py, with 15 tests. It also measures split_group cardinality by source to help distinguish source-level grouping from campaign-level grouping. It preserves source labels, scam-intent taxonomy, source dataset and source split-group metadata; masks likely identifiers; and reports aggregate data-quality and split-integrity statistics. No ScamShield data is approved for training yet. Its dataset card declares MIT, but upstream rights require source-by-source verification and the positive class includes General Spam / Telemarketing in displayed rows.


### Safe message assessment and official guidance retrieval

The text-only \`POST /v1/messages/analyze\` endpoint now includes category-level keyword indicators and curated official safety guidance cards. Indicators include credential-request language, urgency/threat wording, KYC/account-update wording, URL presence, UPI context, remote-access wording and payment wording. The service does not echo matched message fragments, does not check URL reputation, and does not change the ML model's class prediction.

The guidance catalogue paraphrases public information from RBI, NPCI, DoT / Chakshu and the National Cyber Crime Reporting Portal / I4C. Retrieval currently uses transparent keyword rules; it is **not yet full vector-search or LLM-based RAG**. The endpoint remains provisional, uses the historical Mendeley model artifact, and requires human review. The separate ScamShield three-class research model is not connected to the live endpoint.

See [Safe Message Assessment](docs/SAFE_MESSAGE_ASSESSMENT.md) for the exact source list, limitations and demo steps. Local full-suite test verification after this increment is pending.


## Synthetic message-pipeline evaluation

A fixed, version-controlled challenge set is available at [data/synthetic/message_evaluation_v1.csv](data/synthetic/message_evaluation_v1.csv). It contains 72 constructed cases: 22 per raw-model class (legitimate, spam and scam), six protective-warning hard negatives, and six Hindi/Hinglish language-guard cases. Benign KYC, payment, URL and promotional examples are included deliberately so that the presence of a keyword is not treated as proof of fraud.

With the project virtual environment active, run from the repository root:

```powershell
python data\evaluate_message_benchmark.py
```

The evaluator reports raw-model classification separately from the final API label, status/abstention behaviour, text-indicator matching and context-flag matching. It writes an aggregate JSON report and a case-level CSV without message text under Git-ignored `data/private/evaluation/`. It does not train a model, read or alter the frozen Mendeley test partition, or change model artifacts.

The benchmark is a constructed synthetic regression set. Expected labels and signal tags are scenario-defined annotations, not independently verified ground truth. Its metrics must not be presented as real-world detection accuracy or used alone to tune a model. Run the complete backend suite after pulling to verify the evaluator tests.


### Independent risk evidence layer

The message-analysis API now includes a separate rule-based `risk_assessment` alongside the existing ML suggestion. It reports concern levels and category-level evidence combinations such as credential disclosure, remote access with financial context, impersonation-linked payment pressure and upfront-fee requests.

The independent assessment does not overwrite the ML label. Low-specificity signals such as a URL, payment term, KYC mention or urgency alone do not create a high-concern result. Rules are English-oriented and provisional; they do not prove fraud, verify a sender or inspect a URL. Unsupported-language and protective-warning cases remain `needs_review`.

Implementation and safety boundaries are documented in [docs/SAFE_MESSAGE_ASSESSMENT.md](docs/SAFE_MESSAGE_ASSESSMENT.md). The new tests are committed but still require local verification with `python -m pytest -q` from `backend/`.


## UPI Intent–Action Mismatch Guard (new prototype)

The API includes a narrow, advisory endpoint:

    POST /v1/upi/intent-check

It asks the user to state their intended action (`receive_money`, `make_payment`, or `not_sure`) and compares that intent with payment actions requested in the supplied text. For example, a message claiming that a refund will be received but asking the user to enter a UPI PIN or approve a collect request is flagged as an intent/action mismatch.

This feature is user-triggered and text-only. It does not read a live UPI screen, inspect a QR code, verify the payee or amount, access bank data, block a payment, or prove fraud. A QR-related mismatch is given a lower advisory level than a request to authorise a payment. A matching intent is not a safety guarantee.

Example request:

```json
{
  "message": "To receive your refund, enter your UPI PIN immediately.",
  "user_intent": "receive_money"
}
```

Allowed `user_intent` values: `receive_money`, `make_payment`, `not_sure`.

The response includes an assessment, concern level, detected action codes, explanation, safe next step, limitations and official source links. This is a focused prototype of an intent-versus-request consistency check; it is not claimed to be globally unique or a replacement for existing scam-protection services.
