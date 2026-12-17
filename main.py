import requests
import flet as ft
from datetime import datetime

from models import WEATHER_CODES, WEATHER_ICONS, Weather


API_URL = "https://api.open-meteo.com/v1/forecast"

CITY_COORDINATES = {
    "Durban": (-29.8587, 31.0218),
    "Johannesburg": (-26.2041, 28.0473),
    "Cape Town": (-33.9249, 18.4241),
}


def get_weather(city):
    latitude, longitude = CITY_COORDINATES[city]

    parameters = {
        "latitude": latitude,
        "longitude": longitude,
        "current": "temperature_2m,weather_code",
        "timezone": "Africa/Johannesburg"
    }

    try:
        response = requests.get(
            API_URL,
            params=parameters,
            timeout=10
        )
        response.raise_for_status()

        weather_data = response.json()

        temperature = weather_data["current"]["temperature_2m"]
        weather_code = weather_data["current"]["weather_code"]

        description = WEATHER_CODES.get(
            weather_code, "Unknown conditions"
        )
        icon = WEATHER_ICONS.get(weather_code, "🌡️")

        return Weather(
            city,
            latitude,
            longitude,
            temperature,
            weather_code,
            description
        ), icon

    except requests.exceptions.RequestException as error:
        print("Unable to retrieve weather data:", error)
        return None, None

    except (KeyError, TypeError, ValueError) as error:
        print("Invalid weather data received:", error)
        return None, None


def main(page: ft.Page):

    page.title = "Weather Dashboard"
    page.bgcolor = ft.Colors.BLUE_GREY_900
    page.padding = 30
    page.window.width = 450
    page.window.height = 700
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    page.scroll = ft.ScrollMode.AUTO

    heading = ft.Text(
        "WEATHER DASHBOARD",
        size=32,
        weight=ft.FontWeight.BOLD,
        color=ft.Colors.WHITE,
        text_align=ft.TextAlign.CENTER
    )

    city_heading = ft.Text(
        "Current weather conditions for Durban",
        size=16,
        color=ft.Colors.WHITE,
        text_align=ft.TextAlign.CENTER
    )

    city_dropdown = ft.Dropdown(
        label="SELECT YOUR CITY",
        options=[
            ft.dropdown.Option("Durban"),
            ft.dropdown.Option("Johannesburg"),
            ft.dropdown.Option("Cape Town")
        ],
        value="Durban",
        width=300,
        text_size=18,
        label_style=ft.TextStyle(
            color=ft.Colors.WHITE,
            size=16
        ),
        border_color=ft.Colors.WHITE,
        focused_border_color=ft.Colors.AMBER,
        color=ft.Colors.WHITE
    )

    city_name_text = ft.Text(
        "DURBAN",
        size=20,
        weight=ft.FontWeight.BOLD,
        color=ft.Colors.BLUE_GREY_900
    )

    weather_icon = ft.Text(
        "🌤️",
        size=60,
        text_align=ft.TextAlign.CENTER
    )

    temperature_text = ft.Text(
        "--°C",
        size=38,
        weight=ft.FontWeight.BOLD,
        color=ft.Colors.BLUE_GREY_900,
        text_align=ft.TextAlign.CENTER,
        width=300
    )

    conditions_text = ft.Text(
        "Weather conditions will appear here.",
        size=18,
        color=ft.Colors.BLUE_GREY_700,
        text_align=ft.TextAlign.CENTER
    )

    loading_text = ft.Text(
        "Loading weather...",
        size=14,
        color=ft.Colors.BLUE_GREY_700,
        text_align=ft.TextAlign.CENTER,
        visible=False
    )

    updated_text = ft.Text(
        "Last updated: Not yet loaded",
        size=13,
        color=ft.Colors.WHITE,
        text_align=ft.TextAlign.CENTER
    )

    error_text = ft.Text(
        "",
        size=14,
        color=ft.Colors.BLUE_GREY_200,
        text_align=ft.TextAlign.CENTER,
        visible=False
    )

    def refresh_weather(e=None):

        selected_city = city_dropdown.value

        city_heading.value = (
            f"Current weather conditions for {selected_city}"
        )

        # Hide previous errors and show loading
        error_text.value = ""
        error_text.visible = False

        loading_text.value = "Loading weather..."
        loading_text.visible = True

        refresh_button.disabled = True
        page.update()

        weather, icon = get_weather(selected_city)

        if weather is not None:

            city_name_text.value = weather.city.upper()

            temperature_text.value = (
                f"Temperature:\n{weather.temperature} °C"
            )

            conditions_text.value = weather.conditions
            weather_icon.value = icon

            updated_text.value = (
                "Last updated: "
                + datetime.now().astimezone().strftime(
                    "%d %b %Y, %H:%M"
                )
            )

            # Successful request: keep error hidden
            error_text.value = ""
            error_text.visible = False

        else:

            # Failed request: show error
            error_text.value = (
                "Unable to retrieve weather data. "
                "Please check your internet connection and try again."
            )
            error_text.visible = True

        # Loading ends whether request succeeds or fails
        loading_text.value = ""
        loading_text.visible = False

        refresh_button.disabled = False
        page.update()

    refresh_button = ft.ElevatedButton(
        text="Refresh Weather",
        icon=ft.Icons.REFRESH,
        on_click=refresh_weather
    )

    city_dropdown.on_change = refresh_weather

    weather_card = ft.Container(
        content=ft.Column(
            controls=[
                city_name_text,
                weather_icon,
                temperature_text,
                conditions_text,
                loading_text,
                refresh_button
            ],
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            spacing=12
        ),
        bgcolor=ft.Colors.WHITE,
        padding=25,
        width=350,
        border_radius=15
    )

    page.add(
        ft.Column(
            controls=[
                heading,
                city_dropdown,
                city_heading,
                weather_card,
                updated_text,
                error_text
            ],
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            spacing=20
        )
    )

    refresh_weather()


if __name__ == "__main__":
    ft.app(target=main)