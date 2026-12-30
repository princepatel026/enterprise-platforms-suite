run:
	uvicorn app.main:app --host 127.0.0.1 --port 8003 --reload

test:
	pytest -q

seed:
	python -m app.cli.manage seed

stats:
	python -m app.cli.manage stats
