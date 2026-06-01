# TechG💻

# IMPORTS
import tkinter as tk
from PIL import ImageTk, Image
from tkinter import messagebox as mb
from tkinter import ttk
import webbrowser
import mysql.connector

# MYSQL CONNECTION
mycon = mysql.connector.connect(host="localhost", user="root", passwd="changeit101", database="TechG")
cursor = mycon.cursor()

# PCs
def open_new_page4():
    frame.pack_forget()
    frame1.pack()
    frame1.configure(bg="white")

    # Tower PCs
    def tower():
        frame1.pack_forget()
        frame11.pack()
        frame11.configure(bg="white")

        label = tk.Label(frame11, text="TechG", font=("Copperplate", 100))
        label.pack()

        label = tk.Label(frame11, text="Find PCs", font=("Academy Engraved LET", 40), bg="white", fg="black")
        label.pack()

        dropdown = ttk.Combobox(frame11, values=options)
        dropdown.bind("<<ComboboxSelected>>")
        dropdown.current(0)
        dropdown.pack(padx=0, pady=0)

        def on_row_click(event):
            item = tbl_treeview3.selection()[0]
            values = tbl_treeview3.item(item, "values")
            if values:
                url = values[10]
                webbrowser.open_new(url)

        def show_towpc(brand):
            for item in tbl_treeview3.get_children():
                tbl_treeview3.delete(item)

            frame3.configure(bg="white")

            cursor.execute("select * from towpc where brand = '{}'".format(brand))
            data = cursor.fetchall()

            tbl_treeview3["columns"] = ("brand", "name", "processor", "graphics", "memory", "storage", "psu",
                                        "weight", "dimensions", "price")
            tbl_treeview3.heading("#1", text="Brand")
            tbl_treeview3.heading("#2", text="Name")
            tbl_treeview3.heading("#3", text="Processor")
            tbl_treeview3.heading("#4", text="Graphics")
            tbl_treeview3.heading("#5", text="Memory")
            tbl_treeview3.heading("#6", text="Storage")
            tbl_treeview3.heading("#7", text="PSU")
            tbl_treeview3.heading("#8", text="Weight")
            tbl_treeview3.heading("#9", text="Dimensions")
            tbl_treeview3.heading("#10", text="Price-SGD")

            for ele in data:
                tbl_treeview3.insert("", "end", values=ele)
                tbl_treeview3.bind("<ButtonRelease-1>", on_row_click)
                tbl_treeview3.pack()

            if brand == 'ASUS':
                HP1.pack_forget()
                DELL2.pack_forget()
                ACER2.pack_forget()
                ASUS2.pack()
            elif brand == 'HP':
                ASUS2.pack_forget()
                DELL2.pack_forget()
                ACER2.pack_forget()
                HP1.pack()
            elif brand == 'ACER':
                ASUS2.pack_forget()
                DELL2.pack_forget()
                HP1.pack_forget()
                ACER2.pack()
            elif brand == 'DELL':
                ACER2.pack_forget()
                HP1.pack_forget()
                ASUS2.pack_forget()
                DELL2.pack()

        def prange2(so1, so2):

            def on_row_click(event):
                item = tbl_treev3.selection()[0]
                values = tbl_treev3.item(item, "values")
                if values:
                    url = values[10]
                    webbrowser.open_new(url)

            cursor.execute("select * from towpc where price between {} and {} order by price".format(so1, so2))
            data = cursor.fetchall()

            tbl_treev3["columns"] = ("brand", "name", "os", "processor", "display", "memory", "storage", "psu",
                                     "weight", "dimensions", "price")
            tbl_treev3.heading("#1", text="Brand")
            tbl_treev3.heading("#2", text="Name")
            tbl_treev3.heading("#3", text="Processor")
            tbl_treev3.heading("#4", text="Graphics")
            tbl_treev3.heading("#5", text="Memory")
            tbl_treev3.heading("#6", text="Storage")
            tbl_treev3.heading("#7", text="PSU")
            tbl_treev3.heading("#8", text="Weight")
            tbl_treev3.heading("#9", text="Dimensions")
            tbl_treev3.heading("#10", text="Price-SGD")

            for ele in data:
                tbl_treev3.insert("", "end", values=ele)
                tbl_treev3.bind("<ButtonRelease-1>", on_row_click)
                tbl_treev3.pack()

        def brand():
            selected_option = dropdown.get()

            # Tower PC by Brand
            if selected_option == "Brand":
                button1 = tk.Button(frame11, text="ASUS", command=lambda: show_towpc('ASUS'),
                                    highlightbackground="white")
                button1.pack(side=tk.LEFT, expand=True, fill="both")

                button2 = tk.Button(frame11, text="DELL", command=lambda: show_towpc('DELL'),
                                    highlightbackground="white")
                button2.pack(side=tk.LEFT, expand=True, fill="both")

                button3 = tk.Button(frame11, text="HP", command=lambda: show_towpc('HP'), highlightbackground="white")
                button3.pack(side=tk.LEFT, expand=True, fill="both")

                button4 = tk.Button(frame11, text="ACER", command=lambda: show_towpc('ACER'),
                                    highlightbackground="white")
                button4.pack(side=tk.LEFT, expand=True, fill="both")

            # Tower PC by Price
            if selected_option == "Price":
                frame11.pack_forget()
                frame12.pack()

                var1 = tk.StringVar()
                var2 = tk.StringVar()

                label = tk.Label(frame12, text="Price", font=("Academy Engraved LET", 80), bg="white", fg="black",
                                 highlightbackground="white")
                label.pack(fill="both")

                canvas3 = tk.Canvas(frame12, width=500, height=1000, bg='white')
                canvas3.pack(side=tk.LEFT, fill="both")

                label = tk.Label(canvas3, text="Minimum Price ⬇️", font=("Big Caslon", 20), bg="white",
                                 fg="black")
                label.pack(fill="both")

                w1 = tk.Scale(canvas3, from_=200.00, to=4000.00, variable=var1, orient="horizontal", bg="white",
                              fg="black",
                              font=("courier new", 20))
                w1.pack(fill="both")

                label = tk.Label(canvas3, text="Maximum Price ⬆️️", font=("Big Caslon", 20), bg="white",
                                 fg="black")
                label.pack(fill="both")

                w2 = tk.Scale(canvas3, from_=200.00, to=4000.00, variable=var2, orient="horizontal", bg="white",
                              fg="black",
                              font=("courier new", 20))
                w2.pack(fill="both")

                def onProceedWithPriceRange1():
                    for item in tbl_treev3.get_children():
                        tbl_treev3.delete(item)
                    prange2(int(w1.get()), int(w2.get()))

                sbutton = tk.Button(canvas3, text="Proceed", fg="black", highlightbackground="white",
                                    font=("copperplate", 25), command=onProceedWithPriceRange1)
                sbutton.pack(fill="both")

        button = tk.Button(frame11, text="select", command=brand)
        button.pack()

        def backtowpc():
            for widget in frame11.winfo_children():
                widget.pack_forget()
            for widget in frame12.winfo_children():
                widget.pack_forget()
            for widget in frame1.winfo_children():
                widget.pack_forget()
            frame12.pack_forget()
            frame11.pack_forget()
            frame1.pack_forget()
            lbbutton.pack_forget()
            frame.pack()

        lbbutton = tk.Button(root, text="⇤", highlightbackground="white", command=backtowpc)
        lbbutton.pack(side="bottom")

    # All-In-One PCs
    def aio():
        frame1.pack_forget()

        frame21.pack()
        frame21.configure(bg="white")

        label = tk.Label(frame21, text="TechG", font=("Copperplate", 100))
        label.pack()

        label = tk.Label(frame21, text="Find PCs", font=("Academy Engraved LET", 40), bg="white", fg="black")
        label.pack()

        dropdown = ttk.Combobox(frame21, values=options)
        dropdown.bind("<<ComboboxSelected>>")
        dropdown.current(0)
        dropdown.pack(padx=0, pady=0)

        def on_row_click(event):
            item = tbl_treeview2.selection()[0]
            values = tbl_treeview2.item(item, "values")
            if values:
                url = values[11]
                webbrowser.open_new(url)

        def show_aiopc(brand):
            for item in tbl_treeview2.get_children():
                tbl_treeview2.delete(item)

            frame3.configure(bg="white")

            cursor.execute("select * from aiopc where brand = '{}'".format(brand))
            data = cursor.fetchall()

            tbl_treeview2["columns"] = ("brand", "name", "os", "processor", "display", "memory", "storage", "psu",
                                        "weight", "dimensions", "price")
            tbl_treeview2.heading("#1", text="Brand")
            tbl_treeview2.heading("#2", text="Name")
            tbl_treeview2.heading("#3", text="OS")
            tbl_treeview2.heading("#4", text="Processor")
            tbl_treeview2.heading("#5", text="Display")
            tbl_treeview2.heading("#6", text="Memory")
            tbl_treeview2.heading("#7", text="Storage")
            tbl_treeview2.heading("#8", text="PSU")
            tbl_treeview2.heading("#9", text="Weight")
            tbl_treeview2.heading("#10", text="Dimensions")
            tbl_treeview2.heading("#11", text="Price-SGD")

            for ele in data:
                tbl_treeview2.insert("", "end", values=ele)
                tbl_treeview2.bind("<ButtonRelease-1>", on_row_click)
                tbl_treeview2.pack()

            if brand == 'ASUS':
                HP.pack_forget()
                DELL1.pack_forget()
                ACER1.pack_forget()
                ASUS1.pack()
            elif brand == 'HP':
                ASUS1.pack_forget()
                DELL1.pack_forget()
                ACER1.pack_forget()
                HP.pack()
            elif brand == 'ACER':
                ASUS1.pack_forget()
                DELL1.pack_forget()
                HP.pack_forget()
                ACER1.pack()
            elif brand == 'DELL':
                ACER1.pack_forget()
                HP.pack_forget()
                ASUS1.pack_forget()
                DELL1.pack()

        def prange1(so1, so2):

            def on_row_click(event):
                item = tbl_treev2.selection()[0]
                values = tbl_treev2.item(item, "values")
                if values:
                    url = values[11]
                    webbrowser.open_new(url)

            cursor.execute("select * from aiopc where price between {} and {} order by price".format(so1, so2))
            data = cursor.fetchall()

            tbl_treev2["columns"] = ("brand", "name", "os", "processor", "display", "memory", "storage", "psu",
                                     "weight", "dimensions", "price")
            tbl_treev2.heading("#1", text="Brand")
            tbl_treev2.heading("#2", text="Name")
            tbl_treev2.heading("#3", text="OS")
            tbl_treev2.heading("#4", text="Processor")
            tbl_treev2.heading("#5", text="Display")
            tbl_treev2.heading("#6", text="Memory")
            tbl_treev2.heading("#7", text="Storage")
            tbl_treev2.heading("#8", text="PSU")
            tbl_treev2.heading("#9", text="Weight")
            tbl_treev2.heading("#10", text="Dimensions")
            tbl_treev2.heading("#11", text="Price-SGD")

            for ele in data:
                tbl_treev2.insert("", "end", values=ele)
                tbl_treev2.bind("<ButtonRelease-1>", on_row_click)
                tbl_treev2.pack()

        def brand():
            selected_option = dropdown.get()

            # ALL-IN-ONE PCs by Brand
            if selected_option == "Brand":
                button1 = tk.Button(frame21, text="ASUS", command=lambda: show_aiopc('ASUS'),
                                    highlightbackground="white")
                button1.pack(side=tk.LEFT, expand=True, fill="both")

                button2 = tk.Button(frame21, text="DELL", command=lambda: show_aiopc('DELL'),
                                    highlightbackground="white")
                button2.pack(side=tk.LEFT, expand=True, fill="both")

                button3 = tk.Button(frame21, text="HP", command=lambda: show_aiopc('HP'), highlightbackground="white")
                button3.pack(side=tk.LEFT, expand=True, fill="both")

                button4 = tk.Button(frame21, text="ACER", command=lambda: show_aiopc('ACER'),
                                    highlightbackground="white")
                button4.pack(side=tk.LEFT, expand=True, fill="both")

            # ALL-IN-ONE PCs by Price
            if selected_option == "Price":
                frame21.pack_forget()
                frame22.pack()

                var1 = tk.StringVar()
                var2 = tk.StringVar()

                label = tk.Label(frame22, text="Price", font=("Academy Engraved LET", 80), bg="white", fg="black",
                                 highlightbackground="white")
                label.pack(fill="both")

                canvas2 = tk.Canvas(frame22, width=500, height=1000, bg='white')
                canvas2.pack(side=tk.LEFT, fill="both")

                label = tk.Label(canvas2, text="Minimum Price ⬇️", font=("Big Caslon", 20), bg="white",
                                 fg="black")
                label.pack(fill="both")

                w1 = tk.Scale(canvas2, from_=200.00, to=2940.00, variable=var1, orient="horizontal", bg="white",
                              fg="black",
                              font=("courier new", 20))
                w1.pack(fill="both")

                label = tk.Label(canvas2, text="Maximum Price ⬆️️", font=("Big Caslon", 20), bg="white",
                                 fg="black")
                label.pack(fill="both")

                w2 = tk.Scale(canvas2, from_=200.00, to=2940.00, variable=var2, orient="horizontal", bg="white",
                              fg="black",
                              font=("courier new", 20))
                w2.pack(fill="both")

                def onProceedWithPriceRange1():
                    for item in tbl_treev2.get_children():
                        tbl_treev2.delete(item)
                    prange1(int(w1.get()), int(w2.get()))

                sbutton = tk.Button(canvas2, text="Proceed", fg="black", highlightbackground="white",
                                    font=("copperplate", 25), command=onProceedWithPriceRange1)
                sbutton.pack(fill="both")

        button = tk.Button(frame21, text="select", command=brand)
        button.pack()

        def backaiopc():
            for widget in frame21.winfo_children():
                widget.pack_forget()
            for widget in frame22.winfo_children():
                widget.pack_forget()
            for widget in frame1.winfo_children():
                widget.pack_forget()
            frame21.pack_forget()
            frame22.pack_forget()
            frame1.pack_forget()
            lbbutton.pack_forget()
            frame.pack()

        lbbutton = tk.Button(root, text="⇤", highlightbackground="white", command=backaiopc)
        lbbutton.pack(side="bottom")

    label = tk.Label(frame1, text="TechG", font=("Copperplate", 50), fg="black")
    label.pack()

    label = tk.Label(frame1, text="Configure Your PC", font=("Academy Engraved LET", 40), bg="white", fg="black")
    label.pack(padx=15, pady=20)

    button = tk.Button(frame1, image=photo15, highlightbackground="white", command=tower)
    button.pack(side=tk.LEFT, fill="both")

    button = tk.Button(frame1, image=photo14, highlightbackground="white", command=aio)
    button.pack(side=tk.LEFT, fill="both")


