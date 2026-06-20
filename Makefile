up:
	venv/bin/uvicorn app:app --host 0.0.0.0 --port 8000 --reload

up-local:
	venv/bin/uvicorn app:app --host 127.0.0.1 --port 8000 --reload

setup:
	python3 -m venv venv
	venv/bin/pip3 install -r requirements.txt

check:
	venv/bin/python3 check.py
