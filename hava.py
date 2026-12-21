import requests

sehir= input("şehir: ")

geo_url = f"https://geocoding-api.open-meteo.com/v1/search?name={sehir}&count=1"
geo = requests.get(geo_url).json()

if "results" not in geo:
    print("Şehir bulunamadı.")
else:
    yer = geo["results"][0]
    enlem = yer["latitude"]
    boylam = yer["longitude"]

    url = f"https://api.open-meteo.com/v1/forecast?latitude={enlem}&longitude={boylam}&current_weather=true"
    hava = requests.get(url).json()["current_weather"]

    print(yer ["name"], "hava durumu")    
    print("Sıcaklık:", hava["temperature"], "°C")
    print("Rüzgar:", hava["windspeed"], "km/h")




