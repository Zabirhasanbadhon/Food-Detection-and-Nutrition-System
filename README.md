</div align="center">

# 🥗 ZaBir — Food Detection & Nutrition System

**Turn food images and videos into instant nutrition insights!**

Food Detection & Nutrition System is an AI-powered food recognition system built with **YOLOv8 and Flask**. Upload a food image or video to detect dishes and explore their calories, macronutrients, vitamins, minerals, and more.

![Python](https://img.shields.io/badge/Python-3.9+-blue?logo=python)
![Flask](https://img.shields.io/badge/Flask-3.0+-black?logo=flask)
![YOLOv8](https://img.shields.io/badge/YOLOv8-Ultralytics-orange)
![License](https://img.shields.io/badge/License-MIT-green)


</div>

---

## ✨ Key Features

- 📸 **Image & Video Detection** — Upload JPEG, PNG, MP4, or WebM files.
- 🤖 **AI Food Recognition** — YOLOv8 detects and identifies food items.
- 🔍 **Smart Detection** — Confidence scores and bounding-box annotations.
- 🔥 **Nutrition Analysis** — Calories, carbohydrates, fats, and proteins.
- 🥦 **Detailed Nutrients** — Vitamins, minerals, amino acids, and sterols.
- 📊 **Interactive Charts** — Visual nutrition breakdown using Chart.js.
- 🎨 **Modern UI** — Responsive glassmorphism design with animations.
- ⚡ **Offline Processing** — Works locally after the initial model download.
- ➕ **Custom Foods** — Extend the nutrition database easily.

## 🛠️ Tech Stack

| Component | Technology |
|---|---|
| Backend | Python, Flask |
| AI Detection | Ultralytics YOLOv8 |
| Image Processing | OpenCV, Pillow |
| Frontend | HTML5, Tailwind CSS, JavaScript |
| Charts | Chart.js |
| Nutrition Database | Python Dictionary |
| Optional AI | Llama 3.2 1B |

## 📁 Project Structure

```text
food_detection_system/
│
├── app.py              # Flask backend & API
├── nutrition_db.py     # Nutrition database
├── requirements.txt    # Dependencies
├── README.md
│
└── templates/
    └── index.html      # Web interface
```

## 🍽️ How to Use

1. Open NutriScan in your browser.
2. Upload a food image or video.
3. Preview your uploaded media.
4. Click **Analyze Now**.
5. View detected foods and confidence scores.
6. Explore calories, macros, vitamins, and minerals through interactive charts.

## 🎯 Supported Food Detection

The default YOLOv8 COCO model recognizes 10 food classes:

`Banana` · `Apple` · `Sandwich` · `Orange` · `Broccoli` · `Carrot` · `Hot Dog` · `Pizza` · `Donut` · `Cake`

**Additional dishes:** Rasam, Veg Kurma, Neer Dosa, Idiyappam, Soya Chunk Biryani, and Dal Khichdi are included in the nutrition database but require a custom-trained model for detection.

## ⚙️ Configuration & Customization

Adjust these settings in `app.py`:

| Setting | Default | Purpose |
|---|---:|---|
| `CONF_THRESHOLD` | 0.25 | Detection confidence |
| `VIDEO_FRAME_STEP` | 15 | Video frame sampling |
| `VIDEO_MAX_FRAMES` | 300 | Maximum processed frames |
| `MAX_CONTENT_LENGTH` | 32 MB | Upload size limit |
| `ENABLE_LLM` | False | Optional Llama integration |

**Add new foods:** Edit `NUTRITION_DB` in `nutrition_db.py` and add the food's nutritional information.

**Use a custom YOLO model:** Train your model and replace:

```python
MODEL = YOLO("yolov8n.pt")
```

with:

```python
MODEL = YOLO("best.pt")
```

Update `FOOD_CLASS_NAMES` to match your model's classes.

## 🔌 API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Main web interface |
| POST | `/upload` | Analyze uploaded image/video |
| GET | `/health` | Application health status |

## ⚠️ Important Notes

- Nutrition values are database-based and generally represented per 100 g.
- Default YOLOv8 detects only its trained food classes.
- Video processing uses frame sampling to improve performance.
- The system does not automatically estimate actual portion size.
- The optional Llama integration is disabled by default.

## 🤝 Contributing

Contributions are welcome!

1. Fork the repository.
2. Create a feature branch.
3. Commit your changes.
4. Submit a Pull Request.


## 🙏 Acknowledgements

- [Ultralytics YOLOv8](https://github.com/ultralytics/ultralytics)
- [Flask](https://flask.palletsprojects.com/)
- [Chart.js](https://www.chartjs.org/)
- [Tailwind CSS](https://tailwindcss.com/)
- [Hugging Face](https://huggingface.co/)

---

## 👨‍💻 Developer

<p align="center">
  <b>Zabir Hasan</b>
  <br />
  Python Developer | Machine Learning Enthusiast
  <br />
  🌐 <a href="https://www.zabirhasan.com">www.zabirhasan.com</a>
</p>

