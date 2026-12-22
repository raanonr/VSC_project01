import tkinter as tk
from tkinter import messagebox, ttk


def show_selection() -> None:
    enabled = "enabled" if notifications.get() else "disabled"
    messagebox.showinfo(
        "Your Selection",
        f"Language: {language.get()}\n"
        f"Volume: {volume.get()}%\n"
        f"Notifications: {enabled}",
    )


root = tk.Tk()
root.title("Tkinter Widget Demo")
root.geometry("420x300")
root.resizable(False, False)

main = ttk.Frame(root, padding=20)
main.pack(fill="both", expand=True)

ttk.Label(main, text="Choose a language").grid(
    row=0, column=0, sticky="w", pady=(0, 5)
)
language = tk.StringVar(value="Python")
ttk.Combobox(
    main,
    textvariable=language,
    values=["Python", "JavaScript", "C#", "Perl", "PowerShell"],
    state="readonly",
).grid(row=1, column=0, columnspan=2, sticky="ew")

volume = tk.IntVar(value=50)
ttk.Label(main, text="Volume").grid(row=2, column=0, sticky="w", pady=(20, 5))
ttk.Scale(
    main,
    from_=0,
    to=100,
    variable=volume,
    orient="horizontal",
).grid(row=3, column=0, columnspan=2, sticky="ew")

notifications = tk.BooleanVar(value=True)
ttk.Checkbutton(
    main,
    text="Enable notifications",
    variable=notifications,
).grid(row=4, column=0, sticky="w", pady=20)

ttk.Button(main, text="Show selection", command=show_selection).grid(
    row=5, column=0, sticky="w"
)
ttk.Button(main, text="Exit", command=root.destroy).grid(
    row=5, column=1, sticky="e"
)

main.columnconfigure(0, weight=1)
main.columnconfigure(1, weight=1)

root.mainloop()
