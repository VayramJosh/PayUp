import tkinter as tk
from tkinter import ttk  # ttk = nicer-looking widgets

from payup.calculator import split_bill

CURRENCY = "$"  # change this to your currency symbol
GREEN, PAPER, INK, YELLOW, RED = "#14453d", "#fffef8", "#17211f", "#ffd23f", "#b3261e"


class PayUpApp:
    """A class groups the window's data and actions together."""

    def __init__(self, window):
        # __init__ runs once, when the app starts
        window.title("PayUp!")
        window.configure(bg=GREEN, padx=24, pady=24)
        window.resizable(False, False)

        # Styles: set the colours and fonts once, then reuse them
        style = ttk.Style()
        style.theme_use("clam")  # a theme that allows custom colours
        style.configure("TFrame", background=PAPER)
        style.configure("TLabel", background=PAPER, foreground=INK, font=("Helvetica", 12))
        style.configure("Title.TLabel", font=("Helvetica", 24, "bold"))
        style.configure("Each.TLabel", font=("Courier", 30, "bold"))
        style.configure("Error.TLabel", foreground=RED)
        style.configure("TButton", background=YELLOW, foreground=INK,
                        font=("Helvetica", 13, "bold"), padding=8)
        style.map("TButton", background=[("active", "#f2bd00")])  # hover colour

        # The white "receipt" that holds everything
        sheet = ttk.Frame(window, padding=24)
        sheet.grid()

        ttk.Label(sheet, text="PayUp!", style="Title.TLabel").grid(
            row=0, column=0, columnspan=2, pady=(0, 16))

        # One label and text box per question, made with a loop
        self.entries = {}
        fields = [("event", "Event name"), ("cost", "Cost"),
                  ("tip", "Tip or service charge (%)"), ("size", "People in the group")]
        for row, (key, text) in enumerate(fields, start=1):
            ttk.Label(sheet, text=text).grid(row=row, column=0, sticky="w", pady=4)
            entry = ttk.Entry(sheet, width=18, font=("Helvetica", 12))
            entry.grid(row=row, column=1, pady=4, padx=(12, 0))
            self.entries[key] = entry  # remember it so we can read it later

        ttk.Button(sheet, text="Split the bill", command=self.calculate).grid(
            row=5, column=0, columnspan=2, sticky="ew", pady=16)
        window.bind("<Return>", lambda pressed: self.calculate())  # Enter key works too

        # Empty labels that get filled in after calculating
        self.breakdown = ttk.Label(sheet, font=("Courier", 12), justify="left")
        self.breakdown.grid(row=6, column=0, columnspan=2)
        self.each = ttk.Label(sheet, style="Each.TLabel")
        self.each.grid(row=7, column=0, columnspan=2, pady=8)
        self.message = ttk.Label(sheet, wraplength=320)
        self.message.grid(row=8, column=0, columnspan=2)

        self.entries["event"].focus()  # put the cursor in the first box

    def calculate(self):
        """Runs when the button is clicked."""
        values = {key: box.get() for key, box in self.entries.items()}
        try:
            result = split_bill(values["cost"], values["tip"], values["size"])
        except ValueError as error:  # show the problem instead of crashing
            self.breakdown.config(text="")
            self.each.config(text="")
            self.message.config(text=str(error), style="Error.TLabel")
            return

        event = values["event"].strip() or "your outing"
        lines = [("Cost", f"{CURRENCY}{result['cost']:,.2f}"),
                 ("Service charge", f"{CURRENCY}{result['service']:,.2f}"),
                 ("Group size", str(result["size"])),
                 ("Grand total", f"{CURRENCY}{result['total']:,.2f}")]
        # <16 pads to the left, >14 pads to the right, so columns line up
        self.breakdown.config(text="\n".join(f"{a:<16}{b:>14}" for a, b in lines))
        self.each.config(text=f"{CURRENCY}{result['each']:,.2f}")
        self.message.config(text=f"Each person pays this for {event}.", style="TLabel")


def main():
    window = tk.Tk()       # create the window
    PayUpApp(window)       # fill it with widgets
    window.mainloop()      # keep it open and listen for clicks
