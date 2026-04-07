import tkinter as tk
from tkinter import ttk
import sqlite3

DB_PATH = "people_counter.db"
REFRESH_INTERVAL = 500 

class RealTimeDisplay(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("People & Light Logger")
        self.geometry("700x500")

        tk.Label(self, text="Movement Log (People In/Out)").pack(pady=5)
        self.people_frame = tk.Frame(self)
        self.people_frame.pack(fill='both', expand=True, padx=10)

        self.people_tree = ttk.Treeview(self.people_frame, columns=("event", "count", "time"), show='headings')
        self.people_tree.heading("event", text="Type")
        self.people_tree.heading("count", text="Count")
        self.people_tree.heading("time", text="Timestamp")
        self.people_tree.pack(side='left', fill='both', expand=True)

        self.people_scroll = ttk.Scrollbar(self.people_frame, orient="vertical", command=self.people_tree.yview)
        self.people_scroll.pack(side='right', fill='y')
        self.people_tree.configure(yscrollcommand=self.people_scroll.set)

        tk.Label(self, text="Light Log").pack(pady=5)
        self.light_frame = tk.Frame(self)
        self.light_frame.pack(fill='both', expand=True, padx=10)

        self.light_tree = ttk.Treeview(self.light_frame, columns=("state", "time"), show='headings')
        self.light_tree.heading("state", text="Light State")
        self.light_tree.heading("time", text="Timestamp")
        self.light_tree.pack(side='left', fill='both', expand=True)

        self.light_scroll = ttk.Scrollbar(self.light_frame, orient="vertical", command=self.light_tree.yview)
        self.light_scroll.pack(side='right', fill='y')
        self.light_tree.configure(yscrollcommand=self.light_scroll.set)

        self.last_people_id = 0
        self.last_light_id = 0

        self.update_data()

    def update_data(self):
        try:
            conn = sqlite3.connect(DB_PATH)
            cursor = conn.cursor()

            cursor.execute("SELECT id, event, count, timestamp FROM movement_log WHERE id > ? ORDER BY id ASC", (self.last_people_id,))
            new_people = cursor.fetchall()
            for row in new_people:
                self.people_tree.insert('', 'end', values=(row[1], row[2], row[3]))
                self.last_people_id = row[0]

            if new_people:
                self.people_tree.yview_moveto(1.0)

            cursor.execute("SELECT id, light, timestamp FROM light_log WHERE id > ? ORDER BY id ASC", (self.last_light_id,))
            new_light = cursor.fetchall()
            for row in new_light:
                self.light_tree.insert('', 'end', values=(row[1], row[2]))
                self.last_light_id = row[0]

            if new_light:
                self.light_tree.yview_moveto(1.0)

            conn.close()
        except Exception as e:
            print("Error updating GUI:", e)

        self.after(REFRESH_INTERVAL, self.update_data)

if __name__ == "__main__":
    app = RealTimeDisplay()
    app.mainloop()
