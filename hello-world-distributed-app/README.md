# Hello world distributed application

A minimal Open Horizon service that proves the full path end to end: a small
HTTP application, a container image, a service definition and a deployment
pattern published to a management hub, and an edge node that runs the service
and answers HTTP requests.

The application uses only the Python standard library (`http.server`), so it
runs without installing any packages. Copy this directory into your own
service repository and change `SERVICE_NAME`, `PATTERN_NAME`, and the
description in `service.json` to make it yours.

## Files

- `app.py` - stdlib HTTP server. `GET /` returns an HTML hello message,
  `GET /healthz` returns `ok`. Listens on `0.0.0.0:$PORT` (default 8000).
- `Dockerfile` - container image for `app.py`, exposes port 8000.
- `service.json` - Open Horizon service definition, published with
  `make publish-service`.
- `pattern.json` - deployment pattern referencing the service, published with
  `make publish-pattern`.
- `node.policy.json` - node policy used by `make agent-run` (`purpose` is
  `learning`, privileged mode is off).
- `Makefile` - build, run, test, publish, register, and cleanup targets.

## Prerequisites

- Python 3 (for the local run below)
- Docker (for the container build/run steps)
- Open Horizon `hzn` CLI and a management hub (for the publish/register steps;
  see the top-level README for hub setup)

## Variables

Set these before the Docker and publish steps. `DOCKER_HUB_ID` is your
container registry namespace and `HZN_ORG_ID` is your management hub
organization.

```shell
export DOCKER_HUB_ID=<your-docker-hub-id>
export HZN_ORG_ID=<your-hub-org>
# Optional overrides:
export SERVICE_NAME=hello-world-distributed-app
export SERVICE_VERSION=1.0.0
export ARCH=amd64   # set to your node architecture, e.g. arm64
```

## 1. Run locally with Python

No Docker needed:

```shell
python3 app.py &
curl http://127.0.0.1:8000/
curl http://127.0.0.1:8000/healthz
make test
kill %1
```

## 2. Build and run the container

```shell
make build
make run
make test
make stop
```

`make check` validates the JSON files and compiles `app.py`.

## 3. Publish service and pattern to the management hub

Push the image first, then publish the service definition and the pattern:

```shell
make push
make publish-service
make publish-pattern
```

## 4. Register the edge node and verify

Register the node with the published pattern (or with `node.policy.json` via
`make agent-run`):

```shell
make agent-run-pattern
hzn agreement list
curl http://127.0.0.1:8000/
```

You should see the hello message from the service, served by your node.

## 5. Clean up

```shell
make agent-stop
make stop
make remove-service
make clean
```
