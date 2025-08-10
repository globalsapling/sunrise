#!/usr/bin/env python3

import requests
import sys
from datetime import datetime
import argparse
import warnings
import urllib3

# Suppress all urllib3 warnings
urllib3.disable_warnings()
warnings.filterwarnings('ignore')

def get_location_from_ip():
    try:
        with warnings.catch_warnings():
            warnings.simplefilter("ignore")
            response = requests.get('http://ip-api.com/json/', timeout=5)
            data = response.json()
            return data.get('lat'), data.get('lon'), f"{data.get('city')}, {data.get('country')}"
    except:
        return None, None, None

def get_sunrise_sunset(lat, lng, date=None):
    url = "https://api.sunrise-sunset.org/json"
    params = {
        'lat': lat,
        'lng': lng,
        'formatted': 0
    }
    
    if date:
        params['date'] = date
        
    try:
        with warnings.catch_warnings():
            warnings.simplefilter("ignore")
            response = requests.get(url, params=params, timeout=10)
            data = response.json()
            
            if data['status'] == 'OK':
                return data['results']
            else:
                return None
    except:
        return None

def format_time(utc_time_str):
    try:
        utc_time = datetime.fromisoformat(utc_time_str.replace('Z', '+00:00'))
        local_time = utc_time.astimezone()
        return local_time.strftime('%I:%M %p')
    except:
        return utc_time_str

def get_city_coords(city_name):
    """Get coordinates for predefined cities"""
    cities = {
        'vancouver': (49.2827, -123.1207),
        'yvr': (49.2827, -123.1207),
        'blr': (12.9716, 77.5946),
        'bangalore': (12.9716, 77.5946),
        'nyc': (40.7128, -74.0060),
        'sf': (37.7749, -122.4194),
        'london': (51.5074, -0.1278),
        'tokyo': (35.6762, 139.6503),
        'sydney': (-33.8688, 151.2093),
        'paris': (48.8566, 2.3522),
        'mumbai': (19.0760, 72.8777)
    }
    return cities.get(city_name.lower())

def main():
    parser = argparse.ArgumentParser(description='Get sunrise and sunset times')
    parser.add_argument('--lat', type=float, help='Latitude')
    parser.add_argument('--lng', type=float, help='Longitude')
    parser.add_argument('--date', help='Date (YYYY-MM-DD format, optional)')
    parser.add_argument('--vancouver', action='store_true', help='Vancouver, Canada')
    parser.add_argument('--yvr', action='store_true', help='Vancouver, Canada')
    parser.add_argument('--blr', action='store_true', help='Bangalore, India')
    parser.add_argument('--nyc', action='store_true', help='New York City')
    parser.add_argument('--sf', action='store_true', help='San Francisco')
    parser.add_argument('--london', action='store_true', help='London, UK')
    parser.add_argument('--tokyo', action='store_true', help='Tokyo, Japan')
    parser.add_argument('--sydney', action='store_true', help='Sydney, Australia')
    parser.add_argument('--paris', action='store_true', help='Paris, France')
    parser.add_argument('--mumbai', action='store_true', help='Mumbai, India')
    
    args = parser.parse_args()
    
    # Check for city flags
    city_flags = ['vancouver', 'yvr', 'blr', 'nyc', 'sf', 'london', 'tokyo', 'sydney', 'paris', 'mumbai']
    selected_city = None
    for city in city_flags:
        if getattr(args, city):
            selected_city = city
            break
    
    if args.lat is not None and args.lng is not None:
        lat, lng = args.lat, args.lng
    elif selected_city:
        coords = get_city_coords(selected_city)
        if coords:
            lat, lng = coords
        else:
            print("error: city not found")
            sys.exit(1)
    else:
        lat, lng, _ = get_location_from_ip()
        if lat is None or lng is None:
            print("error: location not found")
            sys.exit(1)
    
    data = get_sunrise_sunset(lat, lng, args.date)
    
    if data:
        sunrise = format_time(data['sunrise'])
        sunset = format_time(data['sunset'])
        print(f"☀️ {sunrise} | 🌙 {sunset}")
    else:
        print("error: api failed")
        sys.exit(1)

if __name__ == "__main__":
    main()