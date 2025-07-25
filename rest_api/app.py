from flask import Flask, jsonify
from flask_cors import CORS
import time

app = Flask(__name__)
CORS(app)  # 10. Enable CORS

start_time = time.time()

# 3. Simple GET route
@app.route('/hello', methods=['GET'])
def hello():
    return jsonify({"message": "Hello, Flask REST API!"}), 200

# 5. /info route
@app.route('/info', methods=['GET'])
def info():
    return jsonify({
        "app_name": "Flask REST Intro",
        "version": "1.0"
    }), 200

# 6. /status route
@app.route('/status', methods=['GET'])
def status():
    uptime = round(time.time() - start_time, 2)
    return jsonify({
        "status": "OK",
        "uptime_seconds": uptime
    }), 200

# 7. Comparison (in JSON format)
@app.route('/compare', methods=['GET'])
def compare():
    return jsonify({
        "html_route": "Returns full HTML for rendering in browser",
        "api_route": "Returns raw JSON data for use in apps or clients",
        "example_html": "<h1>Welcome</h1>",
        "example_json": {"message": "Welcome"}
    }), 200

# 8. Structured JSON response using jsonify()
@app.route('/structured', methods=['GET'])
def structured():
    response = {
        "status": "success",
        "data": {
            "framework": "Flask",
            "type": "REST API",
            "language": "Python"
        }
    }
    return jsonify(response), 200

if __name__ == '__main__':
    app.run(debug=True)
