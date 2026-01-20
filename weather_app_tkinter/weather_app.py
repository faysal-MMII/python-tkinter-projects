import tkinter as tk
from tkinter import ttk, messagebox
import requests
from datetime import datetime

class WeatherApp:
    def __init__(self, root):
        self.root = root
        self.root.title("🌤️ Weather App")
        self.root.geometry("600x700")
        self.root.resizable(False, False)
        
        # Configure style
        self.style = ttk.Style()
        self.style.theme_use('clam')
        
        self.create_widgets()
    
    def create_widgets(self):
        """Create all widgets"""
        # Main frame
        main_frame = ttk.Frame(self.root, padding="20")
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Title
        title_label = tk.Label(
            main_frame,
            text="🌤️ Weather App",
            font=("Arial", 24, "bold"),
            fg="#2196F3"
        )
        title_label.pack(pady=(0, 20))
        
        # Search frame
        search_frame = ttk.Frame(main_frame)
        search_frame.pack(fill=tk.X, pady=(0, 20))
        
        ttk.Label(search_frame, text="Enter City:", font=("Arial", 12)).pack(side=tk.LEFT, padx=(0, 10))
        
        self.city_entry = ttk.Entry(search_frame, font=("Arial", 12), width=25)
        self.city_entry.pack(side=tk.LEFT, padx=(0, 10))
        self.city_entry.bind('<Return>', lambda e: self.get_weather())
        
        search_btn = tk.Button(
            search_frame,
            text="🔍 Search",
            font=("Arial", 11, "bold"),
            bg="#4CAF50",
            fg="white",
            cursor="hand2",
            command=self.get_weather
        )
        search_btn.pack(side=tk.LEFT)
        
        # Current weather frame
        self.current_frame = tk.Frame(main_frame, bg="#E3F2FD", relief=tk.RIDGE, bd=2)
        self.current_frame.pack(fill=tk.BOTH, pady=(0, 20))
        
        # City name
        self.city_label = tk.Label(
            self.current_frame,
            text="Search for a city",
            font=("Arial", 20, "bold"),
            bg="#E3F2FD"
        )
        self.city_label.pack(pady=(20, 5))
        
        # Date/Time
        self.datetime_label = tk.Label(
            self.current_frame,
            text="",
            font=("Arial", 11),
            bg="#E3F2FD",
            fg="#666"
        )
        self.datetime_label.pack(pady=(0, 10))
        
        # Weather icon (emoji)
        self.weather_icon = tk.Label(
            self.current_frame,
            text="",
            font=("Arial", 60),
            bg="#E3F2FD"
        )
        self.weather_icon.pack(pady=(10, 10))
        
        # Temperature
        self.temp_label = tk.Label(
            self.current_frame,
            text="",
            font=("Arial", 36, "bold"),
            bg="#E3F2FD"
        )
        self.temp_label.pack(pady=(0, 5))
        
        # Description
        self.desc_label = tk.Label(
            self.current_frame,
            text="",
            font=("Arial", 14),
            bg="#E3F2FD",
            fg="#555"
        )
        self.desc_label.pack(pady=(0, 10))
        
        # Details frame
        details_frame = tk.Frame(self.current_frame, bg="#E3F2FD")
        details_frame.pack(pady=(10, 20))
        
        # Feels like
        self.feels_label = tk.Label(
            details_frame,
            text="",
            font=("Arial", 11),
            bg="#E3F2FD"
        )
        self.feels_label.grid(row=0, column=0, padx=20, pady=5)
        
        # Humidity
        self.humidity_label = tk.Label(
            details_frame,
            text="",
            font=("Arial", 11),
            bg="#E3F2FD"
        )
        self.humidity_label.grid(row=0, column=1, padx=20, pady=5)
        
        # Wind
        self.wind_label = tk.Label(
            details_frame,
            text="",
            font=("Arial", 11),
            bg="#E3F2FD"
        )
        self.wind_label.grid(row=1, column=0, padx=20, pady=5)
        
        # Pressure
        self.pressure_label = tk.Label(
            details_frame,
            text="",
            font=("Arial", 11),
            bg="#E3F2FD"
        )
        self.pressure_label.grid(row=1, column=1, padx=20, pady=5)
        
        # Forecast label
        forecast_title = tk.Label(
            main_frame,
            text="5-Day Forecast",
            font=("Arial", 16, "bold"),
            fg="#2196F3"
        )
        forecast_title.pack(pady=(0, 10))
        
        # Forecast frame
        self.forecast_frame = tk.Frame(main_frame, bg="#F5F5F5")
        self.forecast_frame.pack(fill=tk.BOTH, expand=True)
        
        # Create 5 forecast cards
        self.forecast_cards = []
        for i in range(5):
            card = tk.Frame(self.forecast_frame, bg="white", relief=tk.RIDGE, bd=1)
            card.grid(row=0, column=i, padx=5, pady=5, sticky="nsew")
            
            day_label = tk.Label(card, text="", font=("Arial", 10, "bold"), bg="white")
            day_label.pack(pady=(10, 5))
            
            icon_label = tk.Label(card, text="", font=("Arial", 30), bg="white")
            icon_label.pack(pady=5)
            
            temp_label = tk.Label(card, text="", font=("Arial", 11), bg="white")
            temp_label.pack(pady=(5, 10))
            
            self.forecast_cards.append({
                'frame': card,
                'day': day_label,
                'icon': icon_label,
                'temp': temp_label
            })
        
        # Configure grid weights
        for i in range(5):
            self.forecast_frame.columnconfigure(i, weight=1)
    
    def get_weather(self):
        """Fetch weather data from API"""
        city = self.city_entry.get().strip()
        
        if not city:
            messagebox.showwarning("Input Error", "Please enter a city name!")
            return
        
        try:
            # Using Open-Meteo Geocoding API to get coordinates
            geocoding_url = f"https://geocoding-api.open-meteo.com/v1/search?name={city}&count=1&language=en&format=json"
            geo_response = requests.get(geocoding_url, timeout=5)
            geo_data = geo_response.json()
            
            if 'results' not in geo_data or len(geo_data['results']) == 0:
                messagebox.showerror("City Not Found", f"Could not find weather data for '{city}'")
                return
            
            # Get coordinates
            location = geo_data['results'][0]
            lat = location['latitude']
            lon = location['longitude']
            city_name = location['name']
            country = location.get('country', '')
            
            # Get current weather and forecast
            weather_url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current=temperature_2m,relative_humidity_2m,apparent_temperature,weather_code,wind_speed_10m,pressure_msl&daily=weather_code,temperature_2m_max,temperature_2m_min&timezone=auto"
            weather_response = requests.get(weather_url, timeout=5)
            weather_data = weather_response.json()
            
            # Update current weather
            self.update_current_weather(weather_data, city_name, country)
            
            # Update forecast
            self.update_forecast(weather_data)
            
        except requests.exceptions.Timeout:
            messagebox.showerror("Error", "Request timed out. Please try again.")
        except requests.exceptions.RequestException as e:
            messagebox.showerror("Error", f"Failed to fetch weather data:\n{str(e)}")
        except Exception as e:
            messagebox.showerror("Error", f"An error occurred:\n{str(e)}")
    
    def update_current_weather(self, data, city_name, country):
        """Update current weather display"""
        current = data['current']
        
        # Update city name
        self.city_label.config(text=f"{city_name}, {country}")
        
        # Update date/time
        now = datetime.now()
        self.datetime_label.config(text=now.strftime("%A, %B %d, %Y - %I:%M %p"))
        
        # Get weather icon
        weather_code = current['weather_code']
        icon = self.get_weather_icon(weather_code)
        self.weather_icon.config(text=icon)
        
        # Update temperature
        temp = current['temperature_2m']
        self.temp_label.config(text=f"{temp}°C")
        
        # Update description
        desc = self.get_weather_description(weather_code)
        self.desc_label.config(text=desc)
        
        # Update details
        feels_like = current['apparent_temperature']
        self.feels_label.config(text=f"Feels like: {feels_like}°C")
        
        humidity = current['relative_humidity_2m']
        self.humidity_label.config(text=f"💧 Humidity: {humidity}%")
        
        wind_speed = current['wind_speed_10m']
        self.wind_label.config(text=f"💨 Wind: {wind_speed} km/h")
        
        pressure = current['pressure_msl']
        self.pressure_label.config(text=f"🌡️ Pressure: {pressure} hPa")
    
    def update_forecast(self, data):
        """Update 5-day forecast"""
        daily = data['daily']
        
        for i in range(5):
            if i >= len(daily['time']):
                break
            
            # Parse date
            date_str = daily['time'][i]
            date_obj = datetime.strptime(date_str, "%Y-%m-%d")
            day_name = date_obj.strftime("%a")
            
            # Get weather icon
            weather_code = daily['weather_code'][i]
            icon = self.get_weather_icon(weather_code)
            
            # Get temperatures
            temp_max = daily['temperature_2m_max'][i]
            temp_min = daily['temperature_2m_min'][i]
            
            # Update card
            self.forecast_cards[i]['day'].config(text=day_name)
            self.forecast_cards[i]['icon'].config(text=icon)
            self.forecast_cards[i]['temp'].config(text=f"{temp_max}° / {temp_min}°")
    
    def get_weather_icon(self, code):
        """Get weather emoji based on WMO code"""
        # WMO Weather interpretation codes
        if code == 0:
            return "☀️"  # Clear sky
        elif code in [1, 2, 3]:
            return "⛅"  # Partly cloudy
        elif code in [45, 48]:
            return "🌫️"  # Fog
        elif code in [51, 53, 55, 56, 57]:
            return "🌦️"  # Drizzle
        elif code in [61, 63, 65, 66, 67]:
            return "🌧️"  # Rain
        elif code in [71, 73, 75, 77]:
            return "🌨️"  # Snow
        elif code in [80, 81, 82]:
            return "🌧️"  # Rain showers
        elif code in [85, 86]:
            return "🌨️"  # Snow showers
        elif code in [95, 96, 99]:
            return "⛈️"  # Thunderstorm
        else:
            return "🌤️"  # Default
    
    def get_weather_description(self, code):
        """Get weather description based on WMO code"""
        descriptions = {
            0: "Clear sky",
            1: "Mainly clear",
            2: "Partly cloudy",
            3: "Overcast",
            45: "Foggy",
            48: "Depositing rime fog",
            51: "Light drizzle",
            53: "Moderate drizzle",
            55: "Dense drizzle",
            61: "Slight rain",
            63: "Moderate rain",
            65: "Heavy rain",
            71: "Slight snow",
            73: "Moderate snow",
            75: "Heavy snow",
            80: "Slight rain showers",
            81: "Moderate rain showers",
            82: "Violent rain showers",
            85: "Slight snow showers",
            86: "Heavy snow showers",
            95: "Thunderstorm",
            96: "Thunderstorm with slight hail",
            99: "Thunderstorm with heavy hail"
        }
        return descriptions.get(code, "Unknown")

def main():
    root = tk.Tk()
    app = WeatherApp(root)
    root.mainloop()

if __name__ == "__main__":
    main()