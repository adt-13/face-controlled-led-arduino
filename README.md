# Face-Controlled LED System

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.7+](https://img.shields.io/badge/python-3.7+-blue.svg)](https://www.python.org/downloads/)
[![Arduino](https://img.shields.io/badge/Arduino-IDE-green.svg)](https://www.arduino.cc/)

Control LEDs using facial movements - turn left/right LEDs on/off based on head/nose position detection using MediaPipe.

## 📋 Table of Contents
- [Overview](#overview)
- [Features](#features)
- [Hardware Requirements](#hardware-requirements)
- [Software Requirements](#software-requirements)
- [Installation](#installation)
- [Usage](#usage)
- [How It Works](#how-it-works)
- [Circuit Diagram](#circuit-diagram)
- [Project Structure](#project-structure)
- [Troubleshooting](#troubleshooting)
- [Future Improvements](#future-improvements)
- [Contributing](#contributing)
- [License](#license)

## 🎯 Overview

This project combines computer vision with embedded systems to create an interactive LED control system. Using your webcam, the system tracks your nose position and controls LEDs connected to an Arduino board:

- **Move head LEFT** → Left LED turns ON
- **Move head RIGHT** → Right LED turns ON  
- **Center position** → Both LEDs turn OFF

## ✨ Features

- Real-time facial landmark detection using MediaPipe
- Smooth LED control with debounce protection
- Visual feedback overlay on camera feed
- Serial communication between Python and Arduino
- Configurable sensitivity thresholds
- Low latency response

## 🔧 Hardware Requirements

- **Arduino Board** (Uno/Nano/Mega)
- **2x LEDs** (different colors recommended)
- **2x 220Ω Resistors**
- **Breadboard & Jumper Wires**
- **Webcam** (built-in or external)

### Circuit Diagram