# PHONES
def open_new_page3():
    frame.pack_forget()
    frame31.pack()
    frame31.configure(bg="white")

    label = tk.Label(frame31, text="TechG", font=("Copperplate", 100))
    label.pack()

    label = tk.Label(frame31, text="Find Mobile Phones", font=("Academy Engraved LET", 40), bg="white", fg="black")
    label.pack()

    dropdown = ttk.Combobox(frame31, values=options)
    dropdown.bind("<<ComboboxSelected>>")
    dropdown.current(0)
    dropdown.pack(padx=0, pady=0)

    def on_row_click(event):
        item = tbl_treeview1.selection()[0]
        values = tbl_treeview1.item(item, "values")
        if values:
            url = values[10]
            webbrowser.open_new(url)

    def show_phones(brand):
        for item in tbl_treeview1.get_children():
            tbl_treeview1.delete(item)

        frame3.configure(bg="white")

        cursor.execute("select * from phones where brand = '{}'".format(brand))
        data = cursor.fetchall()

        tbl_treeview1["columns"] = (
            "brand", "name", "display", "camera", "battery", "processor", "storage", "screen_size", "sim", "price")
        tbl_treeview1.heading("#1", text="Brand")
        tbl_treeview1.heading("#2", text="Name")
        tbl_treeview1.heading("#3", text="Display")
        tbl_treeview1.heading("#4", text="Camera")
        tbl_treeview1.heading("#5", text="Battery")
        tbl_treeview1.heading("#6", text="Processor")
        tbl_treeview1.heading("#7", text="Storage")
        tbl_treeview1.heading("#8", text="Screen_Size")
        tbl_treeview1.heading("#9", text="Sim")
        tbl_treeview1.heading("#10", text="Price-SGD")

        for ele in data:
            tbl_treeview1.insert("", "end", values=ele)
            tbl_treeview1.bind("<ButtonRelease-1>", on_row_click)
        tbl_treeview1.pack()

        if brand == 'APPLE':
            ONEPLUS.pack_forget()
            SAMSUNG.pack_forget()
            XIAOMI.pack_forget()
            VIVO.pack_forget()
            APPLE1.pack()
        elif brand == 'ONEPLUS':
            APPLE1.pack_forget()
            SAMSUNG.pack_forget()
            XIAOMI.pack_forget()
            VIVO.pack_forget()
            ONEPLUS.pack()
        elif brand == 'SAMSUNG':
            ONEPLUS.pack_forget()
            APPLE1.pack_forget()
            XIAOMI.pack_forget()
            VIVO.pack_forget()
            SAMSUNG.pack()
        elif brand == 'XIAOMI':
            ONEPLUS.pack_forget()
            APPLE1.pack_forget()
            SAMSUNG.pack_forget()
            VIVO.pack_forget()
            XIAOMI.pack()
        elif brand == 'VIVO':
            ONEPLUS.pack_forget()
            APPLE1.pack_forget()
            XIAOMI.pack_forget()
            SAMSUNG.pack_forget()
            VIVO.pack()

    def prange1(so1, so2):
        def on_row_click(event):
            item = tbl_treev1.selection()[0]
            values = tbl_treev1.item(item, "values")
            if values:
                url = values[10]
                webbrowser.open_new(url)

        cursor.execute("select * from phones where price between {} and {} order by price".format(so1, so2))
        data = cursor.fetchall()
        tbl_treev1["columns"] = (
            "brand", "name", "display", "camera", "battery", "processor", "storage", "screen_size", "sim", "price")
        tbl_treev1.heading("#1", text="Brand")
        tbl_treev1.heading("#2", text="Name")
        tbl_treev1.heading("#3", text="Display")
        tbl_treev1.heading("#4", text="Camera")
        tbl_treev1.heading("#5", text="Battery")
        tbl_treev1.heading("#6", text="Processor")
        tbl_treev1.heading("#7", text="Storage")
        tbl_treev1.heading("#8", text="Screen_Size")
        tbl_treev1.heading("#9", text="Sim")
        tbl_treev1.heading("#10", text="Price-SGD")

        for ele in data:
            tbl_treev1.insert("", "end", values=ele)
            tbl_treev1.bind("<ButtonRelease-1>", on_row_click)
        tbl_treev1.pack(fill="both")

    def pbrand():
        selected_option = dropdown.get()

        # Mobiles by Brand
        if selected_option == "Brand":
            frame31.pack()

            button1 = tk.Button(frame31, text="APPLE", command=lambda: show_phones('APPLE'),
                                highlightbackground="white")
            button1.pack(side=tk.LEFT, expand=True, fill="both")

            button2 = tk.Button(frame31, text="ONEPLUS", command=lambda: show_phones('ONEPLUS'),
                                highlightbackground="white")
            button2.pack(side=tk.LEFT, expand=True, fill="both")

            button3 = tk.Button(frame31, text="SAMSUNG", command=lambda: show_phones('SAMSUNG'),
                                highlightbackground="white")
            button3.pack(side=tk.LEFT, expand=True, fill="both")

            button4 = tk.Button(frame31, text="XIAOMI", command=lambda: show_phones('XIAOMI'),
                                highlightbackground="white")
            button4.pack(side=tk.LEFT, expand=True, fill="both")

            button5 = tk.Button(frame31, text="VIVO", command=lambda: show_phones('VIVO'), highlightbackground="white")
            button5.pack(side=tk.LEFT, expand=True, fill="both")

        # Mobiles By Price
        if selected_option == "Price":
            frame31.pack_forget()
            frame41.pack()

            var1 = tk.StringVar()
            var2 = tk.StringVar()
            label = tk.Label(frame41, text="Price", font=("Academy Engraved LET", 80), bg="white", fg="black",
                             highlightbackground="white")
            label.pack(fill="both")

            canvas1 = tk.Canvas(frame41, width=500, height=1000, bg='white')
            canvas1.pack(side=tk.LEFT, fill="both")

            label = tk.Label(canvas1, text="Minimum Price ⬇️", font=("Big Caslon", 20), bg="white", fg="black")
            label.pack(fill="both")

            w1 = tk.Scale(canvas1, from_=200.00, to=2940.00, variable=var1, orient="horizontal", bg="white", fg="black",
                          font=("courier new", 20))
            w1.pack(fill="both")

            label = tk.Label(canvas1, text="Maximum Price ⬆️️", font=("Big Caslon", 20), bg="white", fg="black")
            label.pack(fill="both")

            w2 = tk.Scale(canvas1, from_=200.00, to=2940.00, variable=var2, orient="horizontal", bg="white", fg="black",
                          font=("courier new", 20))
            w2.pack(fill="both")

            def onProceedWithPriceRange1():
                for item in tbl_treev1.get_children():
                    tbl_treev1.delete(item)
                prange1(int(w1.get()), int(w2.get()))

            sbutton = tk.Button(canvas1, text="Proceed", fg="black", highlightbackground="white",
                                font=("copperplate", 25), command=onProceedWithPriceRange1)
            sbutton.pack(fill="both")

    button = tk.Button(frame31, text="select", highlightbackground="white", command=pbrand)
    button.pack()

    def backMobile():
        for widget in frame31.winfo_children():
            widget.pack_forget()
        for widget in frame41.winfo_children():
            widget.pack_forget()
        frame31.pack_forget()
        frame41.pack_forget()
        lbbutton.pack_forget()
        frame.pack()

    lbbutton = tk.Button(root, text="⇤", highlightbackground="white", command=backMobile)
    lbbutton.pack(side="bottom")


