import sys
import requests

def get_weather(city: str):

    urlCityData = f"https://geocoding-api.open-meteo.com/v1/search?name={city}&count=1"
    response = requests.get(urlCityData)

    if response.status_code == 200:
        dados = response.json()
    else:
        print(f"Erro na requisição: {response.status_code}")
        return

    if "results" in dados and len(dados["results"]) > 0:
        lat = dados['results'][0]['latitude']
        lon = dados['results'][0]['longitude']
    else:
        print("Empty result of city data")
        return

    urlWeather = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current=temperature_2m"
    newResponse = requests.get(urlWeather)

    if newResponse.status_code == 200:
        newData = newResponse.json()
    else:
        print(f"Erro na requisição: {newResponse.status_code}")
        return

    country = dados['results'][0]["country"]
    temp = newData['current']['temperature_2m']
    temperature = newData['current_units']['temperature_2m']

    print(f"Current temperature in {city}, {country} is {temp} {temperature}")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python3 weather.py 'city name'")
        exit()
    name = sys.argv[1]
    get_weather(name)