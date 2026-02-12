import tkinter as tk
from tkinter import ttk, messagebox
from PIL import Image, ImageTk
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from io import BytesIO
import requests
import threading
import os

SCOPES = ['https://www.googleapis.com/auth/youtube.force-ssl']

# Define Categories and their Keywords
CATEGORY_KEYWORDS = {
    "Tech": ["tech", "gadgets", "coding", "programming", "technology", "developer"],
    "Finance": ["finance", "stocks", "investing", "investment", "cryptocurrency", "money"],
    "Entertainment": ["movie", "music", "comedy", "show", "tv", "entertainment"],
    "Education": ["learn", "tutorial", "school", "education", "university", "academy"],
    "Gaming": ["gaming", "gameplay", "gamer", "streaming", "gaming"],
    "News": ["news", "current affairs", "headlines", "breaking news"],
    "Music": ["music", "songs", "band", "album"],
    "Others": []  # Catch-all category for channels that don't match specific keywords
}

class YouTubeUnsubscriber:
    def __init__(self):
        self.creds = None
        self.service = None
        self.subscriptions = []

    def authenticate(self):
        flow = InstalledAppFlow.from_client_secrets_file('client_secret.json', SCOPES)
        self.creds = flow.run_local_server(port=0)
        self.service = build('youtube', 'v3', credentials=self.creds)

    def fetch_subscriptions(self):
        print("Fetching subscriptions...")  # Log for debugging
        self.subscriptions.clear()
        request = self.service.subscriptions().list(
            part="snippet",
            mine=True,
            maxResults=50
        )
        while request:
            response = request.execute()
            for item in response["items"]:
                title = item["snippet"]["title"]
                description = item["snippet"].get("description", "").lower()
                category = self.categorize_channel(title, description)
                self.subscriptions.append({
                    "id": item["id"],
                    "title": title,
                    "description": description,
                    "category": category,
                    "thumbnail": item["snippet"]["thumbnails"]["default"]["url"]
                })
            request = self.service.subscriptions().list_next(request, response)
        print(f"Total subscriptions fetched: {len(self.subscriptions)}")  # Log for debugging

    def categorize_channel(self, title, description):
        # Combine title and description to match keywords for category
        text = title.lower() + " " + description
        for category, keywords in CATEGORY_KEYWORDS.items():
            for keyword in keywords:
                if keyword in text:
                    return category
        return "Others"  # Default category if no match found

    def unsubscribe(self, sub_id):
        self.service.subscriptions().delete(id=sub_id).execute()

class App:
    def __init__(self, root):
        self.root = root
        self.yt = YouTubeUnsubscriber()
        self.channel_vars = {}
        self.channel_frames = {}
        self.thumbnails = {}

        self.root.title("YouTube Bulk Unsubscriber")
        self.root.geometry("700x600")

        self.top_frame = tk.Frame(root)
        self.top_frame.pack(fill=tk.X)

        tk.Button(self.top_frame, text="Select All", command=self.select_all).pack(side=tk.LEFT)
        tk.Button(self.top_frame, text="Unselect All", command=self.unselect_all).pack(side=tk.LEFT)
        tk.Button(self.top_frame, text="Unsubscribe Selected", command=self.confirm_unsubscribe).pack(side=tk.LEFT)

        # Dropdown for Category Selection
        self.category_var = tk.StringVar()
        self.category_var.set("All")
        categories = ["All"] + list(CATEGORY_KEYWORDS.keys())
        self.category_dropdown = ttk.Combobox(self.top_frame, textvariable=self.category_var, values=categories, state="readonly")
        self.category_dropdown.pack(side=tk.RIGHT, padx=5)
        self.category_dropdown.bind("<<ComboboxSelected>>", self.update_display)

        self.search_var = tk.StringVar()
        self.search_var.trace("w", self.update_display)
        tk.Entry(self.top_frame, textvariable=self.search_var, width=30).pack(side=tk.RIGHT, padx=5)
        tk.Label(self.top_frame, text="Search:").pack(side=tk.RIGHT)

        self.canvas = tk.Canvas(root)
        self.scrollbar = ttk.Scrollbar(root, orient="vertical", command=self.canvas.yview)
        self.scroll_frame = tk.Frame(self.canvas)

        self.scroll_frame.bind("<Configure>", lambda e: self.canvas.configure(scrollregion=self.canvas.bbox("all")))
        self.canvas.create_window((0, 0), window=self.scroll_frame, anchor="nw")
        self.canvas.configure(yscrollcommand=self.scrollbar.set)

        self.canvas.pack(side="left", fill="both", expand=True)
        self.scrollbar.pack(side="right", fill="y")

        self.canvas.bind_all("<MouseWheel>", self._on_mousewheel)

        threading.Thread(target=self.load_subscriptions).start()

    def _on_mousewheel(self, event):
        self.canvas.yview_scroll(-1 * int(event.delta / 120), "units")

    def load_subscriptions(self):
        self.yt.authenticate()
        self.yt.fetch_subscriptions()  # This should now properly load subscriptions
        self.populate_list()

    def populate_list(self):
        for widget in self.scroll_frame.winfo_children():
            widget.destroy()

        self.channel_vars.clear()
        self.channel_frames.clear()

        if not self.yt.subscriptions:
            print("No subscriptions available.")  # Log for debugging
            return

        for sub in self.yt.subscriptions:
            var = tk.BooleanVar()
            self.channel_vars[sub["id"]] = var

            frame = tk.Frame(self.scroll_frame, pady=5)
            frame.pack(fill=tk.X, padx=5)

            try:
                img_data = requests.get(sub["thumbnail"]).content
                img = Image.open(BytesIO(img_data))
                img = img.resize((50, 50))
                photo = ImageTk.PhotoImage(img)
                self.thumbnails[sub["id"]] = photo
                tk.Label(frame, image=photo).pack(side=tk.LEFT)
            except:
                pass

            cb = tk.Checkbutton(frame, text=sub["title"], variable=var, anchor="w")
            cb.pack(fill=tk.X, padx=10)

            self.channel_frames[sub["id"]] = frame

    def update_display(self, *args):
        query = self.search_var.get().lower()
        selected_category = self.category_var.get()

        for sub in self.yt.subscriptions:
            frame = self.channel_frames.get(sub["id"])
            if frame:
                # Filter by category
                if selected_category != "All" and sub["category"] != selected_category:
                    frame.pack_forget()
                    continue

                # Filter by search
                if query not in sub["title"].lower() and query not in sub["description"].lower():
                    frame.pack_forget()
                    continue

                frame.pack(fill=tk.X, padx=5)

    def select_all(self):
        for var in self.channel_vars.values():
            var.set(True)

    def unselect_all(self):
        for var in self.channel_vars.values():
            var.set(False)

    def confirm_unsubscribe(self):
        selected = [sub_id for sub_id, var in self.channel_vars.items() if var.get()]
        if not selected:
            messagebox.showinfo("Info", "No channels selected.")
            return

        if not messagebox.askyesno("Confirm", f"Unsubscribe from {len(selected)} selected channels?"):
            return

        threading.Thread(target=self.run_unsubscribe, args=(selected,)).start()

    def run_unsubscribe(self, selected_ids):
        for sub_id in selected_ids:
            try:
                self.yt.unsubscribe(sub_id)
                frame = self.channel_frames[sub_id]
                frame.destroy()
            except Exception as e:
                print(f"Failed to unsubscribe from {sub_id}: {e}")

if __name__ == "__main__":
    root = tk.Tk()
    app = App(root)
    root.mainloop()

#  python update_unsub.py