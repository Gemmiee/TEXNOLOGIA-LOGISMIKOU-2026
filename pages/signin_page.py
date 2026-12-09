import customtkinter as ctk

import database
from theme import BG, TEXT, BTN_TEXT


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
                    command=lambda: app.show_page("main")).pack(anchor="w", padx=15, pady=15)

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

        if not username or not password:
            self.signin_message.configure(text="Please fill in all fields.")
            return

        # no account with this username
        if not database.username_exists(username):
            self.signin_message.configure(text="User not found, make an account instead!")
            return

        customer_id = database.check_login(username, password)

        # the user exists, so if it doesn't match it's the password
        if customer_id is None:
            self.signin_message.configure(text="Wrong password, try again.")
            return

        self.app.current_customer_id = customer_id
        self.signin_message.configure(text="Sign in successful.")

        # empty the form so the next person doesn't see it
        self.username.delete(0, "end")
        self.password.delete(0, "end")

        # wait 1 sec so the message can be read, then go back to the main page
        self.after(1000, lambda: self.app.show_page("main"))
