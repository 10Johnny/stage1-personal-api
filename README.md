\# Stage 1 Personal API

This is a simple personal API built with Flask for HNG Stage 1.

## Project Overview

This project is a lightweight personal API built with Python Flask and deployed on a Linux server using Gunicorn, systemd, Nginx reverse proxy, and HTTPS with Let's Encrypt.

The API provides three endpoints:

- `GET /`
- `GET /health`
- `GET /me`

All endpoints return JSON responses with HTTP status code `200`.

## Tech Stack

- Python
- Flask
- Gunicorn
- systemd
- Nginx
- Ubuntu Linux
- AWS EC2
- DuckDNS
- Let's Encrypt / Certbot

## Local Setup

### 1. Clone the repository

```bash
git clone https://github.com/10Johnny/stage1-personal-api.git
cd stage1-personal-api
