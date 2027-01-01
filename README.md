# Trinetra 2.0

An analyst workbench for dark-web threat intelligence, planned for Smart India Hackathon problem statement SIH26151. The goal is to turn scattered observations into an evidence-linked graph of handles, PGP keys, wallets and infrastructure that an investigator can inspect.

**Status: early scaffold.** The API and dashboard structure are in place. Automated collection, correlation and stylometry are described in the design documents but are not built yet.

## What is here

- `backend/`: FastAPI service with routes for cases, sources, observations, entities and candidate links
- `frontend/`: React, TypeScript and Tailwind dashboard
- `SIH26151_*.docx`: requirements, architecture, data strategy and implementation plan

## Setup

Copy `backend/.env.example` to `backend/.env` and set your own `SECRET_KEY`. The default values are for local development only.
