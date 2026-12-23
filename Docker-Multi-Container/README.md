# Docker Multi-Container Project

Навчальний проєкт, який демонструє роботу трьох Docker-контейнерів:
Frontend, Backend та Database.

## Архітектура

- Frontend: Nginx (HTML, CSS, JavaScript)
- Backend: Python Flask REST API
- Database: PostgreSQL 16
- Docker Compose для керування контейнерами
- Docker Network для зв'язку між сервісами
- Docker Volume для збереження даних

##Result

<img width="553" height="28" alt="Знімок екрана 2026-12-23 144805" src="https://github.com/user-attachments/assets/10c4f43e-caa7-4d92-8e93-14d6fde9c663" />
<img width="431" height="195" alt="Знімок екрана 2026-12-23 144749" src="https://github.com/user-attachments/assets/0eaf5d53-f5ce-4fcf-961e-28562f36e503" />
<img width="431" height="119" alt="Знімок екрана 2026-12-23 144732" src="https://github.com/user-attachments/assets/19ed36f4-fcce-4579-8caa-a7d2595fe782" />


## Структура проєкту

```text
Docker-Multi-Container/
├── frontend/
│   ├── Dockerfile
│   ├── nginx.conf
│   └── index.html
├── backend/
│   ├── app.py
│   ├── requirements.txt
│   └── Dockerfile
├── database/
│   └── init.sql
├── docker-compose.yml
├── .env
├── .env.example
├── .gitignore
└── README.md
