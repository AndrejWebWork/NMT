.PHONY: install download train evaluate demo test docker clean

install:
	pip install -r requirements.txt

download:
	python scripts/download_models.py

train:
	python scripts/train_low_resource.py

evaluate:
	python scripts/evaluate.py

demo:
	python scripts/demo.py

test:
	pytest tests/

docker:
	docker build -t nmt-agent .
	docker run -p 8000:8000 nmt-agent

clean:
	find . -type d -name __pycache__ -exec rm -rf {} +
	find . -type f -name "*.pyc" -delete

api:
	python src/deployment/api_server.py
