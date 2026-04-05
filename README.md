# Trading Strategy Builder (Zerodha + Django + React)

## Overview

This project is a full-stack trading system designed to build and analyze option strategies.

Core features (in progress):
- Zerodha login (KiteConnect)
- Persistent session (access_token)
- Instrument master caching
- Supabase integration
- React frontend

---

## Architecture

Frontend:
- React (Vite + TypeScript)

Backend:
- Django + DRF
- Service-based architecture

---

## Flow

React → API → Service Layer → Zerodha / Supabase → Response

---

## Services

### ZerodhaAuthService
- Handles login
- Stores access_token
- Auto-loads session
- Initializes Supabase

### InstrumentService
- Fetches Zerodha instrument master
- Stores locally (CSV)
- Loads into memory
- Provides search + lookup

### SupabaseService
- Initializes DB connection

---

## Setup

### 1. Clone

```bash
git clone <repo>
cd web-app
