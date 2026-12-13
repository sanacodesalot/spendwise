# SpendWise

A web app for tracking personal expenses, with category totals and a spending chart.

**Live demo:** https://sanarasheed.pythonanywhere.com
![SpendWise screenshot](screenshot.png)

## Features
- Add and delete expenses
- Totals by category, calculated with SQL
- Doughnut chart of spending by category
- Data persists in a SQLite database

## Tech stack
Python, Flask, SQLite, Jinja templates, HTML/CSS, Chart.js

## Run locally
1. Clone the repo and open the folder
2. Create and activate a virtual environment
3. `pip install -r requirements.txt`
4. `python app.py`, then open http://127.0.0.1:5000

## What I learned
- Building routes and handling form submissions in Flask
- Designing a database table and writing parameterized SQL queries
- Passing data from Python to the browser for charts
- Using Git and GitHub, and deploying a web app

## Planned improvements
- User login so each person sees only their own expenses
- Monthly view and date filtering
- Spending prediction with scikit-learn