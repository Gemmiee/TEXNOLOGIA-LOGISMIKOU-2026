import customtkinter as ctk
import os
import sys

# potential colors for UI
# tennis ball #e7f849
# #d8e846
# other green potential for bg #a5cb52

ctk.set_appearance_mode("light")                                   # "dark", "light" or "system"
ctk.set_default_color_theme("green")

app = ctk.CTk(className="TennisReservations")                        # the window; className lets Linux match it to the menu entry + icon
app.title("Tennis Reservations")
app.geometry("600x850")
app.configure(fg_color="#ecf894")  

h1_lbl = ctk.CTkLabel(app, text="Super Duper non fake Tennis Club",
                        font=("Arial", 25, "bold"),
                        text_color="#5f311f",
)
h1_lbl.pack(pady=5)

hand_note_lbl = ctk.CTkLabel(app, text="Make an account to book your class.",
                        font=("Arial", 15),
                        text_color="#5f311f",
)
hand_note_lbl.pack(pady=(0,5))

sign_in_btn = ctk.CTkButton(app, text="Sign Up",
                            font=("Arial", 20),
                            text_color="#fffaf7"
                            )
sign_in_btn.pack(pady=5)



if __name__ == "__main__":
    app.mainloop()