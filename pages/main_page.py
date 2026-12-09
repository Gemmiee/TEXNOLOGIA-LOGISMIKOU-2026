import customtkinter as ctk

from theme import BG, TEXT, BTN_TEXT


# --------------- STARTING WINDOW --------------
class MainPage(ctk.CTkFrame):                                          # MainPage is a CTk Frame. Frame is the parent and MainPage becomes the child and inherits everything from CTk Frame
    def __init__(self, parent, app):
        super().__init__(parent, fg_color=BG)
        self.app = app

        content_frame = ctk.CTkFrame(self, fg_color="transparent")
        content_frame.place(relx=0.5, rely=0.4, anchor="center")       # .place put an element at an exact positon rather than pad. Relx 0.5 aka means middle on the x axis
                                                                       # and anchor="center" basically puts the pin on the element group IN THE MIDDLE, and not on north-west (which is the default)

        ctk.CTkLabel(content_frame,
                     text="Super Duper non fake Tennis Club",
                     font=("Arial", 25, "bold"),
                     text_color=TEXT).pack(pady=5)
        
        ctk.CTkLabel(content_frame,
                     text="Make an account to book your class.",
                     font=("Arial", 15),
                     text_color=TEXT).pack(pady=(0, 30))

        self.account_buttons = ctk.CTkFrame(content_frame, fg_color="transparent")
        self.account_buttons.pack(pady=8)

        ctk.CTkButton(content_frame,
                      text="View our schedule",
                      font=("Arial", 20),
                      text_color=BTN_TEXT,
                      width=240,
                      height=45,
                      command=lambda: app.show_page("schedule")).pack(pady=8)     # calls out the schedule page

    def refresh_account_buttons(self):
        for button in self.account_buttons.winfo_children():
            button.destroy()

        if not self.app.check_signed_in():
            ctk.CTkButton(self.account_buttons,
                        text="Sign Up",
                        font=("Arial", 20),
                        text_color=BTN_TEXT,
                        width=240,
                        height=45,
                        command=lambda: self.app.show_page("signup")).pack(pady=8)

            ctk.CTkButton(self.account_buttons,
                        text="Sign In",
                        font=("Arial", 20),
                        text_color=BTN_TEXT,
                        width=240,
                        height=45,
                        command=lambda: self.app.show_page("signin")).pack(pady=8)

        else:
            ctk.CTkButton(self.account_buttons,
                      text="My bookings",
                      font=("Arial", 20),
                      text_color=BTN_TEXT,
                      width=240,
                      height=45,
                      command=lambda: self.app.show_page("schedule")).pack(pady=8)
