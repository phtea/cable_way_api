up:
	venv/bin/uvicorn app:app --host 0.0.0.0 --port 8000 --reload

setup:
	python3 -m venv venv
	venv/bin/pip3 install -r requirements.txt

check:
	venv/bin/python3 check.py
