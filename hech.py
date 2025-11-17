import tkinter as tk
from datetime import date

def calculate_age():
    try:
        d = int(day_entry.get())
        m = int(month_entry.get())
        y = int(year_entry.get())

        dob = date(y, m, d)
        today = date.today()

        age = today.year - dob.year - ((today.month, today.day) < (dob.month, dob.day))
        
        result_label.config(text=f"Your Age: {age} years")
    except:
        result_label.config(text="Invalid Input! Please enter numbers only.")

root = tk.Tk()
root.title("Age Calculator App")

tk.Label(root, text="Enter Day:").grid(row=0, column=0, padx=10, pady=5)
tk.Label(root, text="Enter Month:").grid(row=1, column=0, padx=10, pady=5)
tk.Label(root, text="Enter Year:").grid(row=2, column=0, padx=10, pady=)

day_entry = tk.Entry(root)
month_entry = tk.Entry(root)
year_entry = tk.Entry(root)

day_entry.grid(row=0, column=1)
month_entry.grid(row=1, column=1)
year_entry.grid(row=2, column=1)
tk.Button(root, text="Calculate Age", command=calculate_age).grid(row=3, column=0, columnspan=2, pady=10)

result_label = tk.Label(root, text="Your Age: ")
result_label.grid(row=4, column=0, columnspan=2)

root.mainloop()