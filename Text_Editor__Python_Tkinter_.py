# Python Tkinter Text Editor - by Lee Gallagher

# A simple text editor made using Python's Tkinter UI module, with the goal to make it in the style of a 
# classic early 2000's Windows XP/Frutiger Aero style as much as is possible

import tkinter as tk
from tkinter.filedialog import askopenfilename, asksaveasfilename

# ---------- FUNCTIONS ---------- #

# OPEN FILE

def open_file(window, text_edit): # defines variables and components (arguments) used in the function
    filepath = askopenfilename(filetypes=[("Text Files", "*.txt")])

    if not filepath:
        return # if a filepath is not selected
    
    text_edit.delete(1.0, tk.END) # deletes everything in the text widget from '1.0' (the first character) to the end
    with open (filepath, "r") as f:
        content = f.read()
        text_edit.insert(tk.END, content) # since everything has been deleted, 'tk.END' is now technically the beginning of the text box
    window.title(f"aero Text Editor - Open File: {filepath}") # renames the window to match the open file

# SAVE FILE

def save_file(window, text_edit): # defines variables and components (arguments) used in the function
    filepath = asksaveasfilename(filetypes=[("Text Files", "*.txt")])

    if not filepath:
        return

    with open (filepath, "w") as f:
        content = text_edit.get(1.0, tk.END)
        f.write(content)
    window.title(f"aero Text Editor - Open File: {filepath}")

# BOLD TEXT

def bold_text(window, text_edit):
    text_edit.config()

# UNDERLINE TEXT

# FONT CHANGE

# FONT SIZE CHANGE

# CLEAR SCREEN

def clear_screen(window, text_edit):
    text_edit.delete(1.0, tk.END)

# LOAD README

# ---------- MAIN PROGRAM ---------- #

def main():
    window = tk.Tk()
    window.title("aero Text Editor")

    # Grid Configuration

    main_page = tk.Frame(window, bg="#81C046")

    window_rows = 10
    window_columns = 10

    for i in range(window_rows): # sets up frame in window
        main_page.grid_rowconfigure(i, weight=1)
    for i in range(window_columns):
        main_page.grid_columnconfigure(i, weight=1)

    # Header

    header = tk.Label(main_page, bg="#245DDA", fg="white", font="Helvetica 40", text="aero text editor") 
    header.grid(row=0, column=0, columnspan=10, padx=5, pady=5, sticky="nsew")

    # Text Box

    text_edit = tk.Text(main_page, font="Helvetica 18", bg="lightblue", width=70, height=22)
    text_edit.grid(row=1, column=2, columnspan=8, sticky="nsew", padx=5, pady=5)

    # Toolbar

    toolbar = tk.Frame(main_page, relief=tk.RAISED, bd=2, bg="#245DDA")

    toolbar_rows = 9
    toolbar_columns = 2

    for i in range(toolbar_rows):
        toolbar.grid_rowconfigure(i, weight=1)
    for i in range(toolbar_columns):
        toolbar.grid_columnconfigure(i, weight=1)

    toolbar.grid(row=1, column=0, columnspan=2, rowspan=9, sticky="nsew", padx=5, pady=5)

    # Toolbar Buttons & Entries

    save_button = tk.Button(toolbar, relief=tk.RAISED, bd=5, font="Helvetica 18", text="save", bg="#81C046", fg="white", command=lambda: save_file(window, text_edit))
    open_button = tk.Button(toolbar, relief=tk.RAISED, bd=5, font="Helvetica 18", text="open", bg="#81C046", fg="white", command=lambda: open_file(window, text_edit))
    bold_button = tk.Button(toolbar, relief=tk.RAISED, bd=5, font="Helvitica 18", text="bold", bg="#81C046", fg="white")
    underline_button = tk.Button(toolbar, relief=tk.RAISED, bd=5, font="Helvitica 18", text="underline", bg="#81C046", fg="white")
    font_button = tk.Button(toolbar, relief=tk.RAISED, bd=5, font="Helvitica 18", text="font (enter below)", bg="#81C046", fg="white")
    font_entry = tk.Entry(toolbar, font="Helvitica 18", text="Enter Font Here", justify="center")
    font_size_button = tk.Button(toolbar, relief=tk.RAISED, bd=5, font="Helvitica 18", text="font size (enter below)", bg="#81C046", fg="white")
    font_size_entry = tk.Entry(toolbar, font="Helvitica 18", text="Enter Font Here", justify="center")
    clear_button = tk.Button(toolbar, relief=tk.RAISED, bd=5, font="Helvetica 18", text="clear", bg="red", fg="white", command=lambda: clear_screen(window, text_edit))
    readme_button = tk.Button(toolbar, relief=tk.RAISED, bd=5, font="Helvitica 18", text="readme", bg="black", fg="white")

    # Toolbar Button Placement

    save_button.grid(row=0, column=0, columnspan=2, padx=5, pady=5, sticky="ew") # sticky EW on buttons makes them a uniform width
    open_button.grid(row=1, column=0, columnspan=2, padx=5, pady=5, sticky="ew")
    bold_button.grid(row=2, column=0, columnspan=2, padx=5, pady=5, sticky="ew")
    underline_button.grid(row=3, column=0, columnspan=2, padx=5, pady=5, sticky="ew")
    font_button.grid(row=4, column=0, columnspan=2, padx=5, pady=5, sticky="ew")
    font_entry.grid(row=5, column=0, columnspan=2, padx=5, pady=5, sticky="ew")
    font_size_button.grid(row=6, column=0, columnspan=2, padx=5, pady=5, sticky="ew")
    font_size_entry.grid(row=7, column=0, columnspan=2, padx=5, pady=5, sticky="ew")
    clear_button.grid(row=8, column=0, columnspan=2, padx=5, pady=5, sticky="ew")
    readme_button.grid(row=9, column=0, columnspan=2, padx=5, pady=5, sticky="ew")

    window.bind("<Control-s>", lambda x: save_file(window, text_edit)) # needs the 'x' as a parameter as it calls the function with a single argument
    window.bind("<Control-o>", lambda x: open_file(window, text_edit))

    main_page.pack(fill='both', expand=True)

    window.mainloop()

main()
