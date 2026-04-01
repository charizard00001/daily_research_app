import os
import smtplib
import datetime
from email.mime.text import MIMEText
from pathlib import Path

import requests


def _load_env():
    """Load variables from .env file if it exists (no extra dependency)."""
    env_path = Path(__file__).parent / ".env"
    if not env_path.exists():
        return
    for line in env_path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        key, _, value = line.partition("=")
        if key and _ == "=":
            os.environ.setdefault(key.strip(), value.strip())


_load_env()


def get_research():
    """Call Groq API with the master prompt and return HTML content."""
    api_key = os.environ["GROQ_API_KEY"]
    prompt_path = Path(__file__).parent / "prompt.txt"
    prompt = prompt_path.read_text(encoding="utf-8")

    response = requests.post(
        "https://api.groq.com/openai/v1/chat/completions",
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
        },
        json={
            "model": "llama-3.3-70b-versatile",
            "messages": [{"role": "user", "content": prompt}],
            "max_tokens": 8192,
            "temperature": 0.9,
        },
        timeout=120,
    )
    response.raise_for_status()
    return response.json()["choices"][0]["message"]["content"]


def send_email(html_content):
    """Send the HTML report via Gmail SMTP."""
    sender = os.environ["EMAIL_SENDER"]
    password = os.environ["EMAIL_PASSWORD"]
    receiver = os.environ.get("EMAIL_RECEIVER", sender)

    today = datetime.date.today().strftime("%B %d, %Y")
    subject = f"\U0001f680 Daily Intelligence Report — {today}"

    msg = MIMEText(html_content, "html")
    msg["Subject"] = subject
    msg["From"] = sender
    msg["To"] = receiver

    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
        server.login(sender, password)
        server.send_message(msg)

    print(f"Email sent to {receiver}")


if __name__ == "__main__":
    print("Generating today's intelligence report...")
    html = get_research()
    print("Report generated. Sending email...")
    send_email(html)
    print("Done.")
