# Hello world distributed application for Open Horizon.
# Set DOCKER_HUB_ID and HZN_ORG_ID before build/push/publish targets.

DOCKER_HUB_ID ?=
MATCH ?= Hello
TIME_OUT ?= 30

export HZN_ORG_ID ?=
export SERVICE_NAME ?= hello-world-distributed-app
PATTERN_NAME ?= pattern-hello-world-distributed-app
export SERVICE_VERSION ?= 1.0.0
export SERVICE_CONTAINER := $(DOCKER_HUB_ID)/$(SERVICE_NAME):$(SERVICE_VERSION)
export ARCH ?= amd64

CONTAINER_CREDS ?=

default: build run

build:
	@test -n "$(DOCKER_HUB_ID)" || { echo "Set DOCKER_HUB_ID to your container registry namespace."; exit 1; }
	docker build -t $(SERVICE_CONTAINER) .

run: stop
	docker run -d \
		--name ${SERVICE_NAME} \
		--restart unless-stopped \
		-p 8000:8000 \
		$(SERVICE_CONTAINER)

stop:
	@docker rm -f ${SERVICE_NAME} >/dev/null 2>&1 || :

test:
	@echo "Testing $(SERVICE_NAME)..."
	@for i in $$(seq 1 $(TIME_OUT)); do curl -fsS http://127.0.0.1:8000/ 2>/dev/null | grep -q "$(MATCH)" && exit 0; sleep 1; done; echo "Service did not respond on port 8000 within $(TIME_OUT)s." >&2; exit 1

check:
	@python3 -m json.tool service.json >/dev/null
	@python3 -m json.tool pattern.json >/dev/null
	@python3 -m json.tool node.policy.json >/dev/null
	@python3 -m py_compile app.py
	@echo "service.json, pattern.json, node.policy.json and app.py OK"

push:
	@test -n "$(DOCKER_HUB_ID)" || { echo "Set DOCKER_HUB_ID to your container registry namespace."; exit 1; }
	docker push $(SERVICE_CONTAINER)

publish-service:
	@test -n "$(DOCKER_HUB_ID)" || { echo "Set DOCKER_HUB_ID to your container registry namespace."; exit 1; }
	@test -n "$(HZN_ORG_ID)" || { echo "Set HZN_ORG_ID to your management hub organization."; exit 1; }
	@hzn exchange service publish -O $(CONTAINER_CREDS) --json-file=service.json --pull-image

publish-pattern:
	@test -n "$(HZN_ORG_ID)" || { echo "Set HZN_ORG_ID to your management hub organization."; exit 1; }
	@ARCH=$(ARCH) SERVICE_NAME="$(SERVICE_NAME)" SERVICE_VERSION="$(SERVICE_VERSION)" PATTERN_NAME="$(PATTERN_NAME)" HZN_ORG_ID="$(HZN_ORG_ID)" hzn exchange pattern publish -f pattern.json

remove-service:
	@hzn exchange service remove -f $(HZN_ORG_ID)/$(SERVICE_NAME)_$(SERVICE_VERSION)_$(ARCH)

agent-run:
	@hzn register --policy=node.policy.json

agent-run-pattern:
	@hzn register --pattern "${HZN_ORG_ID}/$(PATTERN_NAME)"

agent-stop:
	@hzn unregister -f

clean: stop
	@docker rmi -f $(SERVICE_CONTAINER) >/dev/null 2>&1 || :

.PHONY: default build run stop test check push publish-service publish-pattern remove-service agent-run agent-run-pattern agent-stop clean
