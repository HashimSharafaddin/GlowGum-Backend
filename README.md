# DentalApi

Django REST API for dental mouth-image analysis and gingivitis detection. Supports user registration, image upload, two-stage YOLO inference (mouth → gingivitis severity), and bilingual (Arabic/English) reports with upload history.

---

## Features

- **User management** — Register, login (mobile or email), and edit profile; mobile-based auth.
- **Image processing** — Upload mouth images; automatic mouth/teeth detection and cropping, then gingivitis detection.
- **AI pipeline** — Two-stage YOLO: (1) teeth/mouth detection, (2) gingivitis severity (MGI1–MGI4: mild/moderate/severe) with confidence scores.
- **Reports** — Per-image detections, annotated image, and text report in Arabic or English.
- **History** — List and delete past uploads per user.

---

## AI Models

The pipeline uses **Ultralytics YOLO (YOLOv11)** in two steps, as developed in the project notebook (`model/notebook46236d4dca (3).ipynb`):

1. **Mouth/teeth detection** — Detects the mouth/teeth region to crop the image before gingivitis analysis.
2. **Gingivitis severity** — Classifies detected regions into **MGI1**, **MGI2** (mild), **MGI3** (moderate), **MGI4** (severe).

Both models are used via the `ultralytics` package and run from the project root at runtime.

---

## Model Download & Placement

The trained weights are not included in the repo. Download them from Google Drive and place them in the correct folders **relative to the project root** (where `manage.py` is).

| Model | Drive link | Place file as |
|-------|------------|----------------|
| **best.pt** (gingivitis) | [Download](https://drive.google.com/file/d/1bJde4RNUsh4ooIm5E8Q_Hvwt4AFxMdHj/view?usp=sharing) | `model/best.pt` |
| **teeth_detection_model_yolov11m.pt** (mouth/teeth) | [Download](https://drive.google.com/file/d/1fgi5c0EVUUbuhKxwTyOgxheBsyMjm8ln/view?usp=drive_link) | `mouthModel/teeth_detection_model_yolov11m.pt` |

**Steps:**

1. Download **best.pt** and put it inside the **`model`** folder:  
   `DentalApi/model/best.pt`
2. Download **teeth_detection_model_yolov11m.pt** and put it inside the **`mouthModel`** folder:  
   `DentalApi/mouthModel/teeth_detection_model_yolov11m.pt`

Expected layout:

```
DentalApi/
├── model/
│   └── best.pt
├── mouthModel/
│   └── teeth_detection_model_yolov11m.pt
├── manage.py
└── ...
```

---

## Deployment Steps

1. **Environment**
   - Python 3.10+ recommended.
   - Create and activate a virtualenv:
     ```bash
     python -m venv venv
     venv\Scripts\activate   # Windows
     # source venv/bin/activate   # Linux/macOS
     ```

2. **Dependencies**
   - Install packages (Django, DRF, MySQL client, Ultralytics, OpenCV, etc.):
     ```bash
     pip install -r requirements.txt
     ```
   - If you don’t have `requirements.txt`, install at least: `django`, `djangorestframework`, `mysqlclient`, `ultralytics`, `opencv-python`, `numpy`, `Pillow`, `arabic-reshaper`, `python-bidi`, `matplotlib`.

3. **Database**
   - Create a MySQL database (e.g. `dental_api_db`).
   - In `DentalApi/settings.py`, set `DATABASES` (name, user, password, host, port).
   - Run migrations:
     ```bash
     python manage.py migrate
     ```

4. **Models**
   - Download **best.pt** and **teeth_detection_model_yolov11m.pt** from the Drive links above and place them in `model/` and `mouthModel/` as described.

5. **Media**
   - Ensure `media/` exists (uploads/originals, processed, fonts). Create if missing:
     ```bash
     mkdir -p media/uploads/originals media/uploads/processed media/fonts
     ```
   - Add Poppins font under `media/fonts/` if you use Arabic text rendering (e.g. `Poppins-SemiBold.ttf`).

6. **Run**
   - From project root:
     ```bash
     python manage.py runserver 0.0.0.0:8000
     ```
   - API base: `http://<host>:8000` — auth under `/auth/`, dental under `/dental/`, media at `/media/`.

7. **Production**
   - Set `DEBUG = False`, configure `ALLOWED_HOSTS` and `SECRET_KEY`, use a proper WSGI/ASGI server (e.g. Gunicorn/uWSGI) and reverse proxy (e.g. Nginx); serve `/media/` and static files via the proxy or CDN.

---

## API Overview

| Area | Endpoint | Method | Purpose |
|------|----------|--------|--------|
| Auth | `/auth/register` | POST | Register user |
| Auth | `/auth/checkLogin` | POST | Login |
| Auth | `/auth/editUserData` | POST | Edit user |
| Dental | `/dental/processImage` | POST | Upload image, get analysis & report |
| Dental | `/dental/getUploadsHistoryList` | POST | List user’s uploads |
| Dental | `/dental/deleteHistoryItem` | POST | Delete one history item |

Requests that use the wrapper format expect a payload like `{ "Value": { "body": {...}, "userId": "...", "langId": "1" } }` where applicable. `processImage` uses form-data with `image`, `userId`, and `languageID`.

---

## License

Private / project-specific. Use and distribution as per your organization’s policy.
