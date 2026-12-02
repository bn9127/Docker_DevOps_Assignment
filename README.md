# Docker DevOps Assignment — Full-Stack Express + Flask Application

## Project Structure
```text
Docker_BharatNage/
├── frontend/
│   ├── public/
│   │   ├── index.html
│   │   └── success.html
│   ├── package.json
│   ├── server.js
│   └── Dockerfile
├── backend/
│   ├── app.py
│   ├── requirements.txt
│   ├── submissions.json
│   └── Dockerfile
├── docker-compose.yml
├── .gitignore
├── README.md
└── Docker_Assignment_Documentation.docx
```

## Links
- **GitHub Repository:** `https://github.com/bn9127/Docker_DevOps_Assignment` *(replace with your exact repo URL)*
- **Docker Hub Backend Image:** `bn9127/devops-flask-backend:latest`
- **Docker Hub Frontend Image:** `bn9127/devops-express-frontend:latest`

## Quick Start with Docker Compose
```bash
docker compose up --build -d
```
- Frontend UI: `http://localhost:3000`
- Backend API: `http://localhost:5000/api`
