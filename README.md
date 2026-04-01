# Daily Conversation Intelligence Engine

Automated daily email with a beautifully styled "Conversation Intelligence Report" — one high-impact topic per day covering AI, startups, business, psychology, and tech trends.

Powered by **Groq API** (LLaMA 3.3 70B) + **Gmail SMTP** + **GitHub Actions**.

## How It Works

1. GitHub Actions triggers at **6:00 AM IST** every day
2. Python script sends the master prompt to Groq API
3. LLM generates a structured HTML report with dark-theme styling
4. Report is emailed to you via Gmail

## Setup

### 1. Get a Groq API Key

- Sign up at [console.groq.com](https://console.groq.com)
- Create an API key from the dashboard

### 2. Get a Gmail App Password

- Go to [myaccount.google.com/apppasswords](https://myaccount.google.com/apppasswords)
- You need 2-Step Verification enabled on your Google account
- Generate an App Password for "Mail"
- Copy the 16-character password

### 3. Add GitHub Secrets

Go to your repo → **Settings → Secrets and variables → Actions → New repository secret** and add:

| Secret Name      | Value                          |
|------------------|--------------------------------|
| `GROQ_API_KEY`   | Your Groq API key              |
| `EMAIL_SENDER`   | Your Gmail address             |
| `EMAIL_PASSWORD`  | Gmail App Password (16 chars) |
| `EMAIL_RECEIVER`  | Recipient email (can be same as sender) |

### 4. Push & Enable

```bash
git add .
git commit -m "Initial setup"
git push origin main
```

The workflow runs automatically at 6 AM IST. You can also trigger it manually from the **Actions** tab → **Daily AI Research Mailer** → **Run workflow**.

## Run Locally

```bash
pip install -r requirements.txt

export GROQ_API_KEY="your_key"
export EMAIL_SENDER="you@gmail.com"
export EMAIL_PASSWORD="your_app_password"
export EMAIL_RECEIVER="you@gmail.com"

python main.py
```

On Windows (PowerShell):

```powershell
pip install -r requirements.txt

$env:GROQ_API_KEY = "your_key"
$env:EMAIL_SENDER = "you@gmail.com"
$env:EMAIL_PASSWORD = "your_app_password"
$env:EMAIL_RECEIVER = "you@gmail.com"

python main.py
```

## Project Structure

```
daily_research_app/
├── .github/workflows/daily.yml   # Cron schedule + CI
├── main.py                       # Core script (API + email)
├── prompt.txt                    # Master LLM prompt
├── requirements.txt              # Python dependencies
└── README.md                     # This file
```
