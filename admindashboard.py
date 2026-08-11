
from tkinter import *
from tkinter import messagebox


# =====================================================
# ADMIN DASHBOARD
# =====================================================

root = Tk()
root.title("Admin Dashboard")
root.geometry("1000x650")


# =====================================================
# PRODUCT LIST
# =====================================================

products = [
     ["Sudithar", 900],
    ["Jacket", 2000],
    ["Dress", 1500],
    ["Hoodie", 1800],
    ["Skirt", 1000],
    ["Shorts", 700],
    ["Sweater", 1600],
    ["Kurti", 1300],
    ["Saree", 2500],
    ["Salwar", 1800],
    ["Top", 700],
    ["Leggings", 600],
    ["Palazzo", 1100],
    ["Track Pant", 900],
    ["Cargo Pant", 1400],
    ["Formal Pant", 1300],
    ["Blazer", 2800],
    ["Coat", 3500],
    ["Crop Top", 650],
    ["Long Skirt", 1200],
    ["Night Dress", 1000],
    ["Party Wear Dress", 2200],
    ["Lehenga", 4500],
    ["Churidar", 1600],
    ["Dhoti", 900],
    ["Kurta", 1400],
    ["Tunic", 1000],
    ["Jumpsuit", 1900],
    ["Denim Jacket", 2300],
    ["Rain Coat", 1700],
    ["Winter Jacket", 3000],
    ["Sports T-Shirt", 850],
    ["Sports Shorts", 750],
    ["Printed Shirt", 950],
    ["Cotton Shirt", 850],
    ["Silk Saree", 3500],
    ["Designer Saree", 5000],
    ["Kids T-Shirt", 450],
    ["Kids Jeans", 800],
    ["Kids Dress", 1000],
    ["School Uniform", 1200],
    ["Office Shirt", 900],
    ["Office Pant", 1100],
    ["Formal Shirt", 1000],
    ["Wedding Dress", 5500],
    ["Anarkali Dress", 2800],
    ["Denim Skirt", 1300]
]




# =====================================================
# CLEAR CONTENT
# =====================================================

def clear_content():

    for widget in content_frame.winfo_children():
        widget.destroy()


# =====================================================
# DASHBOARD
# =====================================================

def dashboard():

    clear_content()

    Label(
        content_frame,
        text="Admin Dashboard",
        font=("Arial", 28, "bold")
    ).pack(pady=30)

    # Product count
    Label(
        content_frame,
        text=f"Total Products : {len(products)}",
        font=("Arial", 18)
    ).pack(pady=15)

    Label(
        content_frame,
        text="Total Orders : 0",
        font=("Arial", 18)
    ).pack(pady=15)

    Label(
        content_frame,
        text="Total Users : 0",
        font=("Arial", 18)
    ).pack(pady=15)

    Label(
        content_frame,
        text="Welcome Admin!",
        font=("Arial", 20, "bold")
    ).pack(pady=40)


# =====================================================
# VIEW PRODUCTS
# =====================================================

def view_products():

    clear_content()

    Label(
        content_frame,
        text="Manage Products",
        font=("Arial", 25, "bold")
    ).pack(pady=20)

    product_list = Listbox(
        content_frame,
        width=60,
        height=15,
        font=("Arial", 12)
    )

    product_list.pack(pady=10)

    for i, product in enumerate(products, 1):

        product_list.insert(
            END,
            f"{i}. {product[0]} - ₹{product[1]}"
        )


# =====================================================
# ADD PRODUCT
# =====================================================

def add_product():

    clear_content()

    Label(
        content_frame,
        text="Add New Product",
        font=("Arial", 25, "bold")
    ).pack(pady=25)

    Label(
        content_frame,
        text="Product Name",
        font=("Arial", 13)
    ).pack(pady=5)

    name_entry = Entry(
        content_frame,
        width=35,
        font=("Arial", 13)
    )

    name_entry.pack(pady=5)

    Label(
        content_frame,
        text="Product Price",
        font=("Arial", 13)
    ).pack(pady=5)

    price_entry = Entry(
        content_frame,
        width=35,
        font=("Arial", 13)
    )

    price_entry.pack(pady=5)

    def save_product():

        name = name_entry.get()
        price = price_entry.get()

        if name == "" or price == "":

            messagebox.showerror(
                "Error",
                "Please enter all details"
            )

            return

        try:

            price = int(price)

        except ValueError:

            messagebox.showerror(
                "Error",
                "Price must be a number"
            )

            return

        products.append([name, price])

        messagebox.showinfo(
            "Success",
            "Product added successfully"
        )

        name_entry.delete(0, END)
        price_entry.delete(0, END)

    Button(
        content_frame,
        text="ADD PRODUCT",
        command=save_product,
        bg="green",
        fg="white",
        width=20,
        height=2,
        font=("Arial", 12, "bold")
    ).pack(pady=25)


