import os, time, requests
from datetime import datetime

TOKEN = os.environ.get("TELEGRAM_TOKEN")
CHAT_ID = os.environ.get("TELEGRAM_CHAT_ID")
API_KEY = os.environ.get("INVEZGO_KEY")

def kirim(pesan):
    try:
        requests.post(f"https://api.telegram.org/bot{TOKEN}/sendMessage",
        json={"chat_id": CHAT_ID, "text": pesan}, timeout=10)
    except Exception as e:
        print("Gagal kirim:", e)

print("JALAN!")
kirim("Bot Bandar udah pindah ke Render! Jalan 24 jam beb! 🔥")

while True:
    try:
        print(f"Putaran selesai {datetime.now().strftime('%H:%M:%S')}")
        # --- LOGIC BANDAR KAMU DI SINI ---
        # Nanti kita isi logic Invezgo-nya di sini beb
        # Buat sekarang, bot-nya jalan dulu biar nggak putus
        time.sleep(300)
    except Exception as e:
        print("Error:", e)
        time.sleep(30)
