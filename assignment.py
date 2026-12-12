# --------------------------------------------------------------------
# ΤΟ ΟΛΟΚΛΗΡΩΜΕΝΟ ASSIGNMENT, εδω θα μπαινουν μονο τα final features
# κατω κανουμε import τις σελιδες απο τα αρχεια μας
# --------------------------------------------------------------------

import customtkinter as ctk

import database
from theme import BG
from pages.main_page import MainPage
from pages.schedule_page import SchedulePage
from pages.signup_page import SignUpPage
from pages.signin_page import SignInPage


# --------------- THE PARENT WINDOW --------------
# basically everything will exist in this window to prevent all our interfaces from
# opening on πεντακοσια παραθυρα

class TennisApp(ctk.CTk):
    def __init__(self):
        super().__init__(className="TennisReservations")
        self.title("Tennis Reservations")
        self.geometry("600x850")
        self.resizable(False, False)
        self.configure(fg_color=BG)

        self.current_customer_id = None
        self.bookings = database.get_bookings()

        container = ctk.CTkFrame(self, fg_color=BG)
        container.pack(fill="both", expand=True)
        container.grid_rowconfigure(0, weight=1)
        container.grid_columnconfigure(0, weight=1)


        # build all our pages once. The pages call each other by these names, e.g. app.show_page("signin")
        self.pages = {}                                             # the dictionary that holds our interfaces
        self.pages["main"] = MainPage(container, self)
        self.pages["schedule"] = SchedulePage(container, self)
        self.pages["signup"] = SignUpPage(container, self)
        self.pages["signin"] = SignInPage(container, self)


        for page in self.pages.values():
            page.grid(row=0, column=0, sticky="nsew")               # puts each interface on top of each other on the same place (0,0), like stacked papers

        self.show_page("main")                                      # always show the first screen upon start


    # raises the selected page to the top so that they appear on the parent window
    def show_page(self, name):
        if name == "main" or name == "schedule":                   # these two pages change depending on if we're signed in
            self.pages[name].refresh_account_buttons()
        self.pages[name].tkraise()                                 # tkraise basically means "raise this widget on the very top"


    def check_signed_in(self):
        return self.current_customer_id is not None



if __name__ == "__main__":
    ctk.set_appearance_mode("light")                        # "dark", "light" or "system"
    ctk.set_default_color_theme("green")
    database.setup()                                        # create the tables + load test customers
    TennisApp().mainloop()
