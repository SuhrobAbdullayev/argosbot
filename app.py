import threading
from pyrogram import Client

API_ID = 2252
API_HASH = "fdc57bafde1add388"

# Ruxsat etilgan IP lar (o'z serveringiz IP sini qo'shing)
IP_WHITELIST = [
    "127.0.0.1",
    # "1.2.3.4",
]

# Noodatiy endpoint – faqat shu yo'ldan so'rov qabul qilinadi
WEBHOOK_PATH = "/cb7f2a1e9d"

app = Client("User", API_ID, API_HASH)


def run_webhook():
    from flask import Flask, request, jsonify
    flask_app = Flask(__name__)

    @flask_app.route(WEBHOOK_PATH, methods=["POST"])
    def send_photo():
        client_ip = request.remote_addr
        # if client_ip not in IP_WHITELIST:
        #     return jsonify({"ok": False, "error": "Forbidden"}), 403
        try:
            data = request.get_json() or {}
            user_id = data.get("user_id")
            image_url = data.get("image_url")
            msg_text = data.get("msg_text", "")
            if not user_id or not image_url:
                return jsonify({"ok": False, "error": "user_id va image_url kerak"}), 400
            app.send_photo(
                chat_id=int(user_id),
                photo=image_url,
                caption=str(msg_text)
            )
            return jsonify({"ok": True})
        except Exception as e:
            return jsonify({"ok": False, "error": str(e)}), 500

    flask_app.run(host="127.0.0.1", port=5000)


if __name__ == "__main__":
    print(f"✅ Bot started. Webhook: POST http://...:5000{WEBHOOK_PATH}")
    threading.Thread(target=run_webhook, daemon=True).start()
    app.run()
