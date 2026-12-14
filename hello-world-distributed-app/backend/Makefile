SERVICE_NAME := greeting
SERVICE_IMAGE := openhorizon/$(SERVICE_NAME)
SERVICE_VERSION := 1.0.0
BACKEND_PORT := 8080

.PHONY: init build dev run stop test push publish clean distclean

init:
	@echo "No code generation required for $(SERVICE_NAME)"

build:
	docker build -t $(SERVICE_IMAGE):$(SERVICE_VERSION) .

dev:
	docker run -it --rm -p $(BACKEND_PORT):$(BACKEND_PORT) \
		-v "$$(pwd)/app.py:/app/app.py" \
		$(SERVICE_IMAGE):$(SERVICE_VERSION) sh

run:
	docker run -d --name $(SERVICE_NAME) -p $(BACKEND_PORT):$(BACKEND_PORT) \
		$(SERVICE_IMAGE):$(SERVICE_VERSION)

stop:
	docker stop $(SERVICE_NAME) 2>/dev/null || true
	docker rm $(SERVICE_NAME) 2>/dev/null || true

test:
	@echo "Running tests for $(SERVICE_NAME)"
	@python3 app.py & sleep 1; \
	curl -sf "http://localhost:$(BACKEND_PORT)/greet?name=Test" | grep -q "Hello, Test" && echo "greeting OK" || (echo "FAIL"; kill %%1 2>/dev/null; exit 1); \
	kill %%1 2>/dev/null; true

push:
	docker push $(SERVICE_IMAGE):$(SERVICE_VERSION)

publish:
	@echo "Publishing $(SERVICE_NAME) to Horizon Management Hub"
	@echo "Use: hzn exchange service publish -f service.json"

clean: stop
	docker rmi $(SERVICE_IMAGE):$(SERVICE_VERSION) 2>/dev/null || true

distclean: clean
	docker system prune -f
	docker network prune -f
