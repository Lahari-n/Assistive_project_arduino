from flask import Flask, render_template, request, redirect
import serial
import time

# Set up Flask app
app = Flask(__name__)

# Set your Arduino serial port (check in Arduino IDE > Tools > Port)
ser = serial.Serial('/dev/cu.usbmodem101', 9600, timeout=1)
time.sleep(2)  # Give time for Arduino to reset

@app.route('/', methods=['GET'])
def index():
    return render_template('index.html')

@app.route('/send', methods=['POST'])
def send():
    key = request.form['key']
    message = request.form['message']
    formatted = f"{key}:{message}\n"
    ser.write(formatted.encode())
    return redirect('/')

if __name__ == '__main__':
    app.run(debug=True)
