import ttkbootstrap as tb
from ttkbootstrap.constants import *
from tkinter import messagebox
from db import DBConnect

class ListComp:
    def __init__(self, master):
        self._dbconnect = DBConnect()

        # Child window of the main app (no themename here)
        self._root = tb.Toplevel(master)
        self._root.title("List of Complaints")
        self._root.geometry("900x520")
        self._root.transient(master)   # stay on top of parent
        self._root.grab_set()          # modal
        self._root.focus_force()

        # ---------- Search Bar ----------
        search_frame = tb.Frame(self._root, padding=10)
        search_frame.pack(fill=X)

        tb.Label(search_frame, text="Search (Name / Phone):", bootstyle="info").pack(side=LEFT, padx=(0, 8))
        self.search_var = tb.StringVar()
        search_entry = tb.Entry(search_frame, textvariable=self.search_var, width=30)
        search_entry.pack(side=LEFT)

        tb.Button(search_frame, text="Search", bootstyle="primary", command=self.search).pack(side=LEFT, padx=8)
        tb.Button(search_frame, text="Reset", bootstyle="secondary", command=self.load_data).pack(side=LEFT)

        # ---------- Table + Scrollbar ----------
        table_frame = tb.Frame(self._root, padding=(10, 0, 10, 10))
        table_frame.pack(expand=True, fill=BOTH)

        cols = ("ID", "Name", "Gender", "Phone", "Comment")
        self.tv = tb.Treeview(
            table_frame,
            columns=cols,
            show="headings",
            bootstyle="info"
        )

        # Headings
        self.tv.heading("ID", text="ID")
        self.tv.heading("Name", text="Name")
        self.tv.heading("Gender", text="Gender")
        self.tv.heading("Phone", text="Phone")
        self.tv.heading("Comment", text="Comment")

        # Column widths
        self.tv.column("ID", width=60, anchor=CENTER)
        self.tv.column("Name", width=180)
        self.tv.column("Gender", width=90, anchor=CENTER)
        self.tv.column("Phone", width=120, anchor=CENTER)
        self.tv.column("Comment", width=380)

        # Scrollbar
        yscroll = tb.Scrollbar(table_frame, orient=VERTICAL, command=self.tv.yview, bootstyle="round")
        self.tv.configure(yscrollcommand=yscroll.set)

        self.tv.pack(side=LEFT, expand=True, fill=BOTH)
        yscroll.pack(side=RIGHT, fill=Y)

        # Striped rows (colorful)
        self.tv.tag_configure("oddrow", background="blue")   # light blue
        self.tv.tag_configure("evenrow", background="green")  # light green

        # ---------- Buttons ----------
        btn_frame = tb.Frame(self._root, padding=10)
        btn_frame.pack(fill=X)

        tb.Button(btn_frame, text="Update Selected", bootstyle="success", command=self.update_selected).pack(side=LEFT, padx=5)
        tb.Button(btn_frame, text="Delete Selected", bootstyle="danger", command=self.delete_selected).pack(side=LEFT, padx=5)

        # Keyboard shortcuts
        self.tv.bind("<Return>", lambda e: self.update_selected())
        self.tv.bind("<Delete>", lambda e: self.delete_selected())
        search_entry.bind("<Return>", lambda e: self.search())
        self._root.bind("<Escape>", lambda e: self._root.destroy())

        # Initial load
        self.load_data()

    # ---------- Data ops ----------
    def load_data(self):
        # Clear table
        for row in self.tv.get_children():
            self.tv.delete(row)

        cursor = self._dbconnect.ListRequest()
        for idx, row in enumerate(cursor):
            tag = "evenrow" if idx % 2 == 0 else "oddrow"
            self.tv.insert(
                "",
                "end",
                iid=row["ID"],  # keep ID as iid for easy update/delete
                values=(row["ID"], row["Name"], row["Gender"], row["Phone"], row["Comment"]),
                tags=(tag,)
            )

    def search(self):
        query = (self.search_var.get() or "").lower().strip()

        # Clear table
        for row in self.tv.get_children():
            self.tv.delete(row)

        cursor = self._dbconnect.ListRequest()
        idx = 0
        for row in cursor:
            if (query in row["Name"].lower()) or (query in (row["Phone"] or "").lower()):
                tag = "evenrow" if idx % 2 == 0 else "oddrow"
                self.tv.insert(
                    "",
                    "end",
                    iid=row["ID"],
                    values=(row["ID"], row["Name"], row["Gender"], row["Phone"], row["Comment"]),
                    tags=(tag,)
                )
                idx += 1

    def delete_selected(self):
        sel = self.tv.selection()
        if not sel:
            messagebox.showerror("Error", "Select a complaint to delete.")
            return

        comp_id = int(sel[0])
        if messagebox.askyesno("Confirm Delete", f"Delete complaint ID {comp_id}?"):
            self._dbconnect.Delete(comp_id)
            self.load_data()
            messagebox.showinfo("Deleted", "Complaint deleted successfully.")

    def update_selected(self):
        sel = self.tv.selection()
        if not sel:
            messagebox.showerror("Error", "Select a complaint to update.")
            return

        comp_id = int(sel[0])
        old = self.tv.item(sel, "values")  # (ID, Name, Gender, Phone, Comment)

        # ---------- Pop-up edit window ----------
        win = tb.Toplevel(self._root)
        win.title(f"Update Complaint #{comp_id}")
        win.geometry("420x420")
        win.transient(self._root)
        win.grab_set()
        win.focus_force()

        form = tb.Frame(win, padding=16)
        form.pack(fill=BOTH, expand=True)

        tb.Label(form, text="Name:", bootstyle="secondary").grid(row=0, column=0, sticky=W, pady=6)
        name_e = tb.Entry(form, width=36)
        name_e.grid(row=0, column=1, pady=6)
        name_e.insert(0, old[1])

        tb.Label(form, text="Gender:", bootstyle="secondary").grid(row=1, column=0, sticky=W, pady=6)
        gender_v = tb.StringVar(value=old[2])
        tb.Radiobutton(form, text="Male", value="male", variable=gender_v, bootstyle="success-toolbutton").grid(row=1, column=1, sticky=W, padx=(0, 8))
        tb.Radiobutton(form, text="Female", value="female", variable=gender_v, bootstyle="danger-toolbutton").grid(row=1, column=1, sticky=E)

        tb.Label(form, text="Phone:", bootstyle="secondary").grid(row=2, column=0, sticky=W, pady=6)
        phone_e = tb.Entry(form, width=36)
        phone_e.grid(row=2, column=1, pady=6)
        phone_e.insert(0, old[3])

        tb.Label(form, text="Comment:", bootstyle="secondary").grid(row=3, column=0, sticky=NW, pady=6)
        comment_t = tb.Text(form, width=34, height=6)
        comment_t.grid(row=3, column=1, pady=6)
        comment_t.insert("1.0", old[4])

        btns = tb.Frame(win, padding=(0, 8, 0, 0))
        btns.pack()
        def save():
            self._dbconnect.Update(
                comp_id,
                name_e.get().strip(),
                gender_v.get().strip(),
                phone_e.get().strip(),
                comment_t.get("1.0", "end").strip()
            )
            self.load_data()
            win.destroy()
            messagebox.showinfo("Updated", "Complaint updated successfully.")

        tb.Button(btns, text="Save Changes", bootstyle="success", command=save).pack(side=LEFT, padx=6)
        tb.Button(btns, text="Cancel", bootstyle="secondary", command=win.destroy).pack(side=LEFT, padx=6)
