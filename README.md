---

# 💬 GUI Socket Chat

A simple **client–server chat application in Python** with a graphical interface.
The project is made for learning **network programming** and **GUI development**.

---

## 📌 Description

This project consists of:

* a **GUI chat client** built with CustomTkinter
* a **TCP server** that handles multiple connected clients

Users can send messages in real time and customize the client interface.

---

## ✨ Features

### Client

* Real-time messaging
* Change username
* Light / Dark / System themes
* Adjustable chat font size
* Sound notification for new messages
* Save chat history to a file
* Animated side settings menu
* Responsive window layout

### Server

* Supports multiple clients
* Broadcasts messages to all users
* Multithreaded handling of connections

---

## 🛠 Technologies

* Python 3
* CustomTkinter
* Socket
* Threading

---

## 📁 Project Structure

```
project/
├── client.py
├── server.py
├── chat_log.txt
└── README.md
```

---

## ⚠ Notes

* The server does not store message history
* The server must be running before clients connect
* Client and server must use the same port

---

## 🎯 Purpose

This project was created as a **learning project** to practice:

* TCP networking
* Multithreading
* GUI development in Python

---

## 👤 Author

Made for educational purposes.
Feel free to use or improve the project ⭐

---
