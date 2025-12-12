from flask import Flask, jsonify

app = Flask(__name__)

# Simple GET route
@app.route('/hello', methods=['GET'])
def say_hello():
    return jsonify({"message": "Hello! This is a simple GET API"}), 200


if __name__ == '__main__':
    app.run(host="0.0.0.0")
