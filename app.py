from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/", methods=["GET"])
def root():
    return jsonify({"message": "API is running"}), 200

@app.route("/health", methods=["GET"])
def health():
    return jsonify({"message": "healthy"}), 200

@app.route("/me", methods=["GET"])
def me():
    return jsonify({
        "name": "Ifeanyichukwu Onukwu",
        "email": "onu.ife11@gmail.com",
        "github": "https://github.com/10Johnny"
    }), 200

if __name__ == "__main__":
    app.run(debug=True)