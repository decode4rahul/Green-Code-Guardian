from flask import Flask, jsonify, request, send_from_directory
from ai_core.percy import analyze_code
from ai_core.sanitize import sanitize_code
from ai_core.overview import code_overview
from ai_core.impact import imapct_overview
import requests


app = Flask(__name__, static_url_path='', static_folder='static')

@app.route('/')
def index():
    return send_from_directory('static', 'index.html')

@app.route('/api/percy', methods=['POST'])
def percy():
    data = request.get_json(silent=True) or {}
    if "raw_text" in data:
        code = requests.get(data["raw_text"])
        code = code.text
        with open('ai_core/temp/code.txt', 'w', encoding='utf-8') as file:
            file.write(code)
        issues = analyze_code(code)
    else:
        issues = analyze_code()
    return jsonify({"agent": "Percy", "issues": issues})


@app.route('/api/sarah', methods=['GET'])
def sarah_api():
    try:
        with open('ai_core/temp/analyzed_resp.txt', 'r') as file:
            analyzed_resp = file.read()
        with open('ai_core/temp/code.txt', 'r' ) as file:
            code = file.read()
        sanitized_code = sanitize_code(analyzed_resp,code)
        with open('ai_core/temp/new_code.txt', 'w' , encoding='utf-8') as file:
            file.write(sanitized_code)

        return jsonify({"code": sanitized_code})
    except Exception as e:
        return jsonify({"error": str(e)}), 500


@app.route("/api/overview", methods=["GET"])
def get_overview():
        with open('ai_core/temp/new_code.txt', 'r') as file:
            new_code = file.read()
        with open('ai_core/temp/code.txt', 'r') as file:
            code = file.read()
        response_text = code_overview(code , new_code)
        return jsonify({"overview": response_text})

@app.route("/api/impact", methods=["GET"])
def impact_view():
        with open('ai_core/temp/new_code.txt', 'r') as file:
            new_code = file.read()
        with open('ai_core/temp/code.txt', 'r') as file:
            code = file.read()
        response_text = imapct_overview(code , new_code)
        return jsonify({"overview": response_text})


if __name__ == "__main__":
    app.run(debug=True)
