build:
	docker build -t adk-tw-laundry .

run:
	docker run --env-file .env -p 8000:8000 adk-tw-laundry

dev:
	adk web . --reload_agents
