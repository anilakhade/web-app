# Trading Strategy Builder (Zerodha + Django + React)

## Purpose

This project is a system-level trading application designed to:

- Build option strategies (multi-leg)
- Calculate basket margin (Zerodha API)
- Track real-time MTM (later phase)
- Persist and manage strategies

This is not a demo app — it is being built as a production-style trading system.

---

## System Overview

Frontend (React)
        ↓
API Layer (Django DRF)
        ↓
Service Layer (Business Logic)
        ↓
External Systems
    ├── Zerodha (KiteConnect)
    └── Supabase (DB)

---

## Core Design Principles

### 1. Service-Oriented Backend

One feature = One service class = One file

- No business logic in views
- Services are the single source of truth for logic

---

### 2. Clear Separation of Concerns

Layer        Responsibility
----------------------------------
React        UI + state
API (DRF)    HTTP handling only
Services     Business logic
Core         Infra (logging, config, files)

---

### 3. Deterministic Flow

Request → API → Service → Response

No hidden side-effects. No implicit logic.

---

## Project Structure

web-app/

backend/
  app/                  # Django config
    settings.py
    urls.py
    __init__.py         # logging + startup hooks

  api/                  # DRF endpoints
    views.py
    urls.py

  services/             # CORE LOGIC
    zerodha_auth_service.py
    instrument_service.py
    supabase_service.py

  core/                 # Infra + storage
    logging_config.py
    token_store.json
    instruments.csv

  manage.py

frontend/
  src/
    App.tsx
  package.json

.env
README.md
scripts/

---

## Existing Features

### Zerodha Authentication

- Login via KiteConnect
- Manual request_token flow
- Access token persisted locally

File:
services/zerodha_auth_service.py

---

### Session Persistence

- Token stored in:
backend/core/token_store.json

- Auto-loaded on backend startup
- No re-login required during same day

---

### Supabase Connection

- Initialized after Zerodha login
- Acts as future persistence layer

File:
services/supabase_service.py

---

### Instrument Master Cache

- Pulled from Zerodha once
- Stored locally:
backend/core/instruments.csv

- Loaded into memory (dict)
- Provides:
  - fast lookup
  - search

File:
services/instrument_service.py

---

## Runtime Behavior

### Backend Startup

1. Logging initialized
2. InstrumentService loads:
    - fetch (if first run)
    - else load from file

---

### Zerodha Flow

Login →
Request token →
Generate access token →
Store locally →
Auto-load on restart

---

### Supabase Flow

Zerodha login success →
Supabase client initialized

---

## Environment Variables

Create `.env` in root:

ZERODHA_API_KEY=...
ZERODHA_API_SECRET=...

SUPABASE_URL=...
SUPABASE_KEY=...

---

## Setup Instructions

### Backend

cd backend
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python manage.py runserver

---

### Frontend

cd frontend
npm install
npm run dev

---

### Access

Frontend: http://localhost:5173
Backend:  http://127.0.0.1:8000

---

## Important Files (Read First)

1. services/instrument_service.py
2. services/zerodha_auth_service.py
3. api/views.py
4. frontend/src/App.tsx

---

## Development Rules (STRICT)

1. No logic inside API views
2. Always create new service for new feature
3. Do not mix responsibilities
4. Every service must log key actions
5. Prefer explicit flows over magic

---

## Current Limitations

- No strategy storage yet
- No margin calculation yet
- No real-time data yet
- Supabase not used for core logic yet

---

## Roadmap

### Phase 1

- Instrument search (API + UI)
- Strategy builder (multi-leg)
- Basket margin calculation

---

### Phase 2

- Persist strategies (Supabase)
- Load on refresh
- Basic error handling

---

### Phase 3

- Real-time MTM (WebSocket)
- Advanced UI
- Multi-user support

---

## Mental Model

This system is:

Trading Engine + Visualization Layer

NOT a simple CRUD app

---

## Final Note

If you extend this project:

- Respect service boundaries
- Do not shortcut architecture
- Keep system deterministic

This codebase is designed to evolve into a serious trading system.
