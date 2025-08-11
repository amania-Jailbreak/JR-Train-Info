import requests
from datetime import datetime


class YahooTransitAPI:
    BASE_URL = "https://navi-transit.yahooapis.jp/v3/"
    APP_ID = "Yahoo AppID:dj00aiZpPUVkd3FZTVJFZHhWNCZzPWNvbnN1bWVyc2VjcmV0Jng9N2E-"

    def __init__(self):
        pass

    def navi_search(self, start, end, time=None, results=6, detail="full"):
        if time is None:
            time = datetime.now()
        time_str = time.strftime("%Y%m%d%H%M")
        endpoint = f"{self.BASE_URL}naviSearch"
        query = {
            "date": time_str,
            "type": 1,
            "output": "json",
            "from": start,
            "results": results,
            "to": end,
            "detail": detail,
        }
        headers = {"User-Agent": self.APP_ID}
        response = requests.get(endpoint, params=query, headers=headers)
        response.raise_for_status()
        return response.json()

    @staticmethod
    def format_time(s):
        try:
            return datetime.strptime(s, "%Y%m%d%H%M").strftime("%H:%M")
        except:
            return s or "?"

    @staticmethod
    def extract_station_names(api_response):
        stations = api_response.get("Dictionary", {}).get("Station", [])
        start_station = stations[0]["Name"] if stations else "?"
        end_station = stations[-1]["Name"] if stations else "?"
        return start_station, end_station

    @staticmethod
    def extract_route_edges(api_response):
        return [
            feature.get("RouteInfo", {}).get("Edge", [])
            for feature in api_response.get("Feature", [])
        ]

    @staticmethod
    def extract_prices(api_response):
        return [
            feature.get("RouteInfo", {}).get("Property", {}).get("Price", [])
            for feature in api_response.get("Feature", [])
        ]

    @staticmethod
    def extract_charge_prices(api_response):
        return [
            feature.get("RouteInfo", {}).get("Property", {}).get("ChargePrice", [])
            for feature in api_response.get("Feature", [])
        ]
