<div align="center">

<img src="https://capsule-render.vercel.app/api?type=soft&height=245&section=header&text=INDIAN%20FOOD%20%2F%2F%20RECIPE%20API&fontSize=32&fontColor=ffffff&fontAlignY=40&desc=PYTHON%20%E2%80%A2%20FLASK%20%E2%80%A2%20API%20ENGINEERING&descSize=13&descAlignY=60&animation=fadeIn&color=0:24100c,35:f97316,70:ec4899,100:fbbf24&stroke=f97316&strokeWidth=1" width="100%" alt="INDIAN FOOD // RECIPE API"/>

[![SOURCE](https://img.shields.io/badge/SOURCE%20CODE-0b1020?style=for-the-badge&logo=github&logoColor=fbbf24)](https://github.com/rahulbonkur/indian-food-recipes) &nbsp; [![ENGINEER](https://img.shields.io/badge/ENGINEER-RAHUL%20BONKUR-111827?style=for-the-badge&logo=github&logoColor=f97316)](https://github.com/rahulbonkur)

</div>

---

![Python](https://img.shields.io/badge/Python-3.x-3776AB?logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Framework-Flask-000000?logo=flask&logoColor=white)
![Status](https://img.shields.io/badge/Project-Learning%20Project-blue)

A lightweight Flask application that shares simple Indian recipes with ingredients, preparation steps, cooking time and difficulty. The initial collection focuses on approachable everyday meals.

## Features

- Browse the recipe collection from a web page.
- Retrieve all recipes through a JSON API.
- Get a random recipe suggestion.
- View ingredients, cooking time, difficulty and preparation steps.

## API endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Recipe home page |
| GET | `/api/recipes` | Return the recipe collection as JSON |
| GET | `/api/random` | Return one randomly selected recipe |

## Technology

- Python
- Flask
- HTML templates
- JSON responses
- Gunicorn (included in requirements for production serving)

## Run locally

```bash
git clone https://github.com/rahulbonkur/indian-food-recipes.git
cd indian-food-recipes

python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate

pip install -r requirements.txt
python app.py
```

Open `http://127.0.0.1:5000` in your browser.

## Try the API

```bash
curl http://127.0.0.1:5000/api/recipes
curl http://127.0.0.1:5000/api/random
```

## Current recipe collection

<details>
<summary>Browse included recipes</summary>

- Quick Maggi
- Simple Dal Rice
- Egg Bhurji
- Aloo Paratha
- Paneer Bhurji
- Chole
- Rajma
- Poha
- Rava Upma
- Moong Dal Khichdi

</details>

## Project structure

```text
.
├── app.py
├── requirements.txt
└── templates/
    └── index.html
```

---
Maintained by **Rahul Bonkur**.
