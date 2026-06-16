from flask import Flask

app = Flask(__name__)

@app.route("/orders")
def orders():
    return {
        "service": "order-service",
        "version": "v1"
    }

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
