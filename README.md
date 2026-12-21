# Team Availability Tracker

## Project Description

A web application that tracks team members' availability using Flask and SQLite.

## Features

- Displays 7 sample team members.
- Shows each member as a card.
- Toggle availability between Available and Unavailable.
- Green cards for available members.
- Grey cards for unavailable members.
- Saves availability changes in SQLite.
- Displays the total available member count.
- Handles failed requests without changing the card incorrectly.
- Responsive design for mobile screens.

## Technologies Used

- Python
- Flask
- SQLite
- HTML
- CSS
- JavaScript

## Installation

1. Install dependencies:

   pip install -r requirements.txt

2. Run the application:

   python app.py

3. Open your browser:

   http://127.0.0.1:5000/

## Database

SQLite stores the team members and their availability status.
The database is created automatically when the application starts.