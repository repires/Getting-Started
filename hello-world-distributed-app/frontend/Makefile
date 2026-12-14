SERVICE_NAME := frontend
SERVICE_IMAGE := openhorizon/helloworld-$(SERVICE_NAME)
SERVICE_VERSION := 1.0.0
FRONTEND_PORT := 8081
BACKEND_PORT := 8080

.PHONY: init build dev run stop test push publish clean distclean

init:
	@echo "No code generation required for $(SERVICE_NAME)"

build:
	docker build -t $(SERVICE_IMAGE):$(SERVICE_VERSION) .

dev:
	docker run -it --rm -p $(FRONTEND_PORT):$(FRONTEND_PORT) \
		-e GREETING_URL=http://host.docker.internal:$(BACKEND_PORT) \
		-v "$$(pwd)/app.py:/app/app.py" \
		$(SERVICE_IMAGE):$(SERVICE_VERSION) sh

run:
	docker run -d --name $(SERVICE_NAME) -p $(FRONTEND_PORT):$(FRONTEND_PORT) \
		-e GREETING_URL=http://host.docker.internal:$(BACKEND_PORT) \
		$(SERVICE_IMAGE):$(SERVICE_VERSION)

stop:
	docker stop $(SERVICE_NAME) 2>/dev/null || true
	docker rm $(SERVICE_NAME) 2>/dev/null || true

test:
	@echo "Running tests for $(SERVICE_NAME)"
	@echo "Requires the greeting backend running on port $(BACKEND_PORT)"
	python3 -c "import urllib.request,json; d=json.loads(urllib.request.urlopen('http://localhost:$(FRONTEND_PORT)/health', timeout=5).read()); assert d['status']=='ok', d; print('health OK')"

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