# LAPTOPS
def open_new_page2():
    frame.pack_forget()
    frame3.pack()
    frame3.configure(bg="white")

    label1 = tk.Label(frame3, text="TechG", font=("Copperplate", 100))
    label1.pack()

    label2 = tk.Label(frame3, text="Configure Your Laptop", font=("Academy Engraved LET", 40), bg="white", fg="black")
    label2.pack()

    def on_row_click(event):
        item = tbl_treeview.selection()[0]
        values = tbl_treeview.item(item, "values")
        if values:
            url = values[7]
            webbrowser.open_new(url)

    def show_laptops(brand):
        for item in tbl_treeview.get_children():
            tbl_treeview.delete(item)

        frame3.configure(bg="white")

        cursor.execute("select * from laptops where brand = '{}'".format(brand))
        data = cursor.fetchall()

        tbl_treeview["columns"] = ("brand", "name", "processor", "memory", "storage", "display", "price")
        tbl_treeview.heading("#1", text="Brand")
        tbl_treeview.heading("#2", text="Name")
        tbl_treeview.heading("#3", text="Processor")
        tbl_treeview.heading("#4", text="Memory")
        tbl_treeview.heading("#5", text="Storage")
        tbl_treeview.heading("#6", text="Display")
        tbl_treeview.heading("#7", text="Price-SGD")

        for ele in data:
            tbl_treeview.insert("", "end", values=ele)
            tbl_treeview.bind("<ButtonRelease-1>", on_row_click)
        tbl_treeview.pack()

        if brand == 'APPLE':
            ASUS.pack_forget()
            LENOVO.pack_forget()
            ACER.pack_forget()
            DELL.pack_forget()
            APPLE.pack()
        elif brand == 'ASUS':
            APPLE.pack_forget()
            LENOVO.pack_forget()
            ACER.pack_forget()
            DELL.pack_forget()
            ASUS.pack()
        elif brand == 'LENOVO':
            ASUS.pack_forget()
            APPLE.pack_forget()
            ACER.pack_forget()
            DELL.pack_forget()
            LENOVO.pack()
        elif brand == 'ACER':
            ASUS.pack_forget()
            APPLE.pack_forget()
            LENOVO.pack_forget()
            DELL.pack_forget()
            ACER.pack()
        elif brand == 'DELL':
            ASUS.pack_forget()
            APPLE.pack_forget()
            LENOVO.pack_forget()
            ACER.pack_forget()
            DELL.pack()

    def prange(so1, so2):
        def on_row_click(event):
            item = tbl_treev.selection()[0]
            values = tbl_treev.item(item, "values")
            if values:
                url = values[7]
                webbrowser.open_new(url)

        cursor.execute("select * from laptops where price between {} and {} order by price".format(so1, so2))
        data = cursor.fetchall()
        tbl_treev["columns"] = ("brand", "name", "processor", "memory", "storage", "display", "price")
        tbl_treev.heading("#1", text="Brand")
        tbl_treev.heading("#2", text="Name")
        tbl_treev.heading("#3", text="Processor")
        tbl_treev.heading("#4", text="Memory")
        tbl_treev.heading("#5", text="Storage")
        tbl_treev.heading("#6", text="Display")
        tbl_treev.heading("#7", text="Price-SGD")
        for ele in data:
            tbl_treev.insert("", "end", values=ele)
            tbl_treev.bind("<ButtonRelease-1>", on_row_click)
        tbl_treev.pack()

    def lbrand():
        selected_option = dropdown.get()

        # Laptos by Brand
        if selected_option == "Brand":
            frame3.pack()

            button1 = tk.Button(frame3, text="ASUS", command=lambda: show_laptops('ASUS'), highlightbackground="white")
            button1.pack(side=tk.LEFT, expand=True, fill="both")

            button2 = tk.Button(frame3, text="APPLE", command=lambda: show_laptops('APPLE'),
                                highlightbackground="white")
            button2.pack(side=tk.LEFT, expand=True, fill="both")

            button3 = tk.Button(frame3, text="LENOVO", command=lambda: show_laptops('LENOVO'),
                                highlightbackground="white")
            button3.pack(side=tk.LEFT, expand=True, fill="both")

            button4 = tk.Button(frame3, text="ACER", command=lambda: show_laptops('ACER'), highlightbackground="white")
            button4.pack(side=tk.LEFT, expand=True, fill="both")

            button5 = tk.Button(frame3, text="DELL", command=lambda: show_laptops('DELL'), highlightbackground="white")
            button5.pack(side=tk.LEFT, expand=True, fill="both")

        # Laptops By Price
        if selected_option == "Price":

            frame3.pack_forget()
            frame4.pack()

            var1 = tk.StringVar()
            var2 = tk.StringVar()

            label3 = tk.Label(frame4, text="Price", font=("Academy Engraved LET", 80), bg="white", fg="black",
                              highlightbackground="white")
            label3.pack(fill="both")

            canvas1 = tk.Canvas(frame4, width=500, height=1000, bg='white')
            canvas1.pack(side=tk.LEFT, fill="both")

            label = tk.Label(canvas1, text="Minimum Price ⬇️", font=("Big Caslon", 20), bg="white", fg="black")
            label.pack(fill="both")

            w1 = tk.Scale(canvas1, from_=999.00, to=6400.00, variable=var1, orient="horizontal", bg="white", fg="black",
                          font=("courier new", 20))
            w1.pack(fill="both")

            label = tk.Label(canvas1, text="Maximum Price ⬆️️", font=("Big Caslon", 20), bg="white", fg="black")
            label.pack(fill="both")

            w2 = tk.Scale(canvas1, from_=999.00, to=6400.00, variable=var2, orient="horizontal", bg="white", fg="black",
                          font=("courier new", 20))
            w2.pack(fill="both")

            def onProceedWithPriceRange():
                for item in tbl_treev.get_children():
                    tbl_treev.delete(item)
                prange(int(w1.get()), int(w2.get()))

            sbutton2 = tk.Button(canvas1, text="Proceed", fg="black", highlightbackground="white",
                                 font=("copperplate", 25), command=onProceedWithPriceRange)
            sbutton2.pack(fill="both")

    dropdown = ttk.Combobox(frame3, values=options)
    dropdown.current(0)
    dropdown.pack(padx=0, pady=0)

    sbutton = tk.Button(frame3, text="select option", highlightbackground="white", command=lbrand)
    sbutton.pack(padx=20, pady=20)

    def backlaptop():
        for widget in frame3.winfo_children():
            widget.pack_forget()
        for widget in frame4.winfo_children():
            widget.pack_forget()
        frame3.pack_forget()
        frame4.pack_forget()
        lbbutton.pack_forget()
        frame.pack()


    lbbutton = tk.Button(root, text="⇤", highlightbackground="white", command=backlaptop)
    lbbutton.pack(side="bottom")

