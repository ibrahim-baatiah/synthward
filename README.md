# synthward

[![CI](https://github.com/ibrahim-baatiah/synthward/actions/workflows/test-ci.yml/badge.svg)](https://github.com/ibrahim-baatiah/synthward/actions/workflows/test-ci.yml)

Governed healthcare lakehouse with ML and a GenAI agent, on synthetic patient data.

> **Status:** early work in progress. M0 (Python project setup and CI) is nearly done. M1 to M6 are planned, not built yet.

## The idea

I play a Forward Deployed Engineer. A fictional healthcare client hands over messy, sensitive patient records and wants AI on top of them. synthward is the full delivery: ingest the data, de-identify it, govern it, train a model on it, put an agent in front of it, then move it to the cloud with measured cost and performance.

"Ward" works both ways: a hospital ward, and to ward (guard) sensitive data.

All data is synthetic, generated with [Synthea](https://github.com/synthetichealth/synthea). No real patient data is ever used.

## Roadmap

| #   | Milestone                                                                               | What it proves                     | Status         |
| --- | --------------------------------------------------------------------------------------- | ---------------------------------- | -------------- |
| M0  | Python project foundations: uv, layout, pytest, linting, type checking, CI              | Python engineering                 | 🟡 In progress |
| M1  | Ingest Synthea into a local lakehouse with Python/PySpark pipelines                     | PySpark, SQL, data pipelines       | ⬜             |
| M2  | De-identify PHI before analysts see it, enforced by data contracts                      | Sensitive data handling            | ⬜             |
| M3  | Semantic layer (table/column docs, metrics) and access controls                         | Data foundation for agents         | ⬜             |
| M4  | Train, evaluate, deploy, and monitor a model tied to a business metric                  | ML infrastructure                  | ⬜             |
| M5  | GenAI agent that answers questions over governed data only, with evals                  | Generative AI agents               | ⬜             |
| M6  | Port to GCP and migrate a legacy Spark job, with a before/after cost and runtime report | Cloud migration, price-performance | ⬜             |

## Approach

- **Local first, cloud second.** Everything runs on a laptop (8 GB RAM) first, so I learn the engines before managed services hide them. Then it moves to Google Cloud (BigQuery, Managed Spark).
- **Verified at every step.** GitHub Actions runs pytest, ruff and pyright on every pull request and every push to `main`. Data contracts, which will check that the data is safe, are planned.

## Tech stack

**Now:** Python 3.13 · uv · pytest · ruff · pyright (strict) · GitHub Actions

**Planned:** PySpark · data contracts (pandera or Great Expectations, TBD) · scikit-learn / PyTorch · an LLM agent framework (TBD) · GCP (BigQuery, Managed Spark)

## Getting started

Requires [uv](https://docs.astral.sh/uv/).

```bash
git clone https://github.com/ibrahim-baatiah/synthward.git
cd synthward
uv sync
```

Run the checks:

```bash
uv run pytest          # tests
uv run ruff check .    # lint
uv run ruff format --check .
uv run pyright         # type check
```

## Project layout

```
.github/workflows/   # CI workflow
src/synthward/       # package code
tests/               # pytest tests
```

## Design decisions

<!-- TODO (me): write why I chose each one, in my own words. -->

- Synthea as the data source:
- Local first, then GCP:
- uv, ruff, pyright strict:
- pytest + data contracts in CI:

## Learning resources

- [DataTalksClub Data Engineering Zoomcamp](https://github.com/DataTalksClub/data-engineering-zoomcamp)
- _Learning Spark, 2nd ed._ (Damji et al.)
- _Hands-On Machine Learning with Scikit-Learn and PyTorch_ (Géron)
- Andrej Karpathy's _Neural Networks: Zero to Hero_
