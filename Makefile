up:
	venv/bin/uvicorn app:app --reload

setup:
	python3 -m venv venv
	venv/bin/pip3 install -r requirements.txt

check:
	venv/bin/python3 check.py
