from tkinter import *
from tkinter import ttk
import json

class JobManagerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Job Application Manager")

        self.applications = []
        self.load_data()

        self.setup_ui()
        
        self.update_dashboard()

    def load_data(self):
        try:
            with open("data.json", "r") as f:
                self.applications = json.load(f)
        except (FileNotFoundError, json.JSONDecodeError):
            self.applications = []
        except Exception as e:
            with open("error_log.txt", "a") as f:
                f.write(f"[ERROR]: {e}")
                return 1

    def save_data(self):
        with open("data.json", "w") as f:
            json.dump(self.applications, f, indent=4)

    def setup_ui(self):
        self.root.title("Job Application Manager")
        frm = ttk.Frame(self.root, padding=10)
        frm.grid()
        ttk.Label(frm, text="Job Application Manager").grid(column=0, row=0)

        ttk.Button(frm, text="Add", command=self.open_add_window).grid(column=0, row=8)
        ttk.Button(frm, text="Exit", command=root.destroy).grid(column=1, row=8)
        ttk.Button(frm, text="Delete", command=self.delete_application).grid(column=2, row=8)

        self.dashboard = ttk.Treeview(frm, 
            columns=[
                "Azienda",
                "Posizione",
                "Status"
                ], 
            show="headings"
        )
    
        self.dashboard.grid(column=0, row=9, columnspan=3)
        self.dashboard.heading("Azienda", text="Azienda")
        self.dashboard.heading("Posizione", text="Posizione")
        self.dashboard.heading("Status", text="Status")

        for application in self.applications:
            self.dashboard.insert("", "end", values=(application["Employer"], application["Position"], application["Status"]))

    def update_dashboard(self):
        for item in self.dashboard.get_children(): self.dashboard.delete(item)
        for application in self.applications:
            self.dashboard.insert("", "end", values=(application["Employer"], application["Position"], application["Status"]))
        
    def delete_application(self):
        try:
            selected_item = self.dashboard.selection()[0]

            index = self.dashboard.index(selected_item)
            self.applications.pop(index)
            self.save_data()
            self.update_dashboard()
        except Exception:
            print("Nothing is selected")

    def open_add_window(self):
        self.add_window = Toplevel(self.root)
        self.add_window.title("Aggiungi Candidatura")
        self.add_window.grab_set()

        ttk.Label(self.add_window, text="Azienda:").grid(column=0, row=1)
        self.employer_name_entry = ttk.Entry(self.add_window)
        self.employer_name_entry.grid(column=1, row=1)

        ttk.Label(self.add_window, text="Posizione:").grid(column=0, row=2)
        self.position_entry = ttk.Entry(self.add_window)
        self.position_entry.grid(column=1, row=2)

        ttk.Label(self.add_window, text="Link:").grid(column=0, row=3)
        self.link_entry = ttk.Entry(self.add_window)
        self.link_entry.grid(column=1, row=3)

        ttk.Label(self.add_window, text="Data invio:").grid(column=0, row=4)
        self.date_entry = ttk.Entry(self.add_window)
        self.date_entry.grid(column=1, row=4)

        ttk.Label(self.add_window, text="Stipendio:").grid(column=0, row=5)
        self.salary_entry = ttk.Entry(self.add_window)
        self.salary_entry.grid(column=1, row=5)
    
        ttk.Label(self.add_window, text="Stato domanda: ").grid(column=0, row= 6)
        self.status = ttk.Combobox(self.add_window, values=[
            "Da inviare",
            "Inviata",
            "In attesa di colloquio",
            "Colloquio fatto",
            "Offerta ricevuta",
            "Rifiutato"
            ])
        self.status.grid(column=1, row=6)
    
    
        ttk.Label(self.add_window, text="Note:").grid(column=0, row=7)
        self.notes_entry = ttk.Entry(self.add_window)
        self.notes_entry.grid(column=1, row=7)

        ttk.Button(self.add_window, text="Save", command=self.add_application).grid(column=0, row=8)     

    def add_application(self):
        application = {
        "Employer": "",
        "Position": "",
        "Link": "",
        "Date": "",
        "Salary": "",
        "Status": "",
        "Notes": ""
        }

        application["Employer"] = self.employer_name_entry.get()
        application["Position"] = self.position_entry.get()
        application["Link"] = self.link_entry.get()
        application["Date"] = self.date_entry.get()
        application["Salary"] = self.salary_entry.get()
        application["Status"] = self.status.get()
        application["Notes"] = self.notes_entry.get()

        self.employer_name_entry.delete(0, END)
        self.position_entry.delete(0, END)
        self.link_entry.delete(0, END)
        self.date_entry.delete(0, END)
        self.salary_entry.delete(0, END)
        self.status.delete(0, END)
        self.notes_entry.delete(0, END)

        self.applications.append(application)

        self.save_data()
        self.update_dashboard()

        self.add_window.destroy()

if __name__ == "__main__":
    root = Tk()
    app = JobManagerApp(root)
    root.mainloop()

