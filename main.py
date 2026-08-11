import tkinter as tk
from tkinter import ttk
from deep_translator import GoogleTranslator
def translate_text():
    text=input_text.get("1.0",tk.END)
    source=source_lang.get()
    target=target_lang.get()
    if text:
        translated=GoogleTranslator(source=source,target=target).translate(text)
        output_text.delete("1.0",tk.END)
        output_text.insert(tk.END,translated)
root=tk.Tk()
root.title("Language Translator")
root.geometry("600x500")
tk.Label(root,text="Enter Text").pack()
input_text=tk.Text(root,width=60,height=7)
input_text.pack()
languages=["english","telugu","marathi","french","german"]
source_lang=ttk.Combobox(root,values=languages)
source_lang.set("english")
source_lang.pack(pady=5)
target_lang=ttk.Combobox(root,values=languages)

target_lang.set("hindi")
target_lang.pack(pady=5)
tk.Button(root,text="Translate",command=translate_text).pack(pady=10)
tk.Label(root,text="Translated Text").pack()
output_text=tk.Text(root,height=7,width=60)
output_text.pack()
root.mainloop()
