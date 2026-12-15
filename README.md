<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&height=260&section=header&text=INDIAN%20FOOD%20%2F%2F%20RECIPE%20API&fontSize=34&fontColor=ffffff&fontAlignY=38&desc=PYTHON%20%20%E2%80%A2%20%20FLASK%20%20%E2%80%A2%20%20API%20ENGINEERING&descSize=14&descAlignY=58&animation=twinkling&color=0:050816,18:fb7185,48:f97316,78:a78bfa,100:090b1a&stroke=fb7185&strokeWidth=2" width="100%" alt="INDIAN FOOD // RECIPE API"/>

<img src="https://readme-typing-svg.demolab.com?font=JetBrains+Mono&weight=600&size=16&duration=2800&pause=900&color=fb7185&center=true&vCenter=true&width=760&lines=PYTHON%20%20%E2%80%A2%20%20FLASK%20%20%E2%80%A2%20%20API%20ENGINEERING" alt="Animated project tagline"/>

[![GitHub](https://img.shields.io/badge/OPEN%20SOURCE-0B1020?style=for-the-badge&logo=github&logoColor=white)](https://github.com/rahulbonkur/indian-food-recipes) [![Profile](https://img.shields.io/badge/ENGINEER-RAHUL%20BONKUR-111827?style=for-the-badge&logo=github&logoColor=fb7185)](https://github.com/rahulbonkur)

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
