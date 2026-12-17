
# Weather Dashboard

## 1. Project Description

The Weather Dashboard is a Python application developed using Flet. It displays current weather information for selected cities in South Africa.

The application retrieves live weather information from the Open-Meteo API and presents it through a simple graphical user interface.

## 2. Features

- Displays current weather conditions.
- Supports three South African cities:
  - Durban
  - Johannesburg
  - Cape Town
- Displays the current temperature in degrees Celsius.
- Displays a weather description and corresponding icon.
- Allows users to refresh weather information.
- Updates the displayed information when a different city is selected.
- Displays a loading message while retrieving weather information.
- Provides error handling when weather information cannot be retrieved.
- Displays the date and time of the last successful update.

## 3. Technologies Used

- Python
- Flet
- Requests
- Open-Meteo API

## 4. Project Structure

```text
weather_dashboard/
│
├── main.py
├── models.py
├── requirements.txt
├── README.md
└── .gitignore
```

## 5. Installation

### Prerequisites

- Python installed on your computer.
- An active internet connection.

### Install Dependencies

Open a terminal in the project directory and run:

```bash
python -m pip install -r requirements.txt
```

## 6. Running the Application

Run the following command from the project directory:

```bash
python main.py
```

The Weather Dashboard application will open.

## 7. Weather Data Source

This application uses the Open-Meteo API:

https://open-meteo.com/

The API provides current weather information using the selected city's geographical coordinates.

## 8. Error Handling

The application handles network connection errors and invalid or incomplete weather data.

When a request fails, an error message is displayed. The message disappears after a subsequent successful weather request.

A loading message is displayed while the application retrieves weather information.

## 9. Author

Developed as part of the FNB App Academy Python Mobile and Web Application Development course.
