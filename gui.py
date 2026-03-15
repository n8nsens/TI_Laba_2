import tkinter as tk
from tkinter import filedialog, messagebox
from algorithm import encrypt_decrypt
import os

BG_COLOR = "#FFC0CB"      
BTN_COLOR = "#FF738b"     
ENTRY_COLOR = "#FFD7DE"

REGISTER_SIZE = 35 
current_file_ext = ".bin"

def validate_key(new_value):
    if new_value == "":
        return True
    if all(c in '01' for c in new_value) and len(new_value) <= REGISTER_SIZE:
        return True
    return False

def open_file():
    global current_file_ext
    path = filedialog.askopenfilename()
    if path:
        try:
            current_file_ext = os.path.splitext(path)[1] or ".bin"
            with open(path, 'rb') as f:
                data = f.read()
            binary_string = ''.join(format(byte, '08b') for byte in data)
            
            text_source.config(state='normal')
            text_source.delete('1.0', tk.END)
            text_source.insert('1.0', binary_string)
            text_source.config(state='disabled')
            
            text_key_stream.config(state='normal')
            text_key_stream.delete('1.0', tk.END)
            text_key_stream.config(state='disabled')
            
            text_result.config(state='normal')
            text_result.delete('1.0', tk.END)
            text_result.config(state='disabled')
            
        except Exception as e:
            messagebox.showerror("Ошибка", f"Не удалось прочитать файл: {e}")

def save_result():
    binary_data = text_result.get('1.0', tk.END).strip()
    if not binary_data:
        messagebox.showwarning("Внимание", "Поле результата пусто!")
        return
    
    if len(binary_data) % 8 != 0:
        messagebox.showwarning("Внимание", "Длина битовой строки не кратна 8. Файл может быть поврежден.")
        binary_data = binary_data[:len(binary_data) - (len(binary_data) % 8)]

    try:
        path = filedialog.asksaveasfilename(defaultextension=current_file_ext, 
                                             filetypes=[("All files", "*.*")])
        if path:
            byte_array = bytearray()
            for i in range(0, len(binary_data), 8):
                byte_segment = binary_data[i:i+8]
                byte_array.append(int(byte_segment, 2))
            
            with open(path, 'wb') as f:
                f.write(byte_array)
            messagebox.showinfo("Успех", "Файл сохранен!")
    except Exception as e:
        messagebox.showerror("Ошибка", f"Не удалось сохранить файл: {e}")

def run_cipher(mode):
    raw_bits = text_source.get('1.0', tk.END).strip()
    key_init = key_var.get()
    
    if not raw_bits:
        messagebox.showwarning("Внимание", "Сначала откройте файл!")
        return
    if len(key_init) != REGISTER_SIZE:
        messagebox.showwarning("Внимание", f"Ключ должен содержать ровно {REGISTER_SIZE} бит!")
        return

    try:
        res_bits, stream_bits = encrypt_decrypt(raw_bits, key_init)
        
        text_key_stream.config(state='normal')
        text_key_stream.delete('1.0', tk.END)
        text_key_stream.insert('1.0', stream_bits)
        text_key_stream.config(state='disabled')
        
        text_result.config(state='normal')
        text_result.delete('1.0', tk.END)
        text_result.insert('1.0', res_bits)
        text_result.config(state='disabled')
    except Exception as e:
        messagebox.showerror("Ошибка", str(e))

root = tk.Tk()
root.title("LFSR Шифратор")
root.geometry("900x550+300+100")
root.resizable(False, False)
root.configure(bg=BG_COLOR)

key_var = tk.StringVar()
FNT = ("Arial", 11)
FNT_SMALL = ("Courier", 9)

tk.Label(root, text=f"Ключ ({REGISTER_SIZE} бит):", font=FNT, bg=BG_COLOR).place(x=40, y=30)
entry_key = tk.Entry(root, font=FNT, width=60, textvariable=key_var, validate='key', 
                     validatecommand=(root.register(validate_key), '%P'), bg=ENTRY_COLOR)
entry_key.place(x=180, y=30)

tk.Button(root, text="Открыть файл", font=FNT, command=open_file, bg=BTN_COLOR).place(x=750, y=25)
tk.Label(root, text="Исходный:", font=FNT, bg=BG_COLOR).place(x=40, y=80)

frame_source = tk.Frame(root, bg=BG_COLOR)
frame_source.place(x=40, y=110, width=820, height=100)
scroll_source = tk.Scrollbar(frame_source, orient='vertical')
text_source = tk.Text(frame_source, font=FNT_SMALL, bg=ENTRY_COLOR, 
                      yscrollcommand=scroll_source.set, wrap='char')
scroll_source.config(command=text_source.yview)
scroll_source.pack(side='right', fill='y')
text_source.pack(side='left', fill='both', expand=True)
text_source.config(state='disabled')

tk.Label(root, text="Ключ поток:", font=FNT, bg=BG_COLOR).place(x=40, y=220)
frame_key = tk.Frame(root, bg=BG_COLOR)
frame_key.place(x=40, y=250, width=820, height=80)
scroll_key = tk.Scrollbar(frame_key, orient='vertical')
text_key_stream = tk.Text(frame_key, font=FNT_SMALL, bg=ENTRY_COLOR,
                          yscrollcommand=scroll_key.set, wrap='char')
scroll_key.config(command=text_key_stream.yview)
scroll_key.pack(side='right', fill='y')
text_key_stream.pack(side='left', fill='both', expand=True)
text_key_stream.config(state='disabled')

tk.Label(root, text="Результат:", font=FNT, bg=BG_COLOR).place(x=40, y=340)
frame_result = tk.Frame(root, bg=BG_COLOR)
frame_result.place(x=40, y=370, width=820, height=100)
scroll_result = tk.Scrollbar(frame_result, orient='vertical')
text_result = tk.Text(frame_result, font=FNT_SMALL, bg=ENTRY_COLOR,
                      yscrollcommand=scroll_result.set, wrap='char')
scroll_result.config(command=text_result.yview)
scroll_result.pack(side='right', fill='y')
text_result.pack(side='left', fill='both', expand=True)
text_result.config(state='disabled')

tk.Button(root, text="Шифровать", font=FNT, command=lambda: run_cipher('encrypt'), bg=BTN_COLOR).place(x=40, y=490)
tk.Button(root, text="Дешифровать", font=FNT, command=lambda: run_cipher('decrypt'), bg=BTN_COLOR).place(x=160, y=490)
tk.Button(root, text="Сохранить файл", font=FNT, command=save_result, bg=BTN_COLOR).place(x=400, y=490)
tk.Button(root, text="Очистить", font=FNT, command=lambda: [
    key_var.set(""),
    text_source.config(state='normal'), text_source.delete('1.0', tk.END), text_source.config(state='disabled'),
    text_key_stream.config(state='normal'), text_key_stream.delete('1.0', tk.END), text_key_stream.config(state='disabled'),
    text_result.config(state='normal'), text_result.delete('1.0', tk.END), text_result.config(state='disabled')
], bg=BTN_COLOR).place(x=780, y=490)

root.mainloop()