# 3OPTIONS
def open_new_page():
    mb.showinfo('WELCOME🙏', "💻TechG: A Buyer's Guide for the Latest Tech Products")
    root1.pack_forget()

    frame.pack()
    frame.configure(bg="white")

    label = tk.Label(frame, text="TechG", font=("Copperplate", 100))
    label.pack(padx=20, pady=20)

    label = tk.Label(frame, text="Welcome", font=("Academy Engraved LET", 60), fg="black", bg="white")
    label.pack()

    label = tk.Label(frame, text="What Do You Want to Configure?", font=("Academy Engraved LET", 60), fg="black",
                     bg="white")
    label.pack()

    button = tk.Button(frame, image=photo7, highlightbackground="white", command=open_new_page2)
    button.pack(side=tk.LEFT, fill="both")

    button = tk.Button(frame, image=photo8, font=("american typewriter", 20), bg="white", highlightbackground="white",
                       command=open_new_page3)
    button.pack(side=tk.LEFT, fill="both")

    button = tk.Button(frame, image=photo9, bg="white", highlightbackground="white", command=open_new_page4)
    button.pack(side=tk.LEFT, fill="both")


# ROOT
root = tk.Tk()
root.geometry("1500x1000")
root.title("TechG")
root.configure(bg="white")

# FRAMES
frame = tk.Frame(root)
frame1 = tk.Frame(root)
frame2 = tk.Frame(root)
frame3 = tk.Frame(root)
frame4 = tk.Frame(root)
frame31 = tk.Frame(root)
frame41 = tk.Frame(root)
frame11 = tk.Frame(root)
frame12 = tk.Frame(root)
frame21 = tk.Frame(root)
frame22 = tk.Frame(root)

