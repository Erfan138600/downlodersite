import os
import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin, urlparse
import tkinter as tk
from tkinter import messagebox
from tkinter.scrolledtext import ScrolledText

def log(message):
    output_box.insert(tk.END, message + "\n")
    output_box.see(tk.END)

def download_file(url, folder):
    try:
        response = requests.get(url, timeout=10)
        if response.status_code == 200:
            filename = os.path.basename(urlparse(url).path)
            if not filename:
                filename = "index.html"

            filepath = os.path.join(folder, filename)

            with open(filepath, "wb") as f:
                f.write(response.content)

            log(f"[+] Saved: {filename}")
        else:
            log(f"[-] Failed: {url}")
    except Exception as e:
        log(f"[!] Error: {e}")

def extract_website_assets():
    site_url = url_entry.get().strip()

    if not site_url.startswith("http"):
        messagebox.showerror("Error", "Please enter valid URL (http/https)")
        return

    folder_name = "downloaded_site"
    os.makedirs(folder_name, exist_ok=True)

    try:
        response = requests.get(site_url)
        soup = BeautifulSoup(response.text, "html.parser")

        # Save HTML
        with open(os.path.join(folder_name, "index.html"), "w", encoding="utf-8") as f:
            f.write(response.text)

        log("[+] HTML saved")

        # CSS
        for link in soup.find_all("link", rel="stylesheet"):
            css_url = urljoin(site_url, link.get("href"))
            download_file(css_url, folder_name)

        # JS
        for script in soup.find_all("script"):
            if script.get("src"):
                js_url = urljoin(site_url, script.get("src"))
                download_file(js_url, folder_name)

        log("✔ Download completed!")

    except Exception as e:
        messagebox.showerror("Error", str(e))


# GUI
root = tk.Tk()
root.title("Website Asset Extractor")
root.geometry("600x450")
root.resizable(False, False)

tk.Label(root, text="Enter Website URL:", font=("Arial", 12)).pack(pady=10)

url_entry = tk.Entry(root, width=50, font=("Arial", 11))
url_entry.pack(pady=5)

download_btn = tk.Button(root, text="Download", font=("Arial", 12), command=extract_website_assets)
download_btn.pack(pady=10)

output_box = ScrolledText(root, width=70, height=15)
output_box.pack(pady=10)

footer_label = tk.Label(
    root,
    text="برنامه نویسی توسط عرفان علیخانی",
    font=("Arial", 12),
    fg="blue"
)
footer_label.place(relx=0.5, rely=1.0, anchor="s")


root.mainloop()
