import tkinter as tk

# Initialize main window
win = tk.Tk()
win.title("Calculator")
win.geometry("295x300")
win.resizable(False, False)

# Back-end functions
def insert_text(data):
    """Insert button text into the display"""
    Display.config(state="normal")   # Enable editing temporarily
    Display.insert(tk.END, data)
    Display.config(state="disabled")  # Lock the text widget

def clear_display():
    """Clear the display"""
    Display.config(state="normal")
    Display.delete("1.0", tk.END)
    Display.config(state="disabled")

def placeholder():
    """Placeholder for buttons not yet implemented"""
    insert_text("Pressed\n")

# Front-end (Display widget)
Display = tk.Text(win, width=35, height=3, pady=2, padx=2, state="disabled")
Display.grid(row=0, columnspan=4, pady=3)

# Button layout: text, row, column, command
buttons = [
    # Row 1
    ('%', 1, 0), ('CE', 1, 1, placeholder), ('C', 1, 2, clear_display), ('BSP', 1, 3, placeholder),
    # Row 2
    ('1/x', 2, 0, placeholder), ('xsqr', 2, 1, placeholder), ('srqX', 2, 2, placeholder), ('/', 2, 3, placeholder),
    # Row 3
    ('7', 3, 0), ('8', 3, 1), ('9', 3, 2), ('*', 3, 3, placeholder),
    # Row 4
    ('4', 4, 0), ('5', 4, 1), ('6', 4, 2), ('-', 4, 3, placeholder),
    # Row 5
    ('3', 5, 0), ('2', 5, 1), ('1', 5, 2), ('+', 5, 3, placeholder),
    # Row 6
    ('+/-', 6, 0, placeholder), ('0', 6, 1), ('.', 6, 2), ('=', 6, 3, placeholder)
]

# Create buttons dynamically
for item in buttons:
    text = item[0]
    row = item[1]
    col = item[2]
    cmd = item[3] if len(item) == 4 else lambda t=text: insert_text(t)  # default command inserts text
    tk.Button(win, text=text, width=7, padx=7, pady=7, command=cmd).grid(row=row, column=col, pady=1, padx=1)
# Run the app
win.mainloop()
