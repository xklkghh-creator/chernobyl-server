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
    # Получаем ID от игрока (если нет - генерируем)
    room_id = request.args.get('id', '').upper()
    if not room_id:
        room_id = generate_id()
        
    port = request.args.get('port', '7777')
    password = request.args.get('pass', '')
    local_ip = request.args.get('ip', request.remote_addr)
    
    # Перезаписываем данные комнаты (IP, порт)
    rooms[room_id] = {
        "ip": local_ip,
        "port": port,
        "pass": password
    }
    return room_id

@app.route('/join')
def join():
    room_id = request.args.get('id', '').upper()
    password = request.args.get('pass', '')
    if room_id in rooms:
        if rooms[room_id]["pass"] and rooms[room_id]["pass"] != password:
            return "WRONG_PASS"
        return rooms[room_id]["ip"] + ":" + rooms[room_id]["port"]
    return "NOT_FOUND"

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 8080))
    app.run(host='0.0.0.0', port=port)
