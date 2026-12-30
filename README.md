# IEEE-CIS Fraud Risk Intelligence

<img src="docs/assets/nexusena-official-midnight.svg" alt="NEXUSENA identity" width="180" align="right">

End-to-end fraud-risk analytics on the [IEEE-CIS Fraud Detection dataset](https://www.kaggle.com/c/ieee-fraud-detection): a DuckDB → BigQuery/dbt → LightGBM pipeline feeding an interactive FastAPI dashboard.

[![Python CI](https://github.com/senanurcetin/ieee-fraud-detection-analytics/actions/workflows/ci.yml/badge.svg)](https://github.com/senanurcetin/ieee-fraud-detection-analytics/actions/workflows/ci.yml)
[![Docker smoke](https://github.com/senanurcetin/ieee-fraud-detection-analytics/actions/workflows/container-smoke.yml/badge.svg)](https://github.com/senanurcetin/ieee-fraud-detection-analytics/actions/workflows/container-smoke.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)

**Key results** (historical evaluation; see [Limitations](#limitations)):

- **ROC-AUC 0.9134** and **average precision 0.5354** on a chronological (time-ordered) validation split of **590,540** training transactions (3.50% fraud).
- The **top 5% score band** reaches **40.13% precision** and **58.32% fraud recall**.
- **38 dbt models** with reconciliation and governance tests; all **27** dashboard reporting groups reconciled against BigQuery source reads.
- **Nine** BI-style dashboard pages served by FastAPI, with a containerized offline demo and a Vercel deployment.

[**Explore the published dashboard**](https://fraud-project-web.vercel.app) · [**Read the documentation**](docs/README.md) · [**Kaggle notebooks**](notebooks/README.md) · [**View release evidence and blockers**](docs/RELEASE_STATUS.md)

**[Case study](https://senanur-cetin.vercel.app/projects/fraud-risk-intelligence)** by [Senanur Çetin](https://senanur-cetin.vercel.app/): how the model was validated and what the scores mean.

![NEXUSENA Risk Intelligence executive overview in the official dark theme](docs/assets/nexusena_fraud_desktop_20261230.jpg)

*Chromium capture of the Executive Fraud Overview from a local build on 30 December 2026 at 1600 × 1250 ([public dashboard](https://fraud-project-web.vercel.app/)). The dashboard displays the 10 September historical IEEE-CIS snapshot.*

[Mobile capture, 390 × 844](docs/assets/nexusena_fraud_mobile_20261230.jpg) · [Capture provenance](docs/assets/screenshot_provenance_20261230.json) · [Archived October provenance](docs/assets/native_browser_provenance_20261022.json) (its images carry the former NEXUS name and remain in Git history)

## Quick start — no cloud account required

From the repository root, with Python 3.11 and Docker Compose:

```bash
docker compose build
docker compose up -d
python -m scripts.verify_snapshot_release --base-url http://127.0.0.1:8000
# Open http://127.0.0.1:8000/
docker compose down
```

This demo loads **historical snapshots only**. A `PASS_HISTORICAL_OFFLINE_DEMO` confirms local presentation contract integrity, **not** freshness, BigQuery reconciliation or model recalibration. [Docker runbook](docs/F08_LOCAL_RELEASE.md).

Alternatively, start the web server in a local Python 3.11 environment:

```bash
python -m venv .venv
# Activate .venv for your shell
python -m pip install -r webapp/requirements.txt
python -m uvicorn webapp.main:app --host 127.0.0.1 --port 8000
```

## Limitations

**An evidence-first, historical fraud analytics project** combining data engineering, time-aware machine-learning evaluation and an interactive NEXUSENA dashboard. Built on the [IEEE-CIS Fraud Detection dataset](https://www.kaggle.com/c/ieee-fraud-detection); no competition data is redistributed here.

**Project status (22 October 2026): Active noncommercial research portfolio; historical validation completed.**
The [completed validation report](docs/research/COMPLETED_VALIDATION_2026-10-21.md) records all 27 BigQuery public groups reconciled and a full-source, three-window LightGBM500 calibration study. [Explore the separate model research page](https://fraud-project-web.vercel.app/research). The historical dashboard model remains explicitly uncalibrated; new calibrated probabilities belong to a separate version. Playwright remains disabled. See [release evidence and scope](docs/RELEASE_STATUS.md).

**Important boundaries:** IEEE-CIS has masked transaction and identity features; `TransactionDT` is relative elapsed time, not a real calendar timestamp. The current `predicted_fraud_probability` field is an **uncalibrated ranking score**, not a verified customer-specific fraud probability. Global feature-importance summaries are distinct from locally generated TreeSHAP evidence. No real-time payment monitoring, card blocking, customer identification or fully validated production model is provided.

## What this project demonstrates

- **Analytics engineering:** DuckDB preparation; BigQuery raw, staging, intermediate, mart and reporting datasets; 38 dbt models with reconciliation and governance tests.
- **Risk modeling:** LightGBM ranking, chronological holdout, class-imbalance-aware evaluation and cost/capacity-sensitive threshold analysis.
- **Product analytics:** Nine BI-style pages, filter-linked visuals, masked-proxy drill-through, explainability summaries and a read-only historical analyst review.
- **Delivery engineering:** FastAPI, containerized offline demo, Vercel, Python CI, real-browser acceptance and separately gated public release attestation.

## Historical dataset and evaluation

| Historical evidence | Value |
|---|---:|
| Train transactions | 590,540 |
| Fraud-labeled train transactions | 20,663 |
| Baseline fraud rate | 3.50% |
| Chronological validation ROC-AUC | 0.9134 |
| Chronological validation average precision | 0.5354 |
| Top 5% score band: precision / fraud recall | 40.13% / 58.32% |

The reported evaluation is based on a **time-ordered holdout**, not random validation. [Methodology and limitations](docs/ieee_cis_dataset_methodology.md) · [Model validation evidence](docs/model_validation_evidence.md) · [Modeling decisions](docs/modeling_decisions.md).


## Architecture

```mermaid
flowchart LR
    A["IEEE-CIS CSV files (not in Git)"] --> B["Python / DuckDB"]
    B --> C["LightGBM & offline evidence"]
    B --> D["BigQuery (authorized, optional)"]
    D --> E["dbt staging → intermediate → marts"]
    C --> E
    E --> F["24 physical reporting tables"]
    F --> G["27 dashboard reporting groups"]
    G --> H["Historical JSON snapshots"]
    H --> I["FastAPI · NEXUSENA dashboard"]
    I --> J["Docker / Vercel"]
```

The **public dashboard reads committed historical JSON snapshots** by default; it does not query BigQuery to serve every request. The latest committed snapshot was built **10 September 2026**. All 27 public report groups were reconciled against authorized source reads on 21 October, including explicit floating-aggregation tolerance for one group. This dated audit does not refresh the snapshot or establish a live feed. See [architecture](docs/architecture.md), [lineage](docs/bigquery_dbt_lineage.md) and [source evidence](docs/BIGQUERY_SOURCE_VERIFICATION_2026-10-15.md).

## Reproduce the analytical pipeline (data access required)

The raw IEEE-CIS files are **not** tracked. Obtain them through Kaggle under the competition's terms and place them under `data/raw/kaggle_ieee_fraud/`. After installing `requirements.txt` and `requirements-dev.txt`:

```bash
python src/prepare_raw_and_ml.py
dbt deps --project-dir .
dbt build --project-dir . --profiles-dir config/dbt --profile ieee_fraud_detection --target dev
```

The local `dev` profile uses DuckDB. BigQuery production models, table uploads and billed queries require **separate authorized credentials, budget checks and release approval**. They are not part of routine CI. [Environment setup](docs/environment_setup.md) · [BigQuery source audit](docs/BIGQUERY_BOUNDED_SOURCE_PARITY.md).

## Validation and delivery

```bash
python -m pip install -r requirements.txt -r requirements-dev.txt
ruff check .
pytest
python -m compileall webapp
dbt deps --project-dir .
dbt parse --project-dir . --profiles-dir config/dbt --profile ieee_fraud_detection --target dev
```

A native Chromium CDP tool covers desktop/mobile dashboard, Studio and research rendering, nine-page navigation, themes and Studio tabs. The earlier Playwright workflow stays disabled. GitHub Actions covers the Docker/HTTP snapshot smoke test. The **public-production** test checks the exact deployed SHA and HTTPS responses and must not be confused with local test success.

| Release gate | Scope |
|---|---|
| [CI](.github/workflows/ci.yml) | Python, Ruff, Pytest, dependency auditing, dbt parse; data build only with authorized credentials |
| [Native browser acceptance](scripts/capture_browser_evidence_cdp.py) | Real Chromium desktop/mobile; optional local capture, no Playwright |
| [Container smoke](.github/workflows/container-smoke.yml) | Docker Compose boot and historical HTTP contract |
| [Public release attestation](.github/workflows/public-release-smoke.yml) | Exact Vercel commit SHA, source disclosure and public HTTPS routes |

Historical [source reconciliation](webapp/research/source-parity.json) and [versioned calibration evidence](webapp/research/published-model-calibration.json) are complete for the recorded runs. Prospective customer validation, live payment decisions and untested browser engines are outside the current noncommercial release scope. Green code checks do not imply those capabilities.

## GPU acceleration with RAPIDS (November 2026)

[`scripts/benchmark_rapids_gpu.py`](scripts/benchmark_rapids_gpu.py) runs one feature and model recipe twice, once on pandas with XGBoost on CPU and once on RAPIDS cuDF with XGBoost on CUDA. Because cuDF follows the pandas API, both runs use the same code. The recipe is: CSV read, identity join, the pipeline's 0.95 V-column missingness filter, categorical encoding, group-by aggregates, and XGBoost (200 trees) on the pipeline's time-ordered 80/20 split. All 590,540 training transactions and 434 features are used. Raw results: [GPU](docs/research/evidence/rapids_benchmark_gpu.json) · [CPU](docs/research/evidence/rapids_benchmark_cpu_windows.json).

| Step (seconds) | GPU: cuDF + XGBoost CUDA | CPU: pandas + XGBoost, 16 threads |
|---|---|---|
| CSV read | 4.72 – 10.64 | 16.677 – 30.27 |
| Rest of the data preparation | 13.483 – 23.056 | 4.584 – 5.661 |
| XGBoost fit | 26.143 – 28.602 | 131.522 – 235.392 |
| **Total** | **45.357 – 64.222** | **168.874 – 258.751** |
| Validation ROC-AUC / average precision | 0.9158 / 0.5581 | 0.9147 / 0.5553 |

Each cell is the range over a cold and a warm run in the same process. The first GPU run includes one-time kernel compilation.

What this shows:
- Model training is where the GPU pays off: 4.6–9× faster here.
- CSV parsing is about 3.5× faster on the GPU when warm.
- The smaller steps (filters, join, encoding, group-bys) are faster on the CPU at this size (590k rows). Each GPU operation has a fixed cost, so overall data preparation takes about the same time on both engines.
- Model quality is the same; ROC-AUC differs by 0.001.

Limits:
- Measured on one laptop: Intel i7-11800H (16 logical cores) and an NVIDIA RTX 3060 Laptop GPU (6 GB).
- The GPU ran in WSL2 with Python 3.12, cuDF 26.10 and XGBoost 3.4.1. The CPU ran natively on Windows with Python 3.11, pandas 3.1.1 and XGBoost 3.2.0, because XGBoost 3.4.1 needs Python 3.12.
- The CPU fit time varies with laptop thermals (132–235 s).
- A CPU run inside WSL2 was discarded: WSL there is capped at 4 GB RAM and 4 cores, and it started swapping.
- This XGBoost recipe is a speed benchmark. It is not the published LightGBM model, and its AUC is not that model's AUC.

```bash
# Linux or WSL2 with an NVIDIA GPU; data: train_transaction.csv and train_identity.csv from Kaggle
pip install --extra-index-url=https://pypi.nvidia.com "cudf-cu13" pandas pyarrow xgboost scikit-learn
python scripts/benchmark_rapids_gpu.py --data <dir> --engine cudf   --n-estimators 200 --out results/gpu.json
python scripts/benchmark_rapids_gpu.py --data <dir> --engine pandas --n-estimators 200 --out results/cpu.json
```

## Project map

```text
config/dbt/        dbt connection profiles (no secrets)
models/            staging → intermediate → marts → reporting SQL
src/               ingestion, modeling, SHAP and drift utilities
scripts/           reproducible audits, benchmarks and local release checks
webapp/            FastAPI, static dashboard and historical JSON snapshots
tests/             Python, browser and dbt reconciliation tests
docs/              technical reference, methodology and dated evidence
infra/bigquery/    optional Terraform dataset definitions
notebooks/         controlled analytical research notebook
```

**Documentation starts at [docs/README.md](docs/README.md).** [Development scope and roadmap](docs/DEVELOPMENT_PLAN.md). Contribution workflow: [CONTRIBUTING.md](CONTRIBUTING.md). Search and social previews: [SEO and social preview guide](docs/SEO_AND_SOCIAL_PREVIEW_GUIDE.md). Security reporting and credential policy: [SECURITY.md](SECURITY.md).

## License

Source code is released under the [MIT License](LICENSE). The IEEE-CIS dataset is subject to its original competition terms and is not included in this repository.
