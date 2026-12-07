# --------------------------------------------------------------------
# ΤΟ ΟΛΟΚΛΗΡΩΜΕΝΟ ASSIGNMENT, εδω θα μπαινουν μονο τα final features
# --------------------------------------------------------------------

import calendar
from datetime import date
import customtkinter as ctk

import database


BG = "#ecf894"
TEXT = "#5f311f"
BTN_TEXT = "#fffaf7"
CARD = "#fffaf7"
HOVER = "#d8e846"
SELECTED = "#a5cb52"
TIME_SLOTS = [f"{hour:02d}:00" for hour in range(10, 22)]


# --------------- THE PARENT WINDOW --------------
# basically everything will exist in this window to prevent all our interfaces from
# opening on πεντακοσια παραθυρα

class TennisApp(ctk.CTk):
    def __init__(self):
        super().__init__(className="TennisReservations")
        self.title("Tennis Reservations")
        self.geometry("600x850")
        self.configure(fg_color=BG)

        self.current_customer_id = None
        self.bookings = database.get_bookings()

        container = ctk.CTkFrame(self, fg_color=BG)
        container.pack(fill="both", expand=True)
        container.grid_rowconfigure(0, weight=1)
        container.grid_columnconfigure(0, weight=1)


        # the main loop that builds all our pages once
        self.pages = {}                                             # the dictionary that holds our interfaces
        for Page in (MainPage, SchedulePage, SignUpPage, SignInPage):
            page = Page(container, self)
            page.grid(row=0, column=0, sticky="nsew")               # and puts each interface on top of each other on the same place (0,0), like stacked papers
            self.pages[Page] = page                                 # finally, saves the interface in our dictionary so that we can use em later on

        self.show_page(MainPage)                                    # always show the first screen upon start


    # raises the selected page to the top so that they appear on the parent window
    def show_page(self, page_class):
        if page_class is MainPage:
            self.pages[MainPage].refresh_account_buttons()
        self.pages[page_class].tkraise()                            # tkraise basically means "raise this widget on the very top"

    def check_signed_in(self):
        return self.current_customer_id is not None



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
                      command=lambda: app.show_page(SchedulePage)).pack(pady=8)     # calls out the schedule page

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
                        command=lambda: self.app.show_page(SignUpPage)).pack(pady=8)

            ctk.CTkButton(self.account_buttons,
                        text="Sign In",
                        font=("Arial", 20),
                        text_color=BTN_TEXT,
                        width=240,
                        height=45,
                        command=lambda: self.app.show_page(SignInPage)).pack(pady=8)

        else:
            ctk.CTkButton(self.account_buttons,
                      text="My bookings",
                      font=("Arial", 20),
                      text_color=BTN_TEXT,
                      width=240,
                      height=45,
                      command=lambda: self.app.show_page(SchedulePage)).pack(pady=8)




