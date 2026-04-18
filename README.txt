# 🎵 Display-fy

### Real-Time Spotify Lyrics Display on Arduino OLED

Display-fy is a hardware + software project that shows **live lyrics of the currently playing Spotify song** on an **OLED screen powered by an Arduino UNO R4 WiFi**.

It combines APIs, networking, and embedded systems to create a clean, real-time music display.

---

## ✨ Features

* 🎧 Detects currently playing track from Spotify
* 🌐 Automatically fetches lyrics (no manual files)
* 📡 Sends data over WiFi to Arduino
* 📟 Displays lyrics on OLED (SSD1306)
* ⚡ Lightweight and real-time
* 🔁 Works with any song

---

## 🧠 System Architecture

```text
Spotify → Python (Spotipy)
        → Genius API (lyrics)
        → Flask server
        → Arduino UNO R4 WiFi
        → OLED Display
```

---

## 🖼️ Demo (Add Your Images Here)

```
/assets/demo1.jpg
/assets/demo2.jpg
```

> Add photos/GIFs of your OLED displaying lyrics 🔥

---

## 🧰 Hardware

* Arduino UNO R4 WiFi
* OLED Display (SSD1306, I2C)
* Jumper wires
* USB cable

---

## 🔌 Wiring

| OLED | UNO R4 |
| ---- | ------ |
| VCC  | 5V     |
| GND  | GND    |
| SDA  | SDA    |
| SCL  | SCL    |

---

## 💻 Software Requirements

* Python 3.x
* Spotify account
* Internet connection

### Install dependencies

```bash
python -m pip install spotipy flask lyricsgenius
```

---

## 🔑 API Setup

### 🎧 Spotify API

1. Go to: https://developer.spotify.com/dashboard
2. Create a new app
3. Copy:

   * Client ID
   * Client Secret
4. Add Redirect URI:

```
http://127.0.0.1:8888/callback
```

---

### 🎤 Genius API

1. Go to: https://genius.com/api-clients
2. Generate **Client Access Token**
3. Use it in the code

---

## ⚙️ Configuration

Edit your Python file:

```python
SPOTIFY_CLIENT_ID = "YOUR_ID"
SPOTIFY_CLIENT_SECRET = "YOUR_SECRET"
GENIUS_API_KEY = "YOUR_TOKEN"
```

---

## ▶️ Running the Project

```bash
python Display-fy.py
```

Then:

1. Login to Spotify (browser opens)
2. Play any song
3. Lyrics will start appearing on OLED

---

## 🌐 Set Your PC IP (Important)

Find your IP:

```bash
ipconfig
```

Update Arduino code:

```cpp
HttpClient client(wifi, "YOUR_IP", 5000);
```

---

## ⚡ Sync Tuning

Adjust this in Python:

```python
OFFSET = -500
```

* Negative → earlier lyrics
* Positive → delayed lyrics

---

## ⚠️ Limitations

* ❌ Not perfectly synced (no timestamps from APIs)
* ❌ Some songs may have imperfect matching
* ❌ Depends on Genius search accuracy

---

## 🛠️ Project Structure

```
Display-fy/
│── Display-fy.py
│── README.md
│── assets/
│   ├── demo1.jpg
│   └── demo2.jpg
```

---

## 🚀 Future Improvements

* 🔥 Real synced lyrics (LRC integration)
* 🎤 Karaoke-style highlighting
* 🎨 Smooth scrolling animations
* 🖼️ Album art display (TFT upgrade)
* 📡 WebSocket for faster updates

---

## 🧨 Troubleshooting

### Module not found

```bash
python -m pip install spotipy flask lyricsgenius
```

### OLED not working

* Check wiring
* Confirm I2C address (`0x3C`)

### No lyrics

* Verify Genius API key
* Check if song is playing

### Arduino not connecting

* Same WiFi network
* Correct PC IP

---

## 📌 Tech Stack

* Python
* Flask
* Spotipy (Spotify API)
* Genius API
* Arduino (C++)

---

## 📜 License

MIT License — free to use and modify.

---

## ⭐ Contribute

Feel free to fork, improve, and build on this project.

If you found this useful, drop a ⭐ on the repo!

---
