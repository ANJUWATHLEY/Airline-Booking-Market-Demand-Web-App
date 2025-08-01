Airline Booking Market Demand Web App

This Django-based web application analyzes and visualizes airline booking trends using publicly available flight data. It is designed to help businesses monitor market demand patterns, popular routes, pricing fluctuations, and high-demand travel periods.

Features

Live flight data integration using the AviationStack API

Real-time insights including:

Most popular flight routes

Minimum, maximum, and average ticket prices

High-demand travel dates

Interactive charts using Chart.js

Filter options for searching by origin, destination, and flight status

Simple, clean user interface for easy interpretation

Technologies Used

Python

Django

Pandas (for data processing)

Chart.js (for visualizations)

HTML/CSS (frontend layout)

How to Run the Project

Clone the Repository

git clone https://github.com/ANJUWATHLEY/Airline-Booking-Market-Demand-Web-App.git
cd airline-demand-insights

Create and Activate Virtual Environment

python -m venv venv
venv\Scripts\activate (for Windows)

Install Dependencies

pip install -r requirements.txt

Add Your API Key

In the views.py file, replace the placeholder with your AviationStack API key:

api_key = "your_api_key_here"

You can register for a free API key at: https://aviationstack.com/

Run the Development Server

python manage.py runserver
Then open your browser and go to:
http://localhost:8000

Project Structure

airline-demand-insights/
├── flights/
│ ├── templates/
│ │ └── index.html
│ └── views.py
├── airline_demand/
├── static/
├── manage.py
└── requirements.txt

Setup Notes

Ensure you have Python 3.8 or above installed

No database setup needed (live data only)

Uses free tier of the AviationStack API (limited to 100 results)

Future Improvements

Add pagination for large data sets

Store historical flight data for trend tracking

Add user authentication and login

Deploy to a live server for external access

Author

This project was developed independently by Anju Wathley as part of a test task.
It is intended to demonstrate skills in Python, Django, API integration, data processing, and web UI development.
