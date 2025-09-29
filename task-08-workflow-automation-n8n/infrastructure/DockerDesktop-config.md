# Docker Desktop Setup for Task-08

- Container name: n8n_medassist
- Image: n8nio/n8n:latest
- Ports: 5050 (host) -> 5678 (container)
- Volume: Y:\MedAssist GenAI Project\task-08-workflow-automation-n8n -> /home/node/.n8n
- Env Vars:
    N8N_BASIC_AUTH_ACTIVE=true
    N8N_BASIC_AUTH_USER=admin
    N8N_BASIC_AUTH_PASSWORD=jatinrana@123
    N8N_HOST=localhost
    WEBHOOK_URL=http://localhost:5050/
    N8N_ENFORCE_SETTINGS_FILE_PERMISSIONS=true
    N8N_RUNNERS_ENABLED=true
