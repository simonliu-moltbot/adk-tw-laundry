import requests
import json
from typing import Dict, Any, Optional

def get_laundry_advice(location: str = "Taipei") -> str:
    """
    Checks the current weather conditions for a specific location in Taiwan (or elsewhere)
    and provides a recommendation on whether it is suitable for outdoor laundry drying.

    Args:
        location: The name of the city or district (e.g., 'Taipei', 'Kaohsi', 'Tainan').
                  Defaults to 'Taipei'.

    Returns:
        A string containing the weather summary and a recommendation (Suitable/Not Suitable).
    """
    try:
        # Use wttr.in for weather data (no API key required)
        url = f"https://wttr.in/{location}?format=j1"
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        data = response.json()

        current = data['current_condition'][0]
        
        # Extract key metrics
        temp_c = int(current.get('temp_C', 25))
        humidity = int(current.get('humidity', 80))
        weather_desc = current.get('weatherDesc', [{'value': 'Unknown'}])[0]['value']
        precip_mm = float(current.get('precipMM', 0.0))
        
        # Logic for Laundry Suitability
        suitability = "Unknown"
        reason = ""

        if precip_mm > 0.5 or "rain" in weather_desc.lower() or "drizzle" in weather_desc.lower():
            suitability = "Not Suitable (不適合)"
            reason = "It is raining or there is a high chance of rain."
        elif humidity > 80:
            suitability = "Poor (不佳)"
            reason = "Humidity is very high (>80%), clothes will take a long time to dry."
        elif humidity > 70:
            suitability = "Fair (尚可)"
            reason = "Humidity is slightly high, but acceptable if it's windy or sunny."
        else:
            suitability = "Excellent (非常適合)"
            reason = "Humidity is low and conditions are dry."

        # Format the output
        report = (
            f"🧺 **Laundry Index for {location} (洗衣指數)**\n"
            f"- **Rating**: {suitability}\n"
            f"- **Reason**: {reason}\n"
            f"- **Current Weather**: {weather_desc}, {temp_c}°C\n"
            f"- **Humidity**: {humidity}%\n"
            f"- **Precipitation**: {precip_mm}mm\n"
        )
        return report

    except Exception as e:
        return f"Error fetching weather data for {location}: {str(e)}"

# For testing
if __name__ == "__main__":
    print(get_laundry_advice("Taipei"))
