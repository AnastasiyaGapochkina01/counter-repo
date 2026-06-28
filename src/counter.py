#!/usr/bin/python

import os
from flask import Flask, render_template
from redis import Redis

app = Flask(__name__)

# Получаем адрес и порт Redis из переменных окружения, или используем значения по умолчанию
redis_host = os.environ.get("REDIS_HOST", "127.0.0.1")
redis_port = int(os.environ.get("REDIS_PORT", 6379))
redis = Redis(host=redis_host, port=redis_port)

@app.route("/", methods=["GET"])
@app.route("/index", methods=["GET", "POST"])
def index():
    """ Return the homepage counter """
    counter = redis.incr("hits")
    return render_template(
        "index.html",
        counter=counter
    )

if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=8000,
        debug=True
    )