# ROOT1 PACKING
root1 = tk.Frame(root)
root1.pack()

# IMAGES
image = Image.open("/Users/anbu/Desktop/TechG/TechG Pictures/TechG_logo.png")
photo = ImageTk.PhotoImage(image)

image2 = Image.open("/Users/anbu/Desktop/TechG/TechG Pictures/apple_logo.jpg")
photo2 = ImageTk.PhotoImage(image2)

image3 = Image.open("/Users/anbu/Desktop/TechG/TechG Pictures/ASUS_logo.jpeg")
photo3 = ImageTk.PhotoImage(image3)

image4 = Image.open("/Users/anbu/Desktop/TechG/TechG Pictures/lenovo_logo.png")
photo4 = ImageTk.PhotoImage(image4)

image5 = Image.open("/Users/anbu/Desktop/TechG/TechG Pictures/acer_logo.png")
photo5 = ImageTk.PhotoImage(image5)

image6 = Image.open("/Users/anbu/Desktop/TechG/TechG Pictures/dell_logo copy.png")
photo6 = ImageTk.PhotoImage(image6)

image7 = Image.open("/Users/anbu/Desktop/TechG/TechG Pictures/laptops_logo.png")
photo7 = ImageTk.PhotoImage(image7)

image8 = Image.open("/Users/anbu/Desktop/TechG/TechG Pictures/mobiles_logo.png")
photo8 = ImageTk.PhotoImage(image8)

