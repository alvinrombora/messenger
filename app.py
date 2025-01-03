from urllib.parse import unquote

import requests
from flask import Flask

from dotenv import dotenv_values

config = dotenv_values(".env")
app = Flask(__name__)

ROMBO = config["ROMBO"]
TELEGRAM_KEY = config["TELEGRAM_KEY"]

url = f'https://api.telegram.org/bot{TELEGRAM_KEY}'
send_message_url = f"{url}/sendMessage"


def send_message(message):
	try:
		response = requests.get(
			send_message_url,
			params={'chat_id': ROMBO, 'text': message, 'parse_mode': "HTML"}
		)
		if response.status_code == 200:
			print("message sent")
		else:
			print(f'message not sent: {message}:', response.text)
	except requests.exceptions.ConnectionError as e:
		print("Error sending message", e)
		return

@app.route("/")
def index():
	return {"ati": "tree doctor is alive"}

@app.route("/message/<msg>")
def message(msg):
	msg = unquote(msg)
	send_message(msg)
	return {"message": msg}


if __name__ == "__main__":
	app.run(debug=True, port=5000)
