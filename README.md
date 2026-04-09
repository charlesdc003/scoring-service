# Ticket Scoring Service

![CI](https://github.com/charlesdc003/scoring-service/actions/workflows/ci.yml/badge.svg)

A FastAPI microservice that scores support tickets by priority using customer tier and keyword analysis.

## Stack
- FastAPI + Pydantic v2
- pytest
- GitHub Actions CI

## Run locally
```bash
uv sync
uv run uvicorn main:app --reload
```