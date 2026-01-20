import tkinter as tk
from tkinter import ttk
import math

class Calculator:
    def __init__(self, root):
        self.root = root
        self.root.title("🧮 Calculator")
        self.root.geometry("400x600")
        self.root.resizable(False, False)
        
        # Variables
        self.expression = ""
        self.history = []
        self.mode = "basic"  # basic or scientific
        
        self.create_widgets()
        
        # Bind keyboard
        self.root.bind('<Key>', self.key_press)
    
    def create_widgets(self):
        """Create all widgets"""
        # Main frame
        main_frame = tk.Frame(self.root, bg="#2C3E50")
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Display frame
        display_frame = tk.Frame(main_frame, bg="#34495E", pady=20)
        display_frame.pack(fill=tk.X)
        
        # Expression label (shows current calculation)
        self.expr_label = tk.Label(
            display_frame,
            text="",
            font=("Arial", 14),
            fg="#BDC3C7",
            bg="#34495E",
            anchor="e",
            padx=20
        )
        self.expr_label.pack(fill=tk.X)
        
        # Result display
        self.display = tk.Entry(
            display_frame,
            font=("Arial", 32, "bold"),
            justify="right",
            bd=0,
            bg="#34495E",
            fg="white",
            insertbackground="white"
        )
        self.display.pack(fill=tk.X, padx=20, pady=(5, 10))
        self.display.insert(0, "0")
        
        # Mode toggle button
        mode_frame = tk.Frame(main_frame, bg="#2C3E50")
        mode_frame.pack(fill=tk.X, padx=10, pady=5)
        
        self.mode_btn = tk.Button(
            mode_frame,
            text="Scientific Mode",
            font=("Arial", 10),
            bg="#3498DB",
            fg="white",
            command=self.toggle_mode,
            cursor="hand2",
            relief=tk.FLAT,
            padx=10,
            pady=5
        )
        self.mode_btn.pack(side=tk.LEFT)
        
        history_btn = tk.Button(
            mode_frame,
            text="History",
            font=("Arial", 10),
            bg="#9B59B6",
            fg="white",
            command=self.show_history,
            cursor="hand2",
            relief=tk.FLAT,
            padx=10,
            pady=5
        )
        history_btn.pack(side=tk.RIGHT)
        
        # Buttons frame
        self.buttons_frame = tk.Frame(main_frame, bg="#2C3E50")
        self.buttons_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Create basic buttons
        self.create_basic_buttons()
    
    def create_basic_buttons(self):
        """Create basic calculator buttons"""
        # Clear buttons frame
        for widget in self.buttons_frame.winfo_children():
            widget.destroy()
        
        # Button layout for basic mode
        buttons = [
            ['C', '⌫', '%', '/'],
            ['7', '8', '9', '*'],
            ['4', '5', '6', '-'],
            ['1', '2', '3', '+'],
            ['±', '0', '.', '=']
        ]
        
        # Create buttons
        for i, row in enumerate(buttons):
            for j, btn_text in enumerate(row):
                self.create_button(btn_text, i, j)
    
    def create_scientific_buttons(self):
        """Create scientific calculator buttons"""
        # Clear buttons frame
        for widget in self.buttons_frame.winfo_children():
            widget.destroy()
        
        # Button layout for scientific mode
        buttons = [
            ['C', '⌫', '(', ')', '%', '/'],
            ['sin', 'cos', 'tan', '7', '8', '9', '*'],
            ['√', 'x²', 'xʸ', '4', '5', '6', '-'],
            ['log', 'ln', 'π', '1', '2', '3', '+'],
            ['e', '1/x', '±', '0', '.', '=']
        ]
        
        # Create buttons
        for i, row in enumerate(buttons):
            for j, btn_text in enumerate(row):
                if i == 0:
                    self.create_button(btn_text, i, j, width=8)
                else:
                    self.create_button(btn_text, i, j, width=6)
    
    def create_button(self, text, row, col, width=10):
        """Create a calculator button"""
        # Button colors
        if text in ['C', '⌫']:
            bg_color = "#E74C3C"
        elif text in ['/', '*', '-', '+', '=']:
            bg_color = "#E67E22"
        elif text in ['sin', 'cos', 'tan', '√', 'x²', 'xʸ', 'log', 'ln', 'π', 'e', '1/x']:
            bg_color = "#3498DB"
        else:
            bg_color = "#7F8C8D"
        
        button = tk.Button(
            self.buttons_frame,
            text=text,
            font=("Arial", 14, "bold"),
            bg=bg_color,
            fg="white",
            cursor="hand2",
            relief=tk.FLAT,
            command=lambda: self.button_click(text)
        )
        
        button.grid(row=row, column=col, sticky="nsew", padx=2, pady=2)
        
        # Configure grid weights
        self.buttons_frame.grid_rowconfigure(row, weight=1)
        self.buttons_frame.grid_columnconfigure(col, weight=1)
    
    def button_click(self, char):
        """Handle button clicks"""
        current = self.display.get()
        
        if char == 'C':
            # Clear
            self.expression = ""
            self.display.delete(0, tk.END)
            self.display.insert(0, "0")
            self.expr_label.config(text="")
        
        elif char == '⌫':
            # Backspace
            if current != "0":
                self.display.delete(len(current)-1, tk.END)
                if self.display.get() == "":
                    self.display.insert(0, "0")
        
        elif char == '=':
            # Calculate
            try:
                expression = self.display.get()
                
                # Replace display symbols with Python operators
                expression = expression.replace('×', '*').replace('÷', '/')
                
                result = eval(expression)
                
                # Add to history
                self.history.append(f"{self.display.get()} = {result}")
                
                # Update display
                self.expr_label.config(text=self.display.get())
                self.display.delete(0, tk.END)
                self.display.insert(0, str(result))
                
            except Exception as e:
                self.display.delete(0, tk.END)
                self.display.insert(0, "Error")
        
        elif char == '±':
            # Toggle sign
            if current != "0" and current != "Error":
                if current[0] == '-':
                    self.display.delete(0, 1)
                else:
                    self.display.insert(0, '-')
        
        elif char == 'sin':
            self.calculate_function(lambda x: math.sin(math.radians(x)))
        
        elif char == 'cos':
            self.calculate_function(lambda x: math.cos(math.radians(x)))
        
        elif char == 'tan':
            self.calculate_function(lambda x: math.tan(math.radians(x)))
        
        elif char == '√':
            self.calculate_function(lambda x: math.sqrt(x))
        
        elif char == 'x²':
            self.calculate_function(lambda x: x ** 2)
        
        elif char == 'log':
            self.calculate_function(lambda x: math.log10(x))
        
        elif char == 'ln':
            self.calculate_function(lambda x: math.log(x))
        
        elif char == 'π':
            self.display.delete(0, tk.END)
            self.display.insert(0, str(math.pi))
        
        elif char == 'e':
            self.display.delete(0, tk.END)
            self.display.insert(0, str(math.e))
        
        elif char == '1/x':
            self.calculate_function(lambda x: 1/x)
        
        elif char == 'xʸ':
            # Insert power operator
            if current == "0":
                self.display.delete(0, tk.END)
            self.display.insert(tk.END, "**")
        
        else:
            # Number or operator
            if current == "0" or current == "Error":
                self.display.delete(0, tk.END)
                self.display.insert(0, char)
            else:
                self.display.insert(tk.END, char)
    
    def calculate_function(self, func):
        """Calculate mathematical function"""
        try:
            current = float(self.display.get())
            result = func(current)
            self.display.delete(0, tk.END)
            self.display.insert(0, str(result))
        except Exception as e:
            self.display.delete(0, tk.END)
            self.display.insert(0, "Error")
    
    def toggle_mode(self):
        """Toggle between basic and scientific mode"""
        if self.mode == "basic":
            self.mode = "scientific"
            self.mode_btn.config(text="Basic Mode")
            self.root.geometry("600x600")
            self.create_scientific_buttons()
        else:
            self.mode = "basic"
            self.mode_btn.config(text="Scientific Mode")
            self.root.geometry("400x600")
            self.create_basic_buttons()
    
    def show_history(self):
        """Show calculation history"""
        history_window = tk.Toplevel(self.root)
        history_window.title("Calculation History")
        history_window.geometry("400x500")
        history_window.configure(bg="#2C3E50")
        
        # Title
        title = tk.Label(
            history_window,
            text="📜 History",
            font=("Arial", 18, "bold"),
            bg="#2C3E50",
            fg="white"
        )
        title.pack(pady=20)
        
        # History listbox
        listbox_frame = tk.Frame(history_window, bg="#2C3E50")
        listbox_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=(0, 20))
        
        scrollbar = tk.Scrollbar(listbox_frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        listbox = tk.Listbox(
            listbox_frame,
            font=("Arial", 12),
            bg="#34495E",
            fg="white",
            yscrollcommand=scrollbar.set
        )
        listbox.pack(fill=tk.BOTH, expand=True)
        scrollbar.config(command=listbox.yview)
        
        # Add history items
        if not self.history:
            listbox.insert(tk.END, "No calculations yet")
        else:
            for item in reversed(self.history):
                listbox.insert(tk.END, item)
        
        # Clear history button
        clear_btn = tk.Button(
            history_window,
            text="Clear History",
            font=("Arial", 11),
            bg="#E74C3C",
            fg="white",
            command=lambda: self.clear_history(listbox),
            cursor="hand2"
        )
        clear_btn.pack(pady=(0, 20))
    
    def clear_history(self, listbox):
        """Clear calculation history"""
        self.history = []
        listbox.delete(0, tk.END)
        listbox.insert(tk.END, "No calculations yet")
    
    def key_press(self, event):
        """Handle keyboard input"""
        key = event.char
        
        # Numbers and operators
        if key in '0123456789+-*/.()':
            current = self.display.get()
            if current == "0" or current == "Error":
                self.display.delete(0, tk.END)
                self.display.insert(0, key)
            else:
                self.display.insert(tk.END, key)
        
        # Enter or equals
        elif event.keysym in ['Return', 'KP_Enter']:
            self.button_click('=')
        
        # Backspace
        elif event.keysym == 'BackSpace':
            self.button_click('⌫')
        
        # Escape (clear)
        elif event.keysym == 'Escape':
            self.button_click('C')

def main():
    root = tk.Tk()
    app = Calculator(root)
    root.mainloop()

if __name__ == "__main__":
    main()