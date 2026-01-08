import os
from flask import Flask, render_template, request, jsonify
import requests

app = Flask(__name__)

# Теперь мы берем ключи из переменных окружения (безопасно)
NOTION_TOKEN = os.environ.get("NOTION_TOKEN")
DATABASE_ID = os.environ.get("DATABASE_ID")

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/submit', methods=['POST'])
def submit():
    # ... остальной код функции остается ТАКИМ ЖЕ ...


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/submit', methods=['POST'])
def submit():
    try:
        data = request.json
        headers = {
            "Authorization": f"Bearer {NOTION_TOKEN}",
            "Content-Type": "application/json",
            "Notion-Version": "2022-06-28"
        }

        # Сопоставляем значения для Notion (на русском)
        payload = {
            "parent": {"database_id": DATABASE_ID},
            "properties": {
                "Name": {"title": [{"text": {"content": data.get('name', '-')}}]},
                "Phone": {"rich_text": [{"text": {"content": data.get('phone', '-')}}]},
                "ContactMethod": {"select": {"name": data.get('contactMethod', 'Телеграм')}},
                "SkinType": {"rich_text": [{"text": {"content": data.get('skinType', '-')}}]},
                "Concerns": {"rich_text": [{"text": {"content": data.get('concerns', '-')}}]},
                "Routine": {"rich_text": [{"text": {"content": data.get('routine', '-')}}]},
                "Lifestyle": {"rich_text": [{"text": {"content": data.get('lifestyle', '-')}}]},
                "Additional": {"rich_text": [{"text": {"content": data.get('additional', '-')}}]},
                "Status": {"select": {"name": "Новая анкета"}}
            }
        }

        response = requests.post("https://api.notion.com/v1/pages", json=payload, headers=headers)

        if response.status_code == 200:
            return jsonify({"status": "success"}), 200
        else:
            return jsonify({"status": "error", "message": response.text}), 400
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500


if __name__ == '__main__':
    app.run(debug=True, port=5000)