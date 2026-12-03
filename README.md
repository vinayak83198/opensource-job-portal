# PeelJobs India — Cloud-Native Recruitment & Job Market Analytics Platform

A full-stack recruitment backend and REST API deployed on **AWS EC2 (Mumbai `ap-south-1`)**, engineered with **Django 4.2**, **Django REST Framework**, **PostgreSQL (`pg_trgm`)**, **Redis**, **Gunicorn**, and **Nginx**.

## Live Deployment Endpoints
- **Platform Gateway:** http://3.111.40.243/
- **Market Insights & Salary Analytics API:** http://3.111.40.243/api/v1/market-insights/
- **Interactive Swagger API Docs:** http://3.111.40.243/api/docs/
- **ReDoc Specification:** http://3.111.40.243/api/redoc/
- **Admin Portal:** http://3.111.40.243/admin/

## Key Engineering Highlights
- **Real-Time Hiring & Salary Analytics (`/api/v1/market-insights/`):** Built a custom DRF aggregation endpoint using Django ORM `Count` and `Avg` queries to track live demand across Indian tech hubs (`Indore`, `Bengaluru`, `Pune`, `Hyderabad`, `Mumbai`), fresher openings, top skills, and annual INR compensation ranges.
- **Standalone Indian Market Seed Pipeline (`load_test_jobs.py`):** Automated relational provisioning of `Country`, `State`, and `City` hierarchies alongside 95+ technical skills and 24 sample roles.
- **Production AWS Infrastructure:** Provisioned Ubuntu 24.04 on AWS EC2 with `uv` dependency management, PostgreSQL trigram indexing (`pg_trgm`), `systemd`-managed Gunicorn workers, and an Nginx reverse proxy.
