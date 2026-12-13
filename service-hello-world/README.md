# service-hello-world — distributed hello world

Two Open Horizon services. Frontend requires backend (`requiredServices` in
`frontend/service.json`), so Horizon deploys both together.

- `backend/backend.py` — stdlib HTTP server, `GET /api/hello` → `{"message":"Hello World from backend!"}` on port 8000.
- `frontend/frontend.py` — stdlib HTTP server on port 8080. `GET /` fetches `$BACKEND_URL/api/hello` (default `http://backend-hello-world:8000`) and returns its message; falls back to a local message if backend is unreachable.

No dependencies beyond Python 3 stdlib. Containers: `backend/Dockerfile`, `frontend/Dockerfile` (each its own image).

## Run locally (no Docker/Horizon needed)

```sh
make test   # starts both on 18000/18080, asserts frontend returns backend message, stops both (trap cleanup)
```

## Build, publish, deploy

```sh
export DOCKER_HUB_ID=your-dockerhub-id HZN_ORG_ID=myorg
make run      # docker run both on one network (backend DNS name resolves), frontend on :8080; make stop removes
make push     # build + push backend-hello-world and frontend-hello-world images
make publish  # hzn exchange service publish (both) + deployment policy
make check    # validate all JSON + assert frontend requiredServices.serviceName == backend-hello-world
```

Register the node with `node.policy.json` (`purpose=network-edge`) as in the
service template, then the deployment policy matches the frontend service and
pulls in the required backend.

ponytail: no Flask/framework — stdlib `http.server` covers one JSON route; add a framework when routes/auth appear.
