import customtkinter as ctk
import os
import sys


ctk.set_appearance_mode("light")                                   # "dark", "light" or "system"
ctk.set_default_color_theme("blue")

app = ctk.CTk(className="PasswordGenerator")                        # the window; className lets Linux match it to the menu entry + icon
app.title("Infinite password generator")
app.geometry("600x850")
app.configure(fg_color="#EEF3FF")  





if __name__ == "__main__":
    app.mainloop()