import requests


class Weather:
    def __init__(self, cityl):
        self.city = cityl
        self.data = None
        self.latitude = None
        self.longitude = None

    def geocode(self):
        for attempt in range(1):
            try:
                url = "https://geocoding-api.open-meteo.com/v1/search"
                params = {
                    "name": self.city,
                    "count": 1,
                    "language": "fr"
                }
                response = requests.get(url, params=params, timeout=15)  # +5s
                response.raise_for_status()
                data = response.json()

                if "results" in data and data["results"]:
                    self.latitude = data["results"][0]["latitude"]
                    self.longitude = data["results"][0]["longitude"]
                    return True
                else:
                    print('Ville introuvable')
                    return False
            except requests.exceptions.RequestException as err:
                print(f'Erreur géocodage : {err}')
                return False
        return None

    def api(self):
        if self.latitude is None or self.longitude is None:
            if not self.geocode():
                return False

        try:
            url = "https://api.open-meteo.com/v1/forecast"
            params = {
                "latitude": self.latitude,
                "longitude": self.longitude,
                "current": "temperature_2m,is_day,precipitation",  # Temps réel
                "hourly": "temperature_2m",
                "timezone": "auto"
            }
            response = requests.get(url, params=params, timeout=15)
            response.raise_for_status()
            self.data = response.json()
            return True
        except requests.exceptions.RequestException as err:
            print("Erreur :", err)
            return False

    def current_weather(self):
        if not self.data:
            return "Aucune donnée."

        current = self.data.get("current", {})
        temp = current.get("temperature_2m", "N/A")
        precip = current.get("precipitation", 0)
        is_day = "☀️ Jour" if current.get("is_day") else "🌙 Nuit"

        return f"🌤️ {temp} °C | Pluie: {precip}mm | {is_day}"




if __name__ == "__main__":
    while True:
        city = input("Ville (quit) : ").strip()
        if city.lower() in ['quit', 'q']:
            break

        meteo = Weather(city)
        if meteo.api():
            print(f"\n{meteo.current_weather()}\n")  # TEMPS RÉEL EN HAUT
        print("-" * 50)

