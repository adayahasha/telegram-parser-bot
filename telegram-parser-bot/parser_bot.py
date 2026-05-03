import re
import requests
import time

BOT_TOKEN = "8602507052:AAHlPaSs9YJcQ6ytCLmfLMMLPL0SfFApd14"

API = f"https://api.telegram.org/bot{BOT_TOKEN}"

SOL_CA_REGEX = re.compile(r"\b[A-HJ-NP-Za-km-z1-9]{32,44}\b")

def get_updates(offset=None):
    params = {"timeout": 30}
    if offset:
        params["offset"] = offset
    return requests.get(f"{API}/getUpdates", params=params).json()

def send_message(chat_id, text):
    return requests.post(
        f"{API}/sendMessage",
        json={
            "chat_id": chat_id,
            "text": text,
            "disable_web_page_preview": True,
        },
    )

offset = None

while True:
    data = get_updates(offset)

    for update in data.get("result", []):
        offset = update["update_id"] + 1

        message = update.get("message") or update.get("channel_post")
        if not message:
            continue

        text = message.get("text") or message.get("caption") or ""
        if not text:
            continue

        matches = SOL_CA_REGEX.findall(text)

        for ca in matches:
            send_message(message["chat"]["id"], ca)

    time.sleep(1)
