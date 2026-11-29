import customtkinter as ctk

ctk.set_appearance_mode("system")      # "light", "dark", or "system"
ctk.set_default_color_theme("green")    # "blue", "green", or "dark-blue"

root = ctk.CTk()
root.title("My App")
root.geometry("320x400")
root.configure(fg_color="#a5cb52")

frame = ctk.CTkFrame(root)
frame.pack(fill="both", expand=True, padx=16, pady=16)

entry = ctk.CTkEntry(frame, placeholder_text="Type something...")
entry.pack(fill="x", padx=8, pady=(8, 0))

# CustomTkinter has no listbox, so a scrollable frame holds the items
items_frame = ctk.CTkScrollableFrame(frame)
items_frame.pack(fill="both", expand=True, padx=8, pady=8)

def add_item():
    text = entry.get().strip()
    if text:
        ctk.CTkLabel(items_frame, text=text, anchor="w").pack(fill="x", padx=8, pady=2)
        entry.delete(0, "end")

entry.bind("<Return>", lambda event: add_item())  # Enter key also adds

ctk.CTkButton(frame, text="Add item", command=add_item).pack(fill="x", padx=8, pady=(0, 8))

root.mainloop()