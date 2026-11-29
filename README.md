# 🚀 NEBULA DEFENDERS

**NEBULA DEFENDERS** is a space shooter arcade game developed using Python and Pygame. Take control of a spaceship, defend against waves of alien invaders, destroy enemy ships, and earn points to beat your highest score.

## 🎮 Game Overview

Protect your spaceship from incoming alien attacks. Move left and right, fire lasers, and destroy enemies before they reach you.

Watch out for the mysterious bonus ship. Destroying it gives you extra points!

## ✨ Features

- 🚀 Player-controlled spaceship.
- 👾 Multiple types of alien enemies.
- 🔫 Laser shooting mechanics.
- 🛸 Mystery ship with bonus points.
- 🛡️ Destructible protective obstacles.
- ❤️ Three lives per game.
- ⭐ Score and high-score tracking.
- 🎵 Background music and sound effects.
- 🌌 Animated starfield background.
- 🔄 Restart option after Game Over.

## 🕹️ Controls

| Key | Action |
|---|---|
| ← Left Arrow | Move spaceship left |
| → Right Arrow | Move spaceship right |
| Space | Fire lasers |
| Space | Restart after Game Over |

## 🛠️ Technologies Used

- **Python** – Main programming language.
- **Pygame** – Game development library.
- **Random** – Random enemy and mystery ship behavior.

## 📁 Project Structure

```text
NEBULA_DEFENDERS/
│
├── Font/
│   └── monogram.ttf
│
├── Graphics/
│   ├── alien_1.png
│   ├── alien_2.png
│   ├── alien_3.png
│   ├── spaceship.png
│   └── mystery.png
│
├── Sounds/
│   ├── laser.wav
│   ├── explosion.wav
│   └── music.wav
│
├── tools/
│   └── make_assets.py
│
├── main.py
├── game.py
├── spaceship.py
├── alien.py
├── laser.py
├── obstacle.py
├── highscore.txt
├── requirements.txt
├── LICENSE
└── README.md
```

## ⚙️ Installation

### 1. Clone the Repository

```bash
git clone https://github.com/theatiff/Nebula-Defenders.git
```

### 2. Navigate to the Project Folder

```bash
cd Nebula-Defenders
```

### 3. Install Dependencies

```bash
pip install pygame
```

### 4. Run the Game

```bash
python main.py
```

## 🏆 Scoring System

- Destroying alien enemies earns points based on their type.
- Destroying the mystery ship awards **500 points**.
- Your best score is saved in `highscore.txt`.

## License

This project is licensed under the MIT license. You are free to use, modify, and distribute this project according to the license terms.

See the [LICENSE](LICENSE) and [NOTICE](NOTICE) files for details.

## Author

**Atif Khan**
Specialization in Artificial Intelligence and Machine Learning

## Find Me Online
For questions, suggestions, or feedback, feel free to connect with me.

* **Portfolio:** [Webspace](https://theatif.netlify.app/)
* **GitHub:** [Atif Khan](https://github.com/theatiff/)

## Disclaimer

This project is provided for educational and entertainment purposes only. Use it at your own risk. All third-party assets belong to their respective owners..

---

<<<<<<< HEAD
## Play in a web browser (free)

This project can be built for the web with [Pygbag](https://pygame-web.github.io/).

1. Install Pygbag: `python -m pip install pygbag`
2. Open a terminal in this project folder.
3. Run: `python -m pygbag .`
4. Open `http://localhost:8000` in your browser.

The web build is generated in `build/web`. Upload the contents of that folder to a GitHub Pages deployment branch to publish the browser version.
=======
>>>>>>> 1f2ef6409a5c89a6025f800c4fd9f5f6eb940921
