# Reward Engine

A scalable reward decision engine built with FastAPI.

## Features

- Policy driven reward configuration
- Persona based reward multiplier
- Idempotent reward decisions
- Daily CAC tracking
- Weighted reward selection
- Structured logging
- Docker support
- Load testing using Locust

## Architecture

FastAPI API → Reward Service → Policy Engine → Persona Engine → CAC Tracker → Idempotency Layer

## API Endpoint

POST /v1/reward/decide

Example request:

{
  "txn_id": "TXN1001",
  "user_id": "USER001",
  "merchant_id": "MERCHANT01",
  "amount": 200,
  "txn_type": "PURCHASE",
  "ts": "2026-03-15T10:00:00Z"
}

## Run Locally

pip install -r requirements.txt

uvicorn app.main:app --reload

## Run with Docker

docker build -t reward-engine .

docker run -p 8000:8000 reward-engine

## Load Testing

locust

Open http://localhost:8089

## Tech Stack

- FastAPI
- Pydantic
- Docker
- Locust
