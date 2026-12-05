# ✋ Gesture Launcher

Hand gestures se apps kholo — bina keyboard ya mouse ke. Webcam ke saamne bas ungliyan dikhao, aur app khul jaata hai.

Built with **Python, OpenCV aur MediaPipe**.

## 🎯 Features

- Real-time hand tracking via webcam
- Finger counting se app launch
- Lightweight aur fast — CPU par bhi smooth chalta hai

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

1. Webcam ke saamne haath rakho
2. Ungliyan utni dikhao jitni app ke liye chahiye
3. Gesture kuch second hold karo — app launch ho jaayega
4. Band karne ke liye `q` dabao

## ⚙️ How It Works

1. OpenCV webcam se frames capture karta hai
2. MediaPipe Hands 21 hand landmarks detect karta hai
3. Fingertip aur knuckle landmarks compare karke count nikalta hai ki kaun si ungliyan upar hain
4. Count ke hisaab se related app/website browser mein khulta hai

## 📁 Project Structure

```
gesture-launcher/
├── main.py
├── requirements.txt
└── README.md
```

## 🔮 Future Improvements

- Custom gestures aur apps configure karne ka option
- Left/right hand ke liye alag actions
- Gesture hold-time aur cooldown settings

## 🤝 Contributing

Pull requests welcome hain. Bade changes ke liye pehle issue khol lo.

## 👤 Author

**Devyansh** — [GitHub](https://github.com/<your-username>) · [LinkedIn](https://linkedin.com/in/<your-profile>)