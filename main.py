import tkinter as tk
from tkinter import ttk

class main_window(tk.Tk):
    def __init__(self):
        super().__init__()

        self.first_button: ttk.Button
        self.first_label: ttk.Label

        self.configure_window()
        self.configure_widgets()
        self.pack_widgets()
    def configure_window(self):
        pass
    def configure_widgets(self):
        self.first_button=ttk.Button()