image9 = Image.open("/Users/anbu/Desktop/TechG/TechG Pictures/PCs_logo.png")
photo9 = ImageTk.PhotoImage(image9)

image10 = Image.open("/Users/anbu/Desktop/TechG/TechG Pictures/1+_logo.jpeg")
photo10 = ImageTk.PhotoImage(image10)

image11 = Image.open("/Users/anbu/Desktop/TechG/TechG Pictures/samsung_logo.png")
photo11 = ImageTk.PhotoImage(image11)

image12 = Image.open("/Users/anbu/Desktop/TechG/TechG Pictures/images.png")
photo12 = ImageTk.PhotoImage(image12)

image13 = Image.open("/Users/anbu/Desktop/TechG/TechG Pictures/vivo_logo.jpg")
photo13 = ImageTk.PhotoImage(image13)

image14 = Image.open("/Users/anbu/Desktop/TechG/TechG Pictures/AIOPC_logo.png")
photo14 = ImageTk.PhotoImage(image14)

image15 = Image.open("/Users/anbu/Desktop/TechG/TechG Pictures/TOWPC_logo.png")
photo15 = ImageTk.PhotoImage(image15)

image16 = Image.open("/Users/anbu/Desktop/TechG/TechG Pictures/hp_logo.png")
photo16 = ImageTk.PhotoImage(image16)

