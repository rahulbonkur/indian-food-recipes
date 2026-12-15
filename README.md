<div align="center">

<img src="./assets/project-cover.svg" width="100%" alt="Recipe API platform"/>

[ PROJECT OVERVIEW ](./) &nbsp; · &nbsp; [ SOURCE CODE ](https://github.com/rahulbonkur/indian-food-recipes) &nbsp; · &nbsp; [ AUTHOR ](https://github.com/rahulbonkur)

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


---

<div align="center">

<img src="./assets/project-footer.svg" width="100%" alt="Application engineering footer"/>

</div>
