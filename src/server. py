import os
import random
import string
import time
from flask import Flask, request

app = Flask(__name__)
rooms = {}

def generate_id():
    return ''.join(random.choices(string.ascii_uppercase + string.digits, k=4))

@app.route('/')
def home():
    return "Chernobyl Master Server is Running!"

@app.route('/create')
def create():
    room_id = generate_id()
    port = request.args.get('port', '7777')
    rooms[room_id] = {
        "ip": request.remote_addr,
        "port": port,
        "time": time.time()
    }
    return room_id

@app.route('/join')
def join():
    room_id = request.args.get('id', '').upper()
    if room_id in rooms:
        if time.time() - rooms[room_id]["time"] > 600:
            del rooms[room_id]
            return "NOT_FOUND"
        return rooms[room_id]["ip"] + ":" + rooms[room_id]["port"]
    return "NOT_FOUND"

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 8080))
    app.run(host='0.0.0.0', port=port)
