# Hello World Distributed Application

A minimal two-service Open Horizon application: a greeting backend and a web frontend that depends on it. Use this as a starting point for building your own distributed service.

## Architecture

Browser ──▶ frontend (:8081) ──GREETING_URL──▶ greeting backend (:8080) ──▶ {"message": "Hello, <name>!"}

- `backend/` — `greeting` service. `GET /greet?name=<name>` returns a JSON greeting.
- `frontend/` — `frontend` service. Serves a web form; on submit it calls the backend and displays the greeting. The backend URL comes from `GREETING_URL`, injected by the Horizon agent from the `requiredServices` dependency.

## Run locally (no Horizon)

cd backend && make build && make run
cd ../frontend && make build && make run
# Open http://localhost:8081

Environment variables:

| Service | Variable | Default |
|---------|----------|---------|
| backend | `PORT` | `8080` |
| frontend | `PORT` | `8081` |
| frontend | `GREETING_URL` | `http://localhost:8080` |

## Publish to Horizon

cd backend && make publish
cd ../frontend && make publish

Each service registers with the exchange via its `service.json`. The frontend declares `requiredServices: ["greeting"]`, so the agent deploys both on the same node and wires `GREETING_URL` to the backend.

## License

MIT
