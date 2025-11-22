.PHONY: ysqs

ysqs:
	uvicorn services.ysqs.index:app --reload --host 0.0.0.0 --port 8000
