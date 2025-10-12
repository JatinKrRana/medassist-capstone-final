# 🏥 Task 08 – Workflow Automation with n8n

Explanation_video - https://drive.google.com/file/d/1FsQ7cxVLyqm7TTEcJv_QNc4QWU6-6cRb/view?usp=sharing

This folder contains **three n8n workflows** that automate hospital operations by connecting our LangChain/FastAPI services with Slack, Gmail, and Google Sheets.

**Workflows Included:**

* **Lab Result Alerts → Slack** – sends critical lab alerts to doctors and logs results in Google Sheets.
* **Discharge Ready → Gmail + Sheets** – notifies care teams when a patient’s discharge summary is ready and appends to tracking sheet.
* **Chat Query → Sheets** – logs all chatbot queries and responses for monitoring and analytics.

---

## 🚀 1. Run n8n with Docker

Run n8n locally with persistent data and Basic Auth enabled:

### Linux / macOS

```bash
docker run -it --rm \
  --name n8n \
  -p 5678:5678 \
  -v ~/.n8n:/home/node/.n8n \
  -e N8N_BASIC_AUTH_ACTIVE=true \
  -e N8N_BASIC_AUTH_USER=admin \
  -e N8N_BASIC_AUTH_PASSWORD=strongpass \
  n8nio/n8n
```

### Windows (PowerShell)

```powershell
docker run -it --rm `
  --name n8n `
  -p 5678:5678 `
  -v ${env:USERPROFILE}\.n8n:/home/node/.n8n `
  -e N8N_BASIC_AUTH_ACTIVE=true `
  -e N8N_BASIC_AUTH_USER=admin `
  -e N8N_BASIC_AUTH_PASSWORD=strongpass `
  n8nio/n8n
```

Then open **[http://localhost:5678](http://localhost:5678)** in your browser and log in with `admin / strongpass`.

> 💡 **Tip:** If your LangChain/Streamlit/FastAPI services run outside Docker and need public access, run `ngrok http 5678` and use the ngrok URL for webhooks.

---

## 📥 2. Import the Workflows

For each workflow (`lab_result_alerts.json`, `discharge_ready.json`, `chat_query.json`):

1. Open n8n UI → **Workflows** → **Import from File**.
2. Select the JSON file from this folder.
3. Click **Activate** (top right) to enable it.

You should now see three active workflows.

---

## 🔑 3. Configure Credentials

Open **Credentials** in n8n and configure:

### Slack

* Create a Slack App → enable `chat:write` scope.
* Install to your workspace and copy **Bot User OAuth Token**.
* Add it as a **Slack API** credential in n8n.
* Invite the bot to your channel:

  * In Slack channel: `/invite @YourBotName`
  * Use **channel ID** (e.g., `C12345678`) in the Slack node.

### Gmail

* Enable Gmail API in Google Cloud Console.
* Create OAuth client ID + secret.
* Add as a **Gmail OAuth2** credential in n8n.

### Google Sheets

* Enable Google Sheets API (can reuse the same OAuth credentials as Gmail).
* Add as a **Google Sheets OAuth2** credential in n8n.
* In the workflow, select the target spreadsheet and worksheet for logging.

---

## 🧪 4. Example Webhook Payloads (Test with curl)

### (a) Lab Result Alerts

```bash
curl -X POST http://localhost:5678/webhook/lab-alert \
  -u admin:strongpass \
  -H "Content-Type: application/json" \
  -d '{
        "patient_id": "12345",
        "test_name": "Potassium",
        "result_value": 6.5,
        "unit": "mmol/L",
        "critical_threshold": 5.5,
        "timestamp": "2025-09-17T20:00:00Z"
      }'
```

✅ Expected: Slack alert in doctor channel + new row in Google Sheet.

---

### (b) Discharge Ready Notification

```bash
curl -X POST http://localhost:5678/webhook/discharge-ready \
  -u admin:strongpass \
  -H "Content-Type: application/json" \
  -d '{
        "patient_email": "john.doe@example.com",
        "patient_name": "John Doe",
        "summary_link": "https://hospital.com/discharge/12345"
      }'
```

✅ Expected: Gmail email sent + row added to discharge tracking sheet.

---

### (c) Chatbot Query Logging

```bash
curl -X POST http://localhost:5678/webhook/chat-log \
  -u admin:strongpass \
  -H "Content-Type: application/json" \
  -d '{
        "user_id": "p9876",
        "query": "What are my upcoming appointments?",
        "bot_response": "You have a cardiology follow-up on 28th Sept."
      }'
```

✅ Expected: Row appended in chatbot query sheet.

---

## 🔒 5. Security Notes

Since these webhooks carry **patient data**, secure them before deploying publicly:

* **Basic Auth:** (already enabled above) – requires username/password on every request.

* **HMAC Verification:** Optionally add a Function node at the top of the workflow:

  * Sender computes signature:

    ```python
    import hmac, hashlib, json, requests
    secret = b"mysecret"
    payload = {...}
    body = json.dumps(payload).encode()
    sig = hmac.new(secret, body, hashlib.sha256).hexdigest()
    headers = {"x-signature": sig}
    requests.post("https://your-n8n/webhook/lab-alert", json=payload, headers=headers)
    ```
  * n8n Function node recomputes HMAC and throws error if mismatched.

* **TLS:** Use HTTPS when deploying to production (Nginx reverse proxy + Let’s Encrypt).

---

## 📂 Files in This Folder

| File                     | Purpose                                        |
| ------------------------ | ---------------------------------------------- |
| `lab_result_alerts.json` | Workflow: Lab results → Slack + Sheets         |
| `discharge_ready.json`   | Workflow: Discharge readiness → Gmail + Sheets |
| `chat_query.json`        | Workflow: Chatbot query logging → Sheets       |
| `README.md`              | This guide                                     |
| `explanation_video.mp4`  | 3–6 minute walkthrough (import, test, outputs) |

---

## 🖼️ **Screenshots**
**Lab Result Alerts → Slack**

<img width="1384" height="494" alt="Screenshot 2025-10-12 225512" src="https://github.com/user-attachments/assets/cb0ad880-6dc7-4b37-8860-a272d908f719" />

<img width="840" height="120" alt="Screenshot 2025-10-07 164431" src="https://github.com/user-attachments/assets/98a2e043-d343-4860-98bd-4d5bc8b326bb" />

---

**Discharge Ready → Gmail + Sheets**

<img width="1233" height="542" alt="Screenshot 2025-10-07 164226" src="https://github.com/user-attachments/assets/21754f21-b863-4d65-b357-d1178305f8c2" />

<img width="1140" height="425" alt="Screenshot 2025-10-07 164344" src="https://github.com/user-attachments/assets/3288ed64-0793-4e01-9e36-9a9243c4a853" />

---

**Chat Query → Sheets**

<img width="962" height="484" alt="Screenshot 2025-10-07 164252" src="https://github.com/user-attachments/assets/40711b31-3294-47cb-9490-4cc0bd4e02e2" />

<img width="998" height="346" alt="Screenshot 2025-10-07 164333" src="https://github.com/user-attachments/assets/a71e8e17-9fd5-45af-8cc2-2e137741896e" />

---

With these three workflows, Task 8 is complete ✅ – you have real-time lab alerts, discharge notifications, and chatbot query logging integrated into MedAssist IQ.

---