# ROOT1
label = tk.Label(root1, text="TechG", font=("Copperplate", 240), fg="black", bg="white")
label.pack()

button = tk.Button(root1, text="Explore Now!", font=("canelaCall", 25), bg="white", highlightbackground="white",
                   command=open_new_page)
button.pack()

label = tk.Label(root1, image=photo, bg="white")
label.pack()

label = tk.Label(root1, text="Best View in Full Screen", font=("impact", 10), fg="black", bg="white")
label.pack(padx=10)

# DROPDOWN OPTIONS
options = ["Brand", "Price"]

# TABLES
tbl_treeview = ttk.Treeview(frame3)
tbl_treev = ttk.Treeview(frame4, height=25, selectmode="extended")
tbl_treeview1 = ttk.Treeview(frame31)
tbl_treev1 = ttk.Treeview(frame41, height=25, selectmode="extended")
tbl_treeview2 = ttk.Treeview(frame21)
tbl_treev2 = ttk.Treeview(frame22, height=25, selectmode="extended")
tbl_treeview3 = ttk.Treeview(frame11)
tbl_treev3 = ttk.Treeview(frame12, height=25, selectmode="extended")

# POP-UP MESSAGES
def exit():
    res = mb.askquestion('Exit Application',
                         'Are You Sure You want to exit?')
    if res == 'yes':
        root.destroy()

