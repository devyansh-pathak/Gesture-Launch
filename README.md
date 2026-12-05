# ✋ Gesture Launcher

Launch your favorite apps with hand gestures, no keyboard or mouse needed. Just show your fingers to the webcam and the app opens.

Built with **Python, OpenCV and MediaPipe**.

## 🎯 Features

- Real-time hand tracking via webcam
- Launches apps based on finger count
- Lightweight and fast, runs smoothly even on CPU

## 🖐️ Gesture Mapping

| Fingers | App |
|---------|-----|
| ☝️ 1 | YouTube |
| ✌️ 2 | Instagram |
| 🤟 3 | ChatGPT |
| 🖖 4 | Snapchat |

## 🛠️ Tech Stack

- Python 3.x
- OpenCV
- MediaPipe

## 🚀 Installation

```bash
git clone https://github.com/<your-username>/gesture-launcher.git
cd gesture-launcher
pip install -r requirements.txt
```

## ▶️ Usage

```bash
python main.py
```

1. Place your hand in front of the webcam
2. Show as many fingers as the app you want to open
3. Hold the gesture for a few seconds until the app launches
4. Press `esc` to quit

## ⚙️ How It Works

1. OpenCV captures frames from the webcam
2. MediaPipe Hands detects 21 hand landmarks
3. Fingertip and knuckle landmarks are compared to count which fingers are up
4. The finger count maps to an app or website, which opens in the browser

## 📁 Project Structure

```
gesture-launcher/
├── main.py
├── requirements.txt
└── README.md
```

## 🔮 Future Improvements

- Configurable custom gestures and apps
- Separate actions for left and right hand
- Adjustable gesture hold-time and cooldown

## 🤝 Contributing

Pull requests are welcome. For major changes, please open an issue first.

## 👤 Author

**Devyansh** — [GitHub](https://github.com/<your-username>) · [LinkedIn](https://linkedin.com/in/<your-profile>)
