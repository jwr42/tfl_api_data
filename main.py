import pandas as pd
import requests

response = requests.get("https://api.tfl.gov.uk/AirQuality/")

if response.ok:
    data = response.json()
    df = pd.json_normalize(data['currentForecast'][1])
    print(f"London Air Quality forecast: {df['forecastSummary'][0]}")

else: 
    print(f"Error: Status Code {response.status_code}")

