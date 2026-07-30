import tkinter as tk
from tkinter import filedialog, messagebox
import hashlib

selected_file = ""


# ---------------- FUNCTIONS ---------------- #

def browse():
    global selected_file
    selected_file = filedialog.askopenfilename()

    if selected_file:
        file_label.config(
            text="📄 " + selected_file,
            fg="#00ff99"
        )


def generate():

    if selected_file == "":
        messagebox.showwarning("Warning", "Please select a file.")
        return

    algorithm = algo.get()

    h = hashlib.new(algorithm)

    with open(selected_file, "rb") as f:

        while chunk := f.read(4096):
            h.update(chunk)

    hash_value = h.hexdigest()

    output.delete(1.0, tk.END)
    output.insert(tk.END, hash_value)

    status.config(
        text="✅ Hash Generated Successfully",
        fg="lightgreen"
    )


def verify():

    if selected_file == "":
        messagebox.showwarning("Warning", "Please select a file.")
        return

    original = user_hash.get()

    algorithm = algo.get()

    h = hashlib.new(algorithm)

    with open(selected_file, "rb") as f:

        while chunk := f.read(4096):
            h.update(chunk)

    new_hash = h.hexdigest()

    if new_hash.lower() == original.lower():

        status.config(
            text="✅ Integrity Verified",
            fg="lightgreen"
        )

        messagebox.showinfo(
            "Verification",
            "File Integrity Verified"
        )

    else:

        status.config(
            text="❌ File Modified",
            fg="red"
        )

        messagebox.showerror(
            "Verification",
            "File Integrity Failed"
        )


def copy_hash():

    text = output.get(1.0, tk.END).strip()

    if text:
        root.clipboard_clear()
        root.clipboard_append(text)

        messagebox.showinfo(
            "Copied",
            "Hash copied to clipboard!"
        )


# ---------------- WINDOW ---------------- #

root = tk.Tk()

root.title("🔐 Hash Generator & Verifier")

root.geometry("850x650")

root.configure(bg="#111827")

# ---------------- TITLE ---------------- #

title = tk.Label(
    root,
    text="🛡 HASH GENERATOR & VERIFIER",
    bg="#111827",
    fg="#00ff99",
    font=("Segoe UI", 24, "bold")
)

title.pack(pady=20)

subtitle = tk.Label(
    root,
    text="MD5 • SHA1 • SHA256 • SHA512",
    bg="#111827",
    fg="white",
    font=("Calibri", 12)
)

subtitle.pack()

# ---------------- FRAME ---------------- #

frame = tk.Frame(
    root,
    bg="#1f2937",
    bd=3,
    relief="ridge"
)

frame.pack(pady=20, padx=20, fill="both")

# Browse Button

browse_btn = tk.Button(

    frame,

    text="📂 Browse File",

    command=browse,

    bg="#2563eb",

    fg="white",

    font=("Segoe UI", 11, "bold"),

    width=18

)

browse_btn.pack(pady=15)

file_label = tk.Label(

    frame,

    text="No File Selected",

    bg="#1f2937",

    fg="white",

    font=("Calibri",11)

)

file_label.pack()

# Algorithm

tk.Label(

    frame,

    text="🔑 Select Algorithm",

    bg="#1f2937",

    fg="white",

    font=("Segoe UI",12,"bold")

).pack(pady=8)

algo = tk.StringVar(value="sha256")

option = tk.OptionMenu(

    frame,

    algo,

    "md5",

    "sha1",

    "sha256",

    "sha512"

)

option.config(

    bg="#374151",

    fg="white",

    font=("Calibri",11)

)

option.pack()

# Generate Button

tk.Button(

    frame,

    text="⚡ Generate Hash",

    command=generate,

    bg="#10b981",

    fg="white",

    font=("Segoe UI",11,"bold"),

    width=18

).pack(pady=15)

# Output

output = tk.Text(

    frame,

    height=5,

    width=70,

    bg="#0f172a",

    fg="#00ff99",

    insertbackground="white",

    font=("Consolas",11)

)

output.pack(pady=10)

# Copy

tk.Button(

    frame,

    text="📋 Copy Hash",

    command=copy_hash,

    bg="#f59e0b",

    fg="black",

    font=("Segoe UI",10,"bold")

).pack()

# Verification

tk.Label(

    frame,

    text="🔍 Enter Original Hash",

    bg="#1f2937",

    fg="white",

    font=("Segoe UI",12,"bold")

).pack(pady=10)

user_hash = tk.Entry(

    frame,

    width=80,

    font=("Consolas",10)

)

user_hash.pack()

tk.Button(

    frame,

    text="🛡 Verify Integrity",

    command=verify,

    bg="#dc2626",

    fg="white",

    font=("Segoe UI",11,"bold"),

    width=18

).pack(pady=15)

status = tk.Label(

    frame,

    text="Ready",

    bg="#1f2937",

    fg="cyan",

    font=("Segoe UI",12,"bold")

)

status.pack(pady=10)

footer = tk.Label(

    root,

    text="Cybersecurity Tool • Developed in Python",

    bg="#111827",

    fg="gray",

    font=("Calibri",10)

)

footer.pack(side="bottom", pady=10)

root.mainloop()