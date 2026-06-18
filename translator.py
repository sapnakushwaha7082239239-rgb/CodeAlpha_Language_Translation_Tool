import customtkinter as ctk
from deep_translator import GoogleTranslator
import pyperclip
import threading

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("dark-blue")

languages = {
    "English": "en",
    "Hindi": "hi",
    "French": "fr",
    "Spanish": "es",
    "German": "de",
    "Italian": "it",
    "Japanese": "ja",
    "Korean": "ko",
    "Chinese": "zh-CN",
    "Russian": "ru"
}

root = ctk.CTk()
root.configure(fg_color="#1A103D")
root.title("Language Translation Tool")
root.geometry("1000x700")

title = ctk.CTkLabel(
    root,
    text="🌍 Language Translation Tool",
    font=("Segoe UI", 28, "bold"),
    text_color="#D8B4FE"
)



title.pack(pady=20)

main_frame = ctk.CTkFrame(
    root,
    corner_radius=20,
    fg_color="#2D1B4E"
)
main_frame.pack(fill="both", expand=True, padx=20, pady=10)

input_label = ctk.CTkLabel(
    main_frame,
    text="Enter Text",
    font=("Segoe UI", 18, "bold")
)
input_label.pack(pady=(20, 5))

input_text = ctk.CTkTextbox(
    main_frame,
    width=850,
    height=140,
    corner_radius=15,
    fg_color="#3B2465",
    border_color="#8B5CF6",
    border_width=2
)
input_text.pack(pady=10)

lang_frame = ctk.CTkFrame(main_frame, fg_color="transparent")
lang_frame.pack(pady=10)

source_var = ctk.StringVar(value="English")
target_var = ctk.StringVar(value="Hindi")

source_menu = ctk.CTkOptionMenu(
    lang_frame,
    values=list(languages.keys()),
    variable=source_var
)
source_menu.grid(row=0, column=0, padx=20)

target_menu = ctk.CTkOptionMenu(
    lang_frame,
    values=list(languages.keys()),
    variable=target_var
)
target_menu.grid(row=0, column=1, padx=20)

status_label = ctk.CTkLabel(
    main_frame,
    text="Ready",
    font=("Segoe UI", 14)
)
status_label.pack(pady=5)

output_label = ctk.CTkLabel(
    main_frame,
    text="Translated Text",
    font=("Segoe UI", 18, "bold")
)
output_label.pack(pady=(15, 5))

output_text = ctk.CTkTextbox(
    main_frame,
    width=850,
    height=140,
    corner_radius=15,
    fg_color="#3B2465",
    border_color="#8B5CF6",
    border_width=2
)
output_text.pack(pady=10)

def perform_translation():
    try:
        status_label.configure(text="Translating...")

        text = input_text.get("1.0", "end").strip()

        if not text:
            status_label.configure(text="Please enter text")
            return

        translated = GoogleTranslator(
            source=languages[source_var.get()],
            target=languages[target_var.get()]
        ).translate(text)

        output_text.delete("1.0", "end")
        output_text.insert("end", translated)

        status_label.configure(text="Translation Complete ✅")

    except Exception as e:
        status_label.configure(text=f"Error: {e}")

def translate_text():
    threading.Thread(target=perform_translation).start()

def clear_text():
    input_text.delete("1.0", "end")
    output_text.delete("1.0", "end")
    status_label.configure(text="Cleared")

def copy_text():
    translated = output_text.get("1.0", "end").strip()

    if translated:
        pyperclip.copy(translated)
        status_label.configure(text="Copied to Clipboard ✅")

button_frame = ctk.CTkFrame(main_frame, fg_color="transparent")
button_frame.pack(pady=15)

translate_btn = ctk.CTkButton(
    button_frame,
    text="Translate",
    command=translate_text,
    width=180,
    height=45,
    fg_color="#8B5CF6",
    hover_color="#7C3AED"
)
translate_btn.grid(row=0, column=0, padx=10)

clear_btn = ctk.CTkButton(
    button_frame,
    text="Clear",
    command=clear_text,
    width=180,
    height=45
)
clear_btn.grid(row=0, column=1, padx=10)

copy_btn = ctk.CTkButton(
    button_frame,
    text="Copy",
    command=copy_text,
    width=180,
    height=45
)
copy_btn.grid(row=0, column=2, padx=10)

root.mainloop()