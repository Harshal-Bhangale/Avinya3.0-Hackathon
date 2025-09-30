# HolistiCare Spring Boot Backend

## Run locally
1) Ensure MySQL is running (`docker compose -f ../infra/compose.yml up -d`)
2) Copy env: `cp .env.example .env` (or export env vars)
3) Build & run: `./mvnw spring-boot:run` or `mvn spring-boot:run`

Endpoints:
- POST `/api/chat` – proxies to LangFlow
- GET `/api/users` – list users
- POST `/api/users` – create user `{ name, email }`

Env vars: `DB_URL`, `DB_USERNAME`, `DB_PASSWORD`, `LANGFLOW_API_URL`, `LANGFLOW_API_TOKEN`

