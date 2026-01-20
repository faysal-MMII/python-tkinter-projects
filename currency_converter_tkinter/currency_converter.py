import tkinter as tk
from tkinter import ttk, messagebox
import requests
from datetime import datetime

class CurrencyConverter:
    def __init__(self, root):
        self.root = root
        self.root.title("💱 Currency Converter")
        self.root.geometry("500x600")
        self.root.resizable(False, False)
        self.root.configure(bg="#ECF0F1")
        
        # Exchange rates cache
        self.rates = {}
        self.base_currency = "USD"
        self.last_update = None
        
        # Popular currencies
        self.currencies = [
            "USD", "EUR", "GBP", "JPY", "AUD", "CAD", "CHF", "CNY",
            "INR", "MXN", "BRL", "ZAR", "RUB", "KRW", "SGD", "HKD",
            "NOK", "SEK", "DKK", "PLN", "THB", "IDR", "MYR", "PHP",
            "NZD", "TRY", "AED", "SAR", "NGN", "EGP"
        ]
        
        self.create_widgets()
        self.fetch_rates()
    
    def create_widgets(self):
        """Create all widgets"""
        # Title frame
        title_frame = tk.Frame(self.root, bg="#3498DB", height=80)
        title_frame.pack(fill=tk.X)
        title_frame.pack_propagate(False)
        
        title_label = tk.Label(
            title_frame,
            text="💱 Currency Converter",
            font=("Arial", 24, "bold"),
            bg="#3498DB",
            fg="white"
        )
        title_label.pack(expand=True)
        
        # Main content frame
        content_frame = tk.Frame(self.root, bg="#ECF0F1")
        content_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        # Amount input section
        amount_frame = tk.Frame(content_frame, bg="#ECF0F1")
        amount_frame.pack(fill=tk.X, pady=(0, 20))
        
        amount_label = tk.Label(
            amount_frame,
            text="Amount:",
            font=("Arial", 14),
            bg="#ECF0F1"
        )
        amount_label.pack(anchor="w", pady=(0, 5))
        
        self.amount_entry = tk.Entry(
            amount_frame,
            font=("Arial", 18),
            bd=2,
            relief=tk.SOLID,
            justify="right"
        )
        self.amount_entry.pack(fill=tk.X, ipady=10)
        self.amount_entry.insert(0, "1")
        self.amount_entry.bind('<KeyRelease>', lambda e: self.convert_currency())
        
        # From currency section
        from_frame = tk.Frame(content_frame, bg="white", relief=tk.RAISED, bd=2)
        from_frame.pack(fill=tk.X, pady=(0, 10))
        
        from_label = tk.Label(
            from_frame,
            text="From:",
            font=("Arial", 12, "bold"),
            bg="white"
        )
        from_label.pack(anchor="w", padx=15, pady=(10, 5))
        
        self.from_combo = ttk.Combobox(
            from_frame,
            values=self.currencies,
            font=("Arial", 16),
            state="readonly",
            width=10
        )
        self.from_combo.set("USD")
        self.from_combo.pack(anchor="w", padx=15, pady=(0, 10))
        self.from_combo.bind('<<ComboboxSelected>>', lambda e: self.convert_currency())
        
        # Swap button
        swap_frame = tk.Frame(content_frame, bg="#ECF0F1")
        swap_frame.pack(pady=10)
        
        swap_btn = tk.Button(
            swap_frame,
            text="⇅",
            font=("Arial", 24, "bold"),
            bg="#9B59B6",
            fg="white",
            cursor="hand2",
            command=self.swap_currencies,
            width=3,
            height=1,
            relief=tk.FLAT
        )
        swap_btn.pack()
        
        # To currency section
        to_frame = tk.Frame(content_frame, bg="white", relief=tk.RAISED, bd=2)
        to_frame.pack(fill=tk.X, pady=(0, 20))
        
        to_label = tk.Label(
            to_frame,
            text="To:",
            font=("Arial", 12, "bold"),
            bg="white"
        )
        to_label.pack(anchor="w", padx=15, pady=(10, 5))
        
        self.to_combo = ttk.Combobox(
            to_frame,
            values=self.currencies,
            font=("Arial", 16),
            state="readonly",
            width=10
        )
        self.to_combo.set("EUR")
        self.to_combo.pack(anchor="w", padx=15, pady=(0, 10))
        self.to_combo.bind('<<ComboboxSelected>>', lambda e: self.convert_currency())
        
        # Result section
        result_frame = tk.Frame(content_frame, bg="#2ECC71", relief=tk.RAISED, bd=3)
        result_frame.pack(fill=tk.X, pady=(0, 20))
        
        result_title = tk.Label(
            result_frame,
            text="Converted Amount:",
            font=("Arial", 12, "bold"),
            bg="#2ECC71",
            fg="white"
        )
        result_title.pack(pady=(15, 5))
        
        self.result_label = tk.Label(
            result_frame,
            text="0.00",
            font=("Arial", 28, "bold"),
            bg="#2ECC71",
            fg="white"
        )
        self.result_label.pack(pady=(0, 15))
        
        # Exchange rate display
        self.rate_label = tk.Label(
            content_frame,
            text="",
            font=("Arial", 11),
            bg="#ECF0F1",
            fg="#7F8C8D"
        )
        self.rate_label.pack(pady=(0, 10))
        
        # Convert button
        convert_btn = tk.Button(
            content_frame,
            text="🔄 Convert",
            font=("Arial", 14, "bold"),
            bg="#3498DB",
            fg="white",
            cursor="hand2",
            command=self.convert_currency,
            relief=tk.FLAT,
            padx=20,
            pady=10
        )
        convert_btn.pack(pady=(0, 20))
        
        # Last update info
        self.update_label = tk.Label(
            content_frame,
            text="",
            font=("Arial", 9),
            bg="#ECF0F1",
            fg="#95A5A6"
        )
        self.update_label.pack()
    
    def fetch_rates(self):
        """Fetch exchange rates from API"""
        try:
            # Using ExchangeRate-API (free, no API key needed)
            url = f"https://open.er-api.com/v6/latest/{self.base_currency}"
            response = requests.get(url, timeout=5)
            data = response.json()
            
            if data['result'] == 'success':
                self.rates = data['rates']
                self.last_update = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                self.update_label.config(text=f"Last updated: {self.last_update}")
                messagebox.showinfo("Success", "Exchange rates loaded successfully!")
            else:
                messagebox.showerror("Error", "Failed to fetch exchange rates")
                
        except requests.exceptions.Timeout:
            messagebox.showerror("Error", "Request timed out. Please check your internet connection.")
        except requests.exceptions.RequestException as e:
            messagebox.showerror("Error", f"Failed to fetch rates:\n{str(e)}")
        except Exception as e:
            messagebox.showerror("Error", f"An error occurred:\n{str(e)}")
    
    def convert_currency(self):
        """Convert currency"""
        try:
            # Get values
            amount = float(self.amount_entry.get())
            from_currency = self.from_combo.get()
            to_currency = self.to_combo.get()
            
            # Check if rates are available
            if not self.rates:
                messagebox.showwarning("No Data", "Please wait for exchange rates to load")
                return
            
            # Convert
            if from_currency == self.base_currency:
                # Direct conversion from base currency
                converted = amount * self.rates[to_currency]
                rate = self.rates[to_currency]
            elif to_currency == self.base_currency:
                # Convert to base currency
                converted = amount / self.rates[from_currency]
                rate = 1 / self.rates[from_currency]
            else:
                # Convert through base currency
                amount_in_base = amount / self.rates[from_currency]
                converted = amount_in_base * self.rates[to_currency]
                rate = self.rates[to_currency] / self.rates[from_currency]
            
            # Update result
            self.result_label.config(text=f"{converted:,.2f} {to_currency}")
            self.rate_label.config(text=f"1 {from_currency} = {rate:.4f} {to_currency}")
            
        except ValueError:
            self.result_label.config(text="Invalid amount")
            self.rate_label.config(text="")
        except KeyError as e:
            messagebox.showerror("Error", f"Currency not found: {e}")
        except Exception as e:
            messagebox.showerror("Error", f"Conversion error:\n{str(e)}")
    
    def swap_currencies(self):
        """Swap from and to currencies"""
        from_curr = self.from_combo.get()
        to_curr = self.to_combo.get()
        
        self.from_combo.set(to_curr)
        self.to_combo.set(from_curr)
        
        self.convert_currency()

def main():
    root = tk.Tk()
    app = CurrencyConverter(root)
    root.mainloop()

if __name__ == "__main__":
    main()