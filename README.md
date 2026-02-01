# Chemical Equipment Parameter Visualizer

## Project Overview
This project is a hybrid application consisting of a Django backend and a Python PyQt5 desktop application.
It allows users to upload a CSV file containing chemical equipment data and performs data analysis and visualization.

The Django backend processes the CSV file using Pandas and returns analytical results through an API.
The desktop application consumes this API and displays the results along with a bar chart.

---

## Tech Stack
- Python
- Django
- Pandas
- PyQt5
- Matplotlib
- SQLite

---

## Features
- Upload CSV file
- Calculate total equipment count
- Calculate average flowrate, pressure, and temperature
- Equipment type distribution
- Bar chart visualization
- Desktop application connected to backend API

---

## How to Run the Project

python manage.py runserver

### Backend
python desktop_app.py

---

## Output
- Displays analyzed values in desktop application
- Shows equipment type distribution chart

---

## Author
Anshika Yadav