# --------------- CALENDAR WINDOW --------------
class CalendarView(ctk.CTkFrame):
    def __init__(self, parent, bookings, on_select):
        super().__init__(parent, fg_color=CARD, corner_radius=12)
        self.bookings = bookings
        self.on_select = on_select
        self.selected = None
        today = date.today()
        self.year, self.month = today.year, today.month

        header_frame = ctk.CTkFrame(self, fg_color="transparent")
        header_frame.pack(fill="x", padx=12, pady=(12, 0))                          # fill="x" basically stretches the "<" and ">" arrows so that they cover the entire x axis of the header frame

        ctk.CTkButton(header_frame,
                      text="<",
                      width=36,
                      text_color=BTN_TEXT,
                      command=lambda: self.change_month(-1)).pack(side="left")      # calls def change.month
        
        ctk.CTkButton(header_frame,
                      text=">",
                      width=36,
                      text_color=BTN_TEXT,
                      command=lambda: self.change_month(1)).pack(side="right")      # calls def change.month
        
        self.month_lbl = ctk.CTkLabel(header_frame,
                                      text="",
                                      font=("Arial", 18, "bold"),
                                      text_color=TEXT)
        self.month_lbl.pack(side="left", expand=True)

        self.days_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.days_frame.pack(padx=12, pady=12)

        for col, name in enumerate(calendar.day_abbr):                              # gets the week names using day_abbr (from the calendar library) and stores them in "name"
            ctk.CTkLabel(self.days_frame,
                         text=name,
                         width=60,
                         text_color=TEXT,
                         font=("Arial", 13, "bold")).grid(row=0, column=col)        # keeps the same row, changes column


        self.cells = []                                                             # list where we will store the date buttons
        for i in range(42):                                                         # 6 weeks x 7 days = 42 buttons, made once and reused for every month
            btn = ctk.CTkButton(self.days_frame,
                                text="",                                            # blank here, because def draw will write on it
                                width=60,
                                height=50,
                                font=("Arial", 14),
                                text_color=TEXT,
                                hover_color=HOVER,
                                border_color=TEXT)                                  # border to mark today's date
            btn.grid(row=i // 7 + 1, column=i % 7, padx=2, pady=2)
            # ^^ LOGIC BEHIND THIS:
            # Row( η σειρα) = κανει i div 7 aka ποσες φορες χωραει το 7 στο i? Αν το ι ειναι 6, row = 0.
            # Το +1 μπαινει επειδη στο grid μας, την σειρα 0 την χρησιμοποιουμε για να κανουμε display τις μερες της εβδομαδας, αρα πρεπει να παμε μια  σειρα κατω.
            # Column( η στηλη) = κανει i mod 7 aka τι υπολοιπο μας βγαζει η διαιρεση, ωστε να αλλαζουμε columns συνεχεια και οταν φτασουμε στο 7 mod 7 = 0 να παμε παλι στην αρχη της στηλης
            
            self.cells.append(btn)                                                  # stores all of the date buttons in our list

        self.buttons = {}                                                           # shows: "date" -> *its month button which took from the cells list*  EXAMPLE: date(2926, 11, 30) -> *the button that matches 30*
        self.draw()                                                                 # draws inside all the empty date buttons


    def change_month(self, step):
        m = self.month - 1 + step
        self.year += m // 12
        self.month = m % 12 + 1
        self.draw()


    def select(self, day):
        old = self.buttons.get(self.selected)                                       # stores and rememebers if a button is clicked. If no button is clicked, its 'NONE'
        if old:
            old.configure(fg_color=BG)                                              # if there was an old selected button on screen, turn its color back to normal since its not selected anymore
        self.selected = day
        self.buttons[day].configure(fg_color=SELECTED)                              # find the clicked day's button and make it green
        self.on_select(day)                                                         # passes the selected date to SchedulePage



    """ the most important fricking def ever... """
    # draw takes 42 blank buttons and fills them in for the month being shown
    def draw(self):
        self.month_lbl.configure(text=f"{calendar.month_name[self.month]} {self.year}") # change the month title and year based on the selected month from the month list

        today = date.today()
        weeks = calendar.Calendar().monthdayscalendar(self.year, self.month)            # returns the month as a list of weeks and each week is 7 numbers. This returns 0 if the day belongs to another month
        day_nums = []                                                                   # we put weeks into one single list with a loop
        for week in weeks:                                                              # outer loop picks a week
            for day in week:                                                            # and the inside loop goes through all 7 days in that week 
                day_nums.append(day)
        self.buttons = {}                                                               # the button dictionary that holds the dates for the calendar buttons is being rebuilt everytime def draw gets called, to update the dates that are shown constantly on screen


        for i, btn in enumerate(self.cells):                                            # loop that goes for all 42 calendar buttons
            if i < len(day_nums):                                                       # this button has a spot in the month
                day_num = day_nums[i]
            else:                                                                       # the month has ran out of numbers (aka calendar buttons), so instead put 0. This is to prevent "index out of range" for months like February that have only 4 weeks and not 6
                day_num = 0
            if day_num == 0:                                                            # remove the buttons that are 0, and continue with your loop. This is the logic behind the blank spots on the calendar
                btn.grid_remove()
                continue


            day = date(self.year, self.month, day_num)                                  # we turn our day_num, from the loop, into a date like "date(2026, 11, 14)" which can be stored inside our self.buttons dictionary
            
            if day in self.bookings:                                                    # is this date booked or no?
                dot = "•"                                                               # yes its booked, draw the dot on the calendar
            else:
                dot = " "                                                               # not booked, so leave it empty

            # FILL THE CALENDAR BUTTON WITH INFO, FINALLY!!
            btn.configure(text=f"{day_num}\n{dot}",                                     # date number and the dot below it
                          fg_color=SELECTED if day == self.selected else BG,            # make the calendar button green if its selected, or else leave it with the original background color
                          border_width=2 if day == today else 0,
                          command=lambda d=day: self.select(d))                         # clicking a button hands out to "def select" the date, specifically the day. For example clicking on the button 14 gives the following: (date(2026, 11, 14))
            # ΓΙΑΤΙ lambda d=day ΚΑΙ ΟΧΙ ΑΠΛΑ self.select(day)?
            # ╰┈➤ το προβλημα εδω ειναι οτι σκετο self.select(day) σημαινει "ΤΡΕΞΤΟ ΤΩΡΑ!! ΤΩΡΑ ΚΑΙ ΔΩΣΕ ΜΟΥ ΤΟ ΑΠΟΤΕΛΕΣΜΑ, ΑΛΛΙΩΣ ΘΑ ΣΚΑΣΩ!!"
            #     αρα θα καλουσε την select κατευθειαν, η οποια επειδη ειναι φτιαγμενη ετσι, θα επεστρεφε None.
            #     None σημαινει "αμα πατησεις το κουμπι, δεν θα κανει τιποτα.". Και καπως ετσι δεν λειτουργουσαν τα κουμπια μου.

            # ΓΙΑ ΑΥΤΟ ΧΡΗΣΙΜΟΠΟΙΟΥΜΕ lambda d=day
            # ╰┈➤ που εδω με το lambda λεμε:
            #     "κρατα μια function για καθε τιμη του day και δωστα στην select για να τα χρησιμοποιησει οταν θα γινει κλικ καποιο κουμπι."
            
            
            btn.grid()                                                                  # shows the button again since it may have been hidden before
            self.buttons[day] = btn                                                     # save "this date" -> "this button" so that def select can find it later.



# --------------- THE ENTIRE SCHEDULE WINDOW --------------

""" paidia sorry kourastika gia shmera kai den katafera na to kanw comment kai auto, tha to kanw
    kapoia allh stigmh aurio isws, forgive me :(  
"""
class SchedulePage(ctk.CTkFrame):
    def __init__(self, parent, app):
        super().__init__(parent, fg_color=BG)
        self.app = app

        ctk.CTkButton(self,
                      text="← Back",
                      width=80,
                      text_color=BTN_TEXT,
                      command=lambda: app.show_page(MainPage)).pack(anchor="w", padx=15, pady=15)

        ctk.CTkLabel(self,
                     text="Our schedule",
                     font=("Arial", 25, "bold"),
                     text_color=TEXT).pack(pady=(0, 10))

        self.calendar = CalendarView(self,
                                     app.bookings,
                                     on_select=self.show_day)
        self.calendar.pack(padx=20)

        info_frame = ctk.CTkFrame(self,
                                  fg_color=CARD,
                                  corner_radius=12)
        info_frame.pack(fill="x", padx=50, pady=15)

        self.date_lbl = ctk.CTkLabel(info_frame,
                                     text="Pick a day to see its classes.",
                                     font=("Arial", 16, "bold"),
                                     text_color=TEXT)
        self.date_lbl.pack(padx=15, pady=(10, 0))

        self.classes_lbl = ctk.CTkLabel(info_frame,
                                        text="",
                                        font=("Arial", 14),
                                        text_color=TEXT,
                                        justify="left")
        self.classes_lbl.pack(padx=15, pady=(0, 10))

        self.slots_frame = ctk.CTkFrame(info_frame, fg_color="transparent")
        self.slots_frame.pack(padx=5, pady=(0, 8))
        self.slot_buttons = {}
        self.booked_times = set()
        self.selected_day = None
        self.selected_time = None

        self.book_button = ctk.CTkButton(
            info_frame,
            text="Book selected time",
            width=200,
            text_color=BTN_TEXT,
            state="disabled",
            command=self.book_selected_time,
        )
        self.book_button.pack(pady=(0, 5))

        self.booking_message = ctk.CTkLabel(info_frame, text="", text_color=TEXT)
        self.booking_message.pack(padx=10, pady=(0, 8))

        ctk.CTkLabel(self,
                     text="Sign in to book a time.",
                     font=("Arial", 15),
                     text_color=TEXT).pack(pady=(10, 5))
        
        ctk.CTkButton(self,
                      text="Sign up",
                      font=("Arial", 20),
                      text_color=BTN_TEXT,
                      width=200,
                      height=45,
                      command=lambda: app.show_page(SignUpPage)).pack(padx=15)

        ctk.CTkLabel(self,
                    text="Already have an account? Sign in!",
                    font=("Arial", 15),
                    text_color=TEXT).pack(pady=(10, 5))
                
        ctk.CTkButton(self,
                      text="Sign in",
                      font=("Arial", 20),
                      text_color=BTN_TEXT,
                      width=200,
                      height=45,
                      command=lambda: app.show_page(SignInPage)).pack(padx=15)


    def show_day(self, day):
        self.selected_day = day
        self.selected_time = None
        self.book_button.configure(state="disabled")
        self.booking_message.configure(text="")
        self.date_lbl.configure(text=day.strftime("%A, %d %B %Y"))
        self.booked_times = {
            booking.split()[0] for booking in self.app.bookings.get(day, [])
        }
        if self.booked_times:
            self.classes_lbl.configure(
                text="Booked: " + ", ".join(sorted(self.booked_times))
            )
        else:
            self.classes_lbl.configure(text="Choose an available time (10:00-21:00).")

        for widget in self.slots_frame.winfo_children():
            widget.destroy()
        self.slot_buttons = {}
        for index, slot in enumerate(TIME_SLOTS):
            is_booked = slot in self.booked_times
            button = ctk.CTkButton(
                self.slots_frame,
                text=f"{slot}\nTaken" if is_booked else slot,
                width=72,
                height=38,
                font=("Arial", 12),
                text_color=TEXT,
                fg_color="#cccccc" if is_booked else BG,
                hover_color=HOVER,
                state="disabled" if is_booked else "normal",
                command=lambda selected_slot=slot: self.select_time(selected_slot),
            )
            button.grid(row=index // 6, column=index % 6, padx=2, pady=2)
            self.slot_buttons[slot] = button

    def select_time(self, slot):
        self.selected_time = slot
        self.book_button.configure(state="normal")
        self.booking_message.configure(text="")
        for time, button in self.slot_buttons.items():
            is_booked = time in self.booked_times
            button.configure(
                fg_color="#cccccc" if is_booked else (
                    SELECTED if time == slot else BG
                ),
                text=(
                    f"{time}\nTaken" if is_booked else
                    f"{time}\nSelected" if time == slot else
                    time
                ),
            )

    def book_selected_time(self):
        if not self.app.check_signed_in():
            self.booking_message.configure(text="Please sign in before booking.")
            return
        if self.selected_day is None or self.selected_time is None:
            return

        day = self.selected_day
        booked = database.add_booking(
            self.app.current_customer_id,
            day,
            self.selected_time,
        )
        self.app.bookings.clear()
        self.app.bookings.update(database.get_bookings())
        self.calendar.draw()
        self.show_day(day)

        if booked:
            self.booking_message.configure(text="Booked!")
        else:
            self.booking_message.configure(text="That time is taken. Pick another.")



class SignUpPage(ctk.CTkFrame):     
    def __init__(self, parent, app):
        super().__init__(parent, fg_color=BG)
        self.app = app

        back = ctk.CTkFrame(self, fg_color="transparent")
        back.place(relx=0.01,rely=0.05,anchor="w") 


        content_frame = ctk.CTkFrame(self, fg_color="transparent") #frame to draw the sign up form
        content_frame.place(relx=0.5,rely=0.4,anchor="center") 

        ctk.CTkButton(back,
            text="← Back",
            width=80,
            text_color=BTN_TEXT,
            command=lambda: app.show_page(MainPage)).pack(anchor="w", padx=15, pady=15) 
        
        ctk.CTkLabel(self,
            text="Super Duper SignUp",
            font=("Arial", 25, "bold"),
            text_color=TEXT).place(relx=0.5,rely=0.2,anchor="center")

        #name form
        ctk.CTkLabel(content_frame,
            text="Enter your name:",
            font=("Arial",15),
            text_color=TEXT).grid(row=0,column=0,sticky="w")
        
        self.form_name = ctk.CTkEntry(content_frame,
            placeholder_text="John",
            font=("Arial",15),
            text_color=TEXT)
        self.form_name.grid(row=0,column=1,padx=20, pady=10,sticky="w")


        ctk.CTkLabel(content_frame,
            text="Enter your last name:",
            font=("Arial",15),
            text_color=TEXT).grid(row=1,column=0,sticky="w")
                
        self.lastname = ctk.CTkEntry(content_frame,
            placeholder_text="Doe",
            font=("Arial",15),
            text_color=TEXT)
        self.lastname.grid(row=1,column=1,padx=20, pady=10,sticky="w")


        #username form
        ctk.CTkLabel(content_frame,
            text="Make your user name:",
            font=("Arial",15),
            text_color=TEXT).grid(row=2,column=0,sticky="w")

        self.username = ctk.CTkEntry(content_frame,
            placeholder_text="johndoe123",
            font=("Arial",15),
            text_color=TEXT)
        self.username.grid(row=2,column=1,padx=20, pady=10,sticky="w")

        #password form
        ctk.CTkLabel(content_frame,
            text="Create your password:",
            font=("Arial",15),
            text_color=TEXT).grid(row=3,column=0,sticky="w")
        
        self.password = ctk.CTkEntry(content_frame,
            placeholder_text="***",
            font=("Arial",15),
            text_color=TEXT,show="*")
        self.password.grid(row=3,column=1,padx=20, pady=10,sticky="w")


        signup = ctk.CTkFrame(self, fg_color="transparent")
        signup.place(relx=0.5,rely=0.7,anchor="center") 

        self.signup_message = ctk.CTkLabel(signup, text="", text_color=TEXT)
        self.signup_message.pack(pady=(0, 8))
        
        ctk.CTkButton(signup,
            text="Complete your Sign Up",
            font=("Arial", 20),
            text_color=BTN_TEXT,
            width=240,
            height=45,
            command=self.submit_signup).pack(pady=8)

    def submit_signup(self):                        #adds customer to database
        first_name = self.form_name.get().strip()
        last_name = self.lastname.get().strip()
        username = self.username.get().strip()
        password = self.password.get()

        if not first_name or not last_name or not username or not password:
            self.signup_message.configure(text="Please fill in all fields.")
            return

        if database.add_customer(first_name, last_name, username, password):
            self.signup_message.configure(text="Account created successfully.")
        else:
            self.signup_message.configure(text="That username is already taken.")


class SignInPage(ctk.CTkFrame):     
    def __init__(self, parent, app):
        super().__init__(parent, fg_color=BG)
        self.app = app

        back = ctk.CTkFrame(self, fg_color="transparent")
        back.place(relx=0.01,rely=0.05,anchor="w") 


        content_frame = ctk.CTkFrame(self, fg_color="transparent") #frame to draw the sign in form
        content_frame.place(relx=0.5,rely=0.4,anchor="center") 

        ctk.CTkButton(back,
                    text="← Back",
                    width=80,
                    text_color=BTN_TEXT,
                    command=lambda: app.show_page(MainPage)).pack(anchor="w", padx=15, pady=15)

        ctk.CTkLabel(self,
                    text="Super Duper SignIn",
                    font=("Arial", 25, "bold"),
                    text_color=TEXT).place(relx=0.5,rely=0.2,anchor="center")

        ctk.CTkLabel(content_frame,
                    text="User name:",
                    font=("Arial",15),
                    text_color=TEXT).grid(row=2,column=0,sticky="w")

        self.username = ctk.CTkEntry(content_frame,
                    font=("Arial",15),
                    text_color=TEXT)
        self.username.grid(row=2,column=1,padx=20, pady=10,sticky="w")

        
        ctk.CTkLabel(content_frame,
                    text="Password:",
                    font=("Arial",15),
                    text_color=TEXT).grid(row=3,column=0,sticky="w")

                
        self.password = ctk.CTkEntry(content_frame,
                    font=("Arial",15),
                    text_color=TEXT,show="*")
        self.password.grid(row=3,column=1,padx=20, pady=10,sticky="w")

        signin = ctk.CTkFrame(self, fg_color="transparent")
        signin.place(relx=0.5,rely=0.7,anchor="center") 
        
        self.signin_message = ctk.CTkLabel(signin, text="", text_color=TEXT)
        self.signin_message.pack(pady=(0, 8))

        ctk.CTkButton(signin,
                    text="Sign In",
                    font=("Arial", 20),
                    text_color=BTN_TEXT,
                    width=240,
                    height=45,
                    command=self.submit_signin).pack(pady=8)
        
        
    def submit_signin(self):     #checks customer credentials

            username = self.username.get().strip()
            password = self.password.get()

            customer_id = database.check_login(username, password)

            if customer_id is not None:
                self.app.current_customer_id = customer_id
                self.signin_message.configure(text="Sign in successful.")
            else:
                self.signin_message.configure(text="Invalid username or password.")

if __name__ == "__main__":
    ctk.set_appearance_mode("light")                        # "dark", "light" or "system"
    ctk.set_default_color_theme("green")
    database.setup()                                        # create the tables + load test customers
    TennisApp().mainloop()


