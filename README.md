Portfolio API

A lightweight FastAPI backend that serves information about my software engineering projects.
This API is part of my developer portfolio and exposes structured project data that can be consumed by a frontend portfolio site or external clients.

🚀 Features

Built with FastAPI

Simple, clean REST API

JSON responses

Easy to deploy on Render

Serves portfolio project metadata (name, description, tech stack, links)

🛠 Tech Stack

Python 3.11+

FastAPI

Uvicorn

📂 Project Structure
.
├── main.py
├── requirements.txt
└── README.md

▶️ Run Locally
1. Clone the repository
git clone https://github.com/jozijoseph507-lab/portfolio-api.git
cd portfolio-api

2. Install dependencies
pip install -r requirements.txt

3. Start the server
uvicorn main:app --reload

4. Open in browser

API root: http://127.0.0.1:8000

Interactive docs (Swagger):
http://127.0.0.1:8000/docs

🌐 API Endpoints
GET /

Health check

{
  "message": "Portfolio API is running"
}

GET /projects

Returns a list of portfolio projects.

Example response:

[
  {
    "name": "JobBoard API",
    "description": "API to track job applications",
    "tech": ["FastAPI", "PostgreSQL"],
    "github": "https://github.com/jozijoseph507-lab/jobboard-api"
  }
]

☁️ Deployment (Render)

Build Command:

pip install -r requirements.txt


Start Command:

uvicorn main:app --host 0.0.0.0 --port 10000

📌 Purpose

This API exists to:

Demonstrate backend API design

Serve live data for my portfolio

Showcase FastAPI, REST design, and deployment skills

👤 Author

Jozi Joseph
GitHub: https://github.com/jozijoseph507-lab