# =====================================================
# DELETE PRODUCT
# =====================================================

def delete_product():

    clear_content()

    Label(
        content_frame,
        text="Delete Product",
        font=("Arial", 25, "bold")
    ).pack(pady=20)

    product_list = Listbox(
        content_frame,
        width=60,
        height=15,
        font=("Arial", 12)
    )

    product_list.pack(pady=10)

    def refresh_list():

        product_list.delete(0, END)

        for i, product in enumerate(products, 1):

            product_list.insert(
                END,
                f"{i}. {product[0]} - ₹{product[1]}"
            )

    refresh_list()

    def delete_selected():

        selected = product_list.curselection()

        if not selected:

            messagebox.showwarning(
                "Delete",
                "Please select a product"
            )

            return

        index = selected[0]

        product_name = products[index][0]

        confirm = messagebox.askyesno(
            "Delete",
            f"Delete {product_name}?"
        )

        if confirm:

            products.pop(index)

            messagebox.showinfo(
                "Success",
                "Product deleted successfully"
            )

            refresh_list()

    Button(
        content_frame,
        text="DELETE SELECTED",
        command=delete_selected,
        bg="red",
        fg="white",
        width=20,
        height=2
    ).pack(pady=15)


# =====================================================
# ORDERS
# =====================================================

def view_orders():

    clear_content()

    Label(
        content_frame,
        text="All Orders",
        font=("Arial", 25, "bold")
    ).pack(pady=25)

    Label(
        content_frame,
        text="No orders available",
        font=("Arial", 18)
    ).pack(pady=30)


# =====================================================
# USERS
# =====================================================

def view_users():

    clear_content()

    Label(
        content_frame,
        text="Registered Users",
        font=("Arial", 25, "bold")
    ).pack(pady=25)

    Label(
        content_frame,
        text="No users available",
        font=("Arial", 18)
    ).pack(pady=30)


# =====================================================
# LOGOUT
# =====================================================

def logout():

    answer = messagebox.askyesno(
        "Logout",
        "Do you want to logout?"
    )

    if answer:

        root.destroy()


# =====================================================
# SIDEBAR
# =====================================================

sidebar = Frame(
    root,
    width=230,
    bd=2,
    relief=RIDGE
)

sidebar.pack(
    side=LEFT,
    fill=Y
)

sidebar.pack_propagate(False)


Label(
    sidebar,
    text="ADMIN PANEL",
    font=("Arial", 20, "bold")
).pack(pady=30)


Button(
    sidebar,
    text="Dashboard",
    command=dashboard,
    width=20,
    height=2
).pack(pady=7)


Button(
    sidebar,
    text="View Products",
    command=view_products,
    width=20,
    height=2
).pack(pady=7)


Button(
    sidebar,
    text="Add Product",
    command=add_product,
    width=20,
    height=2
).pack(pady=7)


Button(
    sidebar,
    text="Delete Product",
    command=delete_product,
    width=20,
    height=2
).pack(pady=7)


Button(
    sidebar,
    text="View Orders",
    command=view_orders,
    width=20,
    height=2
).pack(pady=7)


Button(
    sidebar,
    text="View Users",
    command=view_users,
    width=20,
    height=2
).pack(pady=7)


Button(
    sidebar,
    text="Logout",
    command=logout,
    bg="red",
    fg="white",
    width=20,
    height=2
).pack(
    side=BOTTOM,
    pady=25
)


# =====================================================
# CONTENT AREA
# =====================================================

content_frame = Frame(root)

content_frame.pack(
    side=LEFT,
    fill=BOTH,
    expand=True
)


# =====================================================
# START
# =====================================================

dashboard()

root.mainloop()
