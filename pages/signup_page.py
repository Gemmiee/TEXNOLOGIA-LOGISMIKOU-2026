import customtkinter as ctk

import database
from theme import BG, TEXT, BTN_TEXT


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
            command=lambda: app.show_page("main")).pack(anchor="w", padx=15, pady=15) 
        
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
