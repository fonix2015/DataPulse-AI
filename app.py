from flask import Flask, render_template, request, jsonify, send_file
import scraper
import os

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/start_pulse', methods=['POST'])
def start_pulse():
    data = request.json
    video_url = data.get('url')
    service_type = data.get('service')
    try:
        # المحرك يعيد اسم الملف الناتج
        result_file = scraper.run_data_pulse(video_url, service_type)
        return jsonify({
            "status": "success",
            "message": "اكتمل النبض! الملف جاهز للتحميل.",
            "file_url": "/download" # مسار التحميل
        })
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)})

@app.route('/download')
def download():
    # تأكد أن هذا هو نفس اسم الملف الذي ينتجه scraper.py
    path = "data_pulse_results.csv" 
    return send_file(path, as_attachment=True)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080)