# Exit Button
button = tk.Button(root, text='Exit Application', bg="white", highlightbackground="white", command=exit)
button.pack(side="bottom")
res2 = mb.showinfo('ALERT', '💡 Best View In full Screen')

# IMAGE PACKING
APPLE = tk.Label(frame3, image=photo2, bg="white")
ASUS = tk.Label(frame3, image=photo3, bg="white")
LENOVO = tk.Label(frame3, image=photo4, bg="white")
ACER = tk.Label(frame3, image=photo5, bg="white")
DELL = tk.Label(frame3, image=photo6, bg="white")
APPLE1 = tk.Label(frame31, image=photo2, bg="white")
ONEPLUS = tk.Label(frame31, image=photo10, bg="white")
SAMSUNG = tk.Label(frame31, image=photo11, bg="white")
XIAOMI = tk.Label(frame31, image=photo12, bg="white")
VIVO = tk.Label(frame31, image=photo13, bg="white")
ASUS1 = tk.Label(frame21, image=photo3, bg="white")
DELL1 = tk.Label(frame21, image=photo6, bg="white")
ACER1 = tk.Label(frame21, image=photo5, bg="white")
HP = tk.Label(frame21, image=photo16, bg="white")
ASUS2 = tk.Label(frame11, image=photo3, bg="white")
DELL2 = tk.Label(frame11, image=photo6, bg="white")
ACER2 = tk.Label(frame11, image=photo5, bg="white")
HP1 = tk.Label(frame11, image=photo16, bg="white")

root.mainloop()