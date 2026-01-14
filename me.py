import tkinter as tk
from tkinter import filedialog, scrolledtext
import whisper


model = whisper.load_model("small")

def import_audio():
    file_path = filedialog.askopenfilename(filetypes=[("Audio Files", "*.mp3;*.wav;*.m4a")])
    if file_path:
        lyrics_text.delete(1.0, tk.END)  
        lyrics_text.insert(tk.END, "Processing audio...\n")
        app.update()

       
        result = model.transcribe(file_path)
        lyrics = result["text"]

       
        lyrics_text.delete(1.0, tk.END)
        lyrics_text.insert(tk.END, lyrics)


app = tk.Tk()
app.title("Audio to Lyrics")


import_button = tk.Button(app, text="Import Audio", command=import_audio, font=("Arial", 12))
import_button.pack(pady=10)


lyrics_text = scrolledtext.ScrolledText(app, wrap=tk.WORD, font=("Arial", 12), width=60, height=20)
lyrics_text.pack(padx=10, pady=10)


app.mainloop()
