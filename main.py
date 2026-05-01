import tkinter as tk

# Create the main window
window = tk.Tk()
window.title("CGP Assignment - Tkinter Shapes")
window.geometry("600x400")
window.configure(bg="white")

# Create canvas
canvas = tk.Canvas(window, width=600, height=400, bg="white")
canvas.pack()

# Draw rectangle
canvas.create_rectangle(50, 50, 200, 150, fill="blue")

# Draw circle
canvas.create_oval(250, 50, 400, 200, fill="red")

# Draw line
canvas.create_line(50, 250, 500, 250, fill="green", width=5)

# Add name at the bottom
canvas.create_text(
    300,
    350,
    text="Villanueva Raniel Mark A.",
    font=("Arial", 16, "bold"),
    fill="black"
)

# Run the application
window.mainloop()
