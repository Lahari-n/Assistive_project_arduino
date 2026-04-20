# Keypad LCD Assistive Communication Device

A low-cost assistive communication tool designed for physically challenged individuals.
Users can assign custom messages to keypad keys through a simple web interface,
and the messages are displayed on an LCD screen connected to an Arduino.

----

## Features

- Web UI to assign messages to any keypad key (0–9, *, #, A–D)
- Designed for physically challenged / differently-abled users
- Sends data to Arduino over USB serial
- Low-cost hardware — built with Arduino and a 16x2 LCD
- Lightweight Flask backend — runs locally in any browser

----

## Hardware Required

- Arduino (Uno, Mega, etc.)
- 4x4 Matrix Keypad
- 16x2 LCD Display (I2C or direct wired)
- USB Cable

----

## Software Requirements

- Python 3.x
- Flask
- PySerial

Install dependencies:

pip install flask pyserial

----

## Setup Instructions

### 1. Clone the repository

git clone https://github.com/lahari-n/assistive_project_arduino.git
cd assistive_project_arduino

### 2. Connect your Arduino

Plug in your Arduino via USB and update the serial port in app.py:

ser = serial.Serial('/dev/cu.usbmodem101', 9600)

- macOS  →  /dev/cu.usbmodem...
- Linux  →  /dev/ttyUSB0 or /dev/ttyACM0
- Windows  →  COM3, COM4, COM5...

Check your port: Arduino IDE → Tools → Port

### 3. Upload the Arduino sketch

Upload the .ino file to your Arduino before running the Flask app.

### 4. Run the Flask app

python app.py

Open your browser and visit: http://127.0.0.1:5000

----

## How It Works

1. Caregiver or user opens the web interface
2. Selects a key from the dropdown (0–9, *, #, A–D)
3. Types a message (16 characters recommended for LCD)
4. Clicks "Send to Arduino"
5. Flask sends the data over serial in format: key:message
6. Arduino reads the input and displays the message on the LCD screen

----

## Project Structure

keypad-lcd-assistive/
├── app.py                 ← Flask backend
├── templates/
| └── index.html           ← Web UI
└── README.md

----

## Use Case

This project was built as an assistive communication device for
physically challenged individuals who have difficulty speaking or writing.
By pressing a pre-programmed key on the keypad, users can instantly
display a message — making communication faster, easier, and more independent.

----

## License

MIT License — free to use, modify, and distribute.
