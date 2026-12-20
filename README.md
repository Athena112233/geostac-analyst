# GeoSTAC Analyst

A geospatial LLM agent on Google Cloud. An analyst asks questions about satellite imagery in plain English. An ADK agent searches public STAC catalogs, calls a containerized tools service that runs change detection on Sentinel-2 imagery, and answers with the exact scene IDs it used.

**Status:** design done, build in progress (target: early January 2027).

**Scope:** public, unclassified data and public sites only. The agent is read-only.

## What this project demonstrates

- Agent built with the Agent Development Kit (ADK), deployed on Agent Runtime (Gemini Enterprise Agent Platform, formerly Vertex AI)
- STAC search and Cloud-Optimized GeoTIFF analysis in a Docker container on Cloud Run
- GitHub Actions CI/CD with keyless auth (Workload Identity Federation) and an agent eval gate
- Terraform for all infrastructure, Cloud Monitoring and Cloud Trace for observability

## Layout

| Folder | Purpose |
| --- | --- |
| `infra/` | Terraform |
| `tools_service/` | Geospatial tools (FastAPI, Docker) |
| `agent/` | ADK agent |
| `evals/` | Eval set and thresholds |
| `tests/` | Unit tests with recorded STAC fixtures |
| `docs/` | Design and write-ups |

Design: [`docs/design.pdf`](docs/design.pdf)

## Results

To be added: eval scores, latency, cost per analysis.
