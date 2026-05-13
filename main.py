#!/usr/bin/env python3
import requests, sys

GEO = "https://geocoding-api.open-meteo.com/v1/search"
WX  = "https://api.open-meteo.com/v1/forecast"

CODES = {0:"Céu limpo",1:"Principalmente limpo",2:"Parcialmente nublado",3:"Nublado",
         45:"Névoa",51:"Garoa leve",61:"Chuva leve",71:"Neve leve",80:"Pancadas leves",
         95:"Tempestade",99:"Tempestade com granizo"}

def cidade_coords(nome):
    r = requests.get(GEO, params={"name":nome,"count":1,"language":"pt"}, timeout=8)
    res = r.json().get("results")
    if not res: raise ValueError("Cidade não encontrada")
    return res[0]["name"], res[0]["latitude"], res[0]["longitude"]

def previsao(lat, lon):
    params = {"latitude":lat,"longitude":lon,"current_weather":True,
              "daily":"temperature_2m_max,temperature_2m_min,weathercode",
              "timezone":"auto","forecast_days":5}
    return requests.get(WX, params=params, timeout=8).json()

def main():
    cidade = input("Digite o nome da cidade: ").strip() or "São Paulo"
    try:
        nome, lat, lon = cidade_coords(cidade)
        data = previsao(lat, lon)
        cw = data["current_weather"]
        print(f"\n📍 {nome}  {lat:.2f}°, {lon:.2f}°")
        print(f"🌡  Agora: {cw['temperature']}°C  💨 {cw['windspeed']} km/h")
        print(f"☁  {CODES.get(cw['weathercode'],'—')}\n")
        print("Previsão 5 dias:")
        for d,mx,mn,cd in zip(data["daily"]["time"],
                               data["daily"]["temperature_2m_max"],
                               data["daily"]["temperature_2m_min"],
                               data["daily"]["weathercode"]):
            print(f"  {d}  {mn}°↓ {mx}°↑  {CODES.get(cd,'—')}")
    except Exception as e:
        print(f"Erro: {e}"); sys.exit(1)

if __name__ == "__main__":
    main()
