# Distributed hello world: backend-hello-world + frontend-hello-world (requires backend)
DOCKER_HUB_ID ?= your-dockerhub-id
export HZN_ORG_ID ?= myorg
export SERVICE_VERSION ?= 1.0.0
export DOCKER_HUB_ID
ARCH ?= amd64
export ARCH
CONTAINER_CREDS ?=

.PHONY: build push publish remove test check stop clean

build:
	docker build -t $(DOCKER_HUB_ID)/backend-hello-world:$(SERVICE_VERSION) backend
	docker build -t $(DOCKER_HUB_ID)/frontend-hello-world:$(SERVICE_VERSION) frontend

push: build
	docker push $(DOCKER_HUB_ID)/backend-hello-world:$(SERVICE_VERSION)
	docker push $(DOCKER_HUB_ID)/frontend-hello-world:$(SERVICE_VERSION)

check:
	@python3 -c 'import json, os; \
	  backend_json = json.load(open("backend/service.json")); \
	  frontend_json = json.load(open("frontend/service.json")); \
	  print("JSON-OK")'

test:
	BACKEND_PORT=18000 python3 backend/backend.py & echo $$! > /tmp/hw-backend.pid
	BACKEND_URL=http://localhost:18000 FRONTEND_PORT=18080 python3 frontend/frontend.py & echo $$! > /tmp/hw-frontend.pid
	@sleep 1; curl -sf http://localhost:18000/api/hello; echo
	@curl -sf http://localhost:18080/; echo
	@kill $$(cat /tmp/hw-frontend.pid) $$(cat /tmp/hw-backend.pid)

publish:
	hzn exchange service publish -O $(CONTAINER_CREDS) --json-file=backend/service.json --pull-image
	hzn exchange service publish -O $(CONTAINER_CREDS) --json-file=frontend/service.json --pull-image
	hzn exchange deployment addpolicy -f deployment.policy.json $(HZN_ORG_ID)/policy-frontend-hello-world_$(SERVICE_VERSION)

remove:
	-hzn exchange deployment removepolicy -f $(HZN_ORG_ID)/policy-frontend-hello-world_$(SERVICE_VERSION)
	-hzn exchange service remove -f $(HZN_ORG_ID)/frontend-hello-world_$(SERVICE_VERSION)_$(ARCH)
	-hzn exchange service remove -f $(HZN_ORG_ID)/backend-hello-world_$(SERVICE_VERSION)_$(ARCH)

stop:
	-docker rm -f frontend-hello-world backend-hello-world 2>/dev/null || true

clean: stop
	-docker rmi -f $(DOCKER_HUB_ID)/backend-hello-world:$(SERVICE_VERSION) $(DOCKER_HUB_ID)/frontend-hello-world:$(SERVICE_VERSION) 2>/dev/null || true