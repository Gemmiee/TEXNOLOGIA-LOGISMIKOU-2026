import calendar
from datetime import date
import customtkinter as ctk

from theme import BG, TEXT, BTN_TEXT, CARD, HOVER, SELECTED, BOOKING_HIGHLIGHT


# --------------- CALENDAR WINDOW --------------

class CalendarView(ctk.CTkFrame):
    def __init__(self, parent, bookings, on_select):
        super().__init__(parent, fg_color=CARD, corner_radius=12)
        self.bookings = bookings
        self.on_select = on_select
        self.highlighted = []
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
        
            if self.selected in self.highlighted:                                   # in case we select a button that happens to be highlighted, this ensures that when we select another date button, the highlighted one STAYS highlighted
                old.configure(fg_color=BOOKING_HIGHLIGHT)
            else:
                old.configure(fg_color=BG)                                          # if there was an old selected button on screen, turn its color back to normal since its not selected anymore
        
        self.selected = day
        self.buttons[day].configure(fg_color=SELECTED)                              # find the clicked day's button and make it green
        self.on_select(day)                                                         # passes the selected date to SchedulePage



    def draw_the_booking_highlight (self, days):
        self.highlighted = days
        self.draw()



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


            if day == self.selected:
                color = SELECTED
            elif day in self.highlighted:                                               # this one takes "in" because its a dictionary with many dates
                color = BOOKING_HIGHLIGHT
            else:
                color = BG 



            # FILL THE CALENDAR BUTTON WITH INFO, FINALLY!!
            btn.configure(text=f"{day_num}\n{dot}",                                     # date number and the dot below it
                          fg_color= color,                                              # make the calendar button green if its selected, or else leave it with the original background color, OR highlight it orange if the user asked for another user's bookings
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
