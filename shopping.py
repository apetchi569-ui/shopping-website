
from tkinter import *
from tkinter import messagebox


# =========================================================
# PRODUCT CLASS
# =========================================================

class Product:
    def __init__(self, name, price, product_id):
        self.name = name
        self.price = price
        self.product_id = product_id


# =========================================================
# CLOTHING CLASS
# =========================================================

class Clothing(Product):
    def __init__(self, name, price, product_id, size):
        super().__init__(name, price, product_id)
        self.size = size


# =========================================================
# ELECTRONICS CLASS
# =========================================================

class Electronics(Product):
    def __init__(self, name, price, product_id, brand):
        super().__init__(name, price, product_id)
        self.brand = brand


# =========================================================
# CUSTOMER CLASS
# =========================================================

class Customer:
    def __init__(self, name, cid):
        self.name = name
        self.customer_id = cid
        self.cart = []
        self.orders = []

    def add_to_cart(self, product):
        self.cart.append(product)

    def remove_from_cart(self, index):
        if 0 <= index < len(self.cart):
            self.cart.pop(index)


# =========================================================
# ORDER CLASS
# =========================================================

class Order:
    def __init__(self, customer, products):
        self.customer = customer
        self.products = products
        self.total_amount = 0

    def calculate_total(self):
        self.total_amount = sum(
            product.price for product in self.products
        )


# =========================================================
# PRODUCTS
# =========================================================

products = [

    # Clothing
    Clothing("T-Shirt", 500, 101, "L"),
    Clothing("Jeans", 1200, 102, "32"),
    Clothing("Shirt", 800, 103, "M"),
    Clothing("Sudithar", 900, 104, "M"),
    Clothing("Jacket", 2000, 105, "XL"),
    Clothing("Dress", 1500, 106, "M"),
    Clothing("Hoodie", 1800, 107, "L"),
    Clothing("Skirt", 1000, 108, "M"),
    Clothing("Shorts", 700, 109, "32"),
    Clothing("Sweater", 1600, 110, "XL"),
    Clothing("Kurti", 1300, 111, "M"),

    # Electronics
    Electronics("Watch", 2000, 201, "Titan"),
    Electronics("Mobile", 15000, 202, "Samsung"),
    Electronics("Laptop", 55000, 203, "Dell"),
    Electronics("Headphones", 2500, 204, "Sony"),
    Electronics("Television", 30000, 205, "LG"),
    Electronics("Tablet", 18000, 206, "Lenovo"),
    Electronics("Camera", 40000, 207, "Canon"),
    Electronics("Speaker", 3500, 208, "JBL"),
    Electronics("Smartwatch", 5000, 209, "Apple"),
    Electronics("Keyboard", 1500, 210, "Logitech"),
    Electronics("Computer", 50000, 211, "Acer")
]


# =========================================================
# CUSTOMER
# =========================================================

customer = Customer("Admin", 1)


# =========================================================
# MAIN WINDOW
# =========================================================

root = Tk()

root.title("Online Shopping System")
root.state("zoomed")
root.resizable(True, True)


# =========================================================
# GLOBAL VARIABLES
# =========================================================

main_frame = None
content_frame = None
product_list = None
search_entry = None
displayed_products = []


# =========================================================
# CLEAR CONTENT
# =========================================================

def clear_content():

    global content_frame

    if content_frame is not None:

        for widget in content_frame.winfo_children():
            widget.destroy()


# =========================================================
# DASHBOARD
# =========================================================

def show_dashboard():

    clear_content()

    Label(
        content_frame,
        text="Dashboard",
        font=("Arial", 28, "bold")
    ).pack(pady=20)

    Label(
        content_frame,
        text=f"Welcome, {customer.name}!",
        font=("Arial", 16)
    ).pack(pady=5)

    card_frame = Frame(content_frame)
    card_frame.pack(pady=30)

    # Total Products
    product_card = Frame(
        card_frame,
        width=220,
        height=130,
        bd=2,
        relief=RIDGE
    )

    product_card.grid(row=0, column=0, padx=15)
    product_card.pack_propagate(False)

    Label(
        product_card,
        text="TOTAL PRODUCTS",
        font=("Arial", 12, "bold")
    ).pack(pady=15)

    Label(
        product_card,
        text=str(len(products)),
        font=("Arial", 25, "bold")
    ).pack()

    # Cart Items
    cart_card = Frame(
        card_frame,
        width=220,
        height=130,
        bd=2,
        relief=RIDGE
    )

    cart_card.grid(row=0, column=1, padx=15)
    cart_card.pack_propagate(False)

    Label(
        cart_card,
        text="CART ITEMS",
        font=("Arial", 12, "bold")
    ).pack(pady=15)

    Label(
        cart_card,
        text=str(len(customer.cart)),
        font=("Arial", 25, "bold")
    ).pack()

    # Orders
    order_card = Frame(
        card_frame,
        width=220,
        height=130,
        bd=2,
        relief=RIDGE
    )

    order_card.grid(row=0, column=2, padx=15)
    order_card.pack_propagate(False)

    Label(
        order_card,
        text="TOTAL ORDERS",
        font=("Arial", 12, "bold")
    ).pack(pady=15)

    Label(
        order_card,
        text=str(len(customer.orders)),
        font=("Arial", 25, "bold")
    ).pack()

    # Cart Amount
    cart_total = sum(
        product.price for product in customer.cart
    )

    amount_card = Frame(
        card_frame,
        width=220,
        height=130,
        bd=2,
        relief=RIDGE
    )

    amount_card.grid(row=0, column=3, padx=15)
    amount_card.pack_propagate(False)

    Label(
        amount_card,
        text="CART AMOUNT",
        font=("Arial", 12, "bold")
    ).pack(pady=15)

    Label(
        amount_card,
        text=f"₹{cart_total}",
        font=("Arial", 22, "bold")
    ).pack()

    Label(
        content_frame,
        text="Select an option from the left menu",
        font=("Arial", 16)
    ).pack(pady=40)


# =========================================================
# PRODUCT PAGE
# =========================================================

def show_products(product_type="all"):

    clear_content()

    Label(
        content_frame,
        text="Products",
        font=("Arial", 25, "bold")
    ).pack(pady=15)

    search_frame = Frame(content_frame)
    search_frame.pack(pady=10)

    global search_entry

    search_entry = Entry(
        search_frame,
        width=35,
        font=("Arial", 12)
    )

    search_entry.pack(side=LEFT, padx=5)

    Button(
        search_frame,
        text="Search",
        command=lambda: search_products(product_type),
        bg="purple",
        fg="white",
        width=12
    ).pack(side=LEFT)

    Button(
        search_frame,
        text="Show All",
        command=lambda: show_products(product_type),
        width=12
    ).pack(side=LEFT, padx=5)

    global product_list

    product_list = Listbox(
        content_frame,
        width=70,
        height=15,
        font=("Arial", 11)
    )

    product_list.pack(pady=15)

    display_products(product_type)

    Button(
        content_frame,
        text="Add to Cart",
        command=add_selected_to_cart,
        bg="green",
        fg="white",
        width=20,
        height=2
    ).pack(pady=10)


# =========================================================
# DISPLAY PRODUCTS
# =========================================================

def display_products(product_type="all"):

    product_list.delete(0, END)

    displayed_products.clear()

    for product in products:

        if product_type == "clothing":

            if not isinstance(product, Clothing):
                continue

        elif product_type == "electronics":

            if not isinstance(product, Electronics):
                continue

        displayed_products.append(product)

        product_list.insert(
            END,
            f"{product.name} - ₹{product.price}"
        )


# =========================================================
# SEARCH PRODUCTS
# =========================================================

def search_products(product_type):

    keyword = search_entry.get().lower()

    product_list.delete(0, END)

    displayed_products.clear()

    for product in products:

        if product_type == "clothing":

            if not isinstance(product, Clothing):
                continue

        elif product_type == "electronics":

            if not isinstance(product, Electronics):
                continue

        if keyword in product.name.lower():

            displayed_products.append(product)

            product_list.insert(
                END,
                f"{product.name} - ₹{product.price}"
            )


# =========================================================
# ADD TO CART
# =========================================================

def add_selected_to_cart():

    selected = product_list.curselection()

    if not selected:

        messagebox.showwarning(
            "Add to Cart",
            "Please select a product"
        )

        return

    index = selected[0]

    product = displayed_products[index]

    customer.add_to_cart(product)

    messagebox.showinfo(
        "Cart",
        f"{product.name} added to cart"
    )


# =========================================================
# CART PAGE
# =========================================================

def show_cart():

    clear_content()

    Label(
        content_frame,
        text="My Shopping Cart",
        font=("Arial", 25, "bold")
    ).pack(pady=20)

    if len(customer.cart) == 0:

        Label(
            content_frame,
            text="Cart is Empty",
            font=("Arial", 18)
        ).pack(pady=30)

        return

    cart_list = Listbox(
        content_frame,
        width=70,
        height=15,
        font=("Arial", 11)
    )

    cart_list.pack(pady=15)

    total = 0

    for i, product in enumerate(customer.cart, 1):

        cart_list.insert(
            END,
            f"{i}. {product.name} - ₹{product.price}"
        )

        total += product.price

    Label(
        content_frame,
        text=f"Total Amount: ₹{total}",
        font=("Arial", 17, "bold")
    ).pack(pady=10)

    def remove_item():

        selected = cart_list.curselection()

        if not selected:

            messagebox.showwarning(
                "Remove",
                "Please select an item"
            )

            return

        index = selected[0]

        removed = customer.cart[index]

        customer.remove_from_cart(index)

        messagebox.showinfo(
            "Remove",
            f"{removed.name} removed"
        )

        show_cart()

    Button(
        content_frame,
        text="Remove Selected",
        command=remove_item,
        bg="red",
        fg="white",
        width=20
    ).pack(pady=5)

    Button(
        content_frame,
        text="Place Order",
        command=place_order,
        bg="blue",
        fg="white",
        width=20
    ).pack(pady=5)


# =========================================================
# PAYMENT WINDOW
# =========================================================

def payment_window(order, final_amount):

    payment = Toplevel(root)

    payment.title("Payment")
    payment.geometry("500x500")
    payment.resizable(False, False)

    Label(
        payment,
        text="PAYMENT",
        font=("Arial", 25, "bold")
    ).pack(pady=20)

    Label(
        payment,
        text=f"Amount to Pay: ₹{final_amount:.2f}",
        font=("Arial", 18, "bold")
    ).pack(pady=10)

    Label(
        payment,
        text="Select Payment Method",
        font=("Arial", 14, "bold")
    ).pack(pady=15)

    payment_method = StringVar()
    payment_method.set("UPI")

    Radiobutton(
        payment,
        text="UPI",
        variable=payment_method,
        value="UPI",
        font=("Arial", 12)
    ).pack(anchor="w", padx=150)

    Radiobutton(
        payment,
        text="Credit / Debit Card",
        variable=payment_method,
        value="Card",
        font=("Arial", 12)
    ).pack(anchor="w", padx=150)

    Radiobutton(
        payment,
        text="Cash on Delivery",
        variable=payment_method,
        value="COD",
        font=("Arial", 12)
    ).pack(anchor="w", padx=150)

    Label(
        payment,
        text="Enter Payment Details",
        font=("Arial", 13, "bold")
    ).pack(pady=15)

    details = Entry(
        payment,
        width=35,
        font=("Arial", 12)
    )

    details.pack(pady=5)

    def make_payment():

        method = payment_method.get()
        detail_value = details.get()

        if method != "COD" and detail_value.strip() == "":

            messagebox.showerror(
                "Payment Error",
                "Please enter payment details"
            )

            return

        payment.destroy()

        customer.cart.clear()

        success = Toplevel(root)

        success.title("Payment Successful")
        success.geometry("500x350")
        success.resizable(False, False)

        Label(
            success,
            text="✓ PAYMENT SUCCESSFUL!",
            font=("Arial", 22, "bold")
        ).pack(pady=40)

        Label(
            success,
            text=f"Paid Amount: ₹{final_amount:.2f}",
            font=("Arial", 15)
        ).pack(pady=5)

        Label(
            success,
            text=f"Payment Method: {method}",
            font=("Arial", 13)
        ).pack(pady=5)

        Label(
            success,
            text="Your order has been placed successfully!",
            font=("Arial", 13)
        ).pack(pady=10)

        Button(
            success,
            text="OK",
            width=15,
            bg="green",
            fg="white",
            font=("Arial", 12, "bold"),
            command=lambda: [
                success.destroy(),
                show_dashboard()
            ]
        ).pack(pady=20)

    Button(
        payment,
        text="PAY NOW",
        command=make_payment,
        bg="green",
        fg="white",
        width=20,
        height=2,
        font=("Arial", 13, "bold")
    ).pack(pady=25)


# =========================================================
# PLACE ORDER
# =========================================================

def place_order():

    if len(customer.cart) == 0:

        messagebox.showwarning(
            "Order",
            "Cart is Empty"
        )

        return

    order = Order(
        customer,
        customer.cart.copy()
    )

    order.calculate_total()

    subtotal = order.total_amount

    discount = 0

    if subtotal >= 50000:

        discount = subtotal * 0.10

    elif subtotal >= 20000:

        discount = subtotal * 0.05

    final_amount = subtotal - discount

    items = ""

    for product in customer.cart:

        items += (
            f"{product.name} - ₹{product.price}\n"
        )

    answer = messagebox.askyesno(
        "Order Summary",
        f"Customer : {customer.name}\n\n"
        f"{items}\n"
        f"Subtotal : ₹{subtotal}\n"
        f"Discount : ₹{discount:.2f}\n"
        f"Final Amount : ₹{final_amount:.2f}\n\n"
        "Continue to Payment?"
    )

    if answer:

        # Order will be added after successful payment
        payment_window(order, final_amount)


# =========================================================
# ORDER HISTORY
# =========================================================

def show_orders():

    clear_content()

    Label(
        content_frame,
        text="Order History",
        font=("Arial", 25, "bold")
    ).pack(pady=20)

    if len(customer.orders) == 0:

        Label(
            content_frame,
            text="No orders found",
            font=("Arial", 18)
        ).pack(pady=30)

        return

    order_list = Listbox(
        content_frame,
        width=70,
        height=18,
        font=("Arial", 11)
    )

    order_list.pack(pady=10)

    for i, order in enumerate(customer.orders, 1):

        order_list.insert(
            END,
            f"Order {i} - Total: ₹{order.total_amount}"
        )

        for product in order.products:

            order_list.insert(
                END,
                f"    {product.name} - ₹{product.price}"
            )

        order_list.insert(
            END,
            "-----------------------------"
        )


# =========================================================
# PROFILE
# =========================================================

def show_profile():

    clear_content()

    Label(
        content_frame,
        text="Customer Profile",
        font=("Arial", 25, "bold")
    ).pack(pady=25)

    profile_frame = Frame(
        content_frame,
        bd=2,
        relief=RIDGE,
        padx=40,
        pady=30
    )

    profile_frame.pack(pady=20)

    Label(
        profile_frame,
        text=f"Customer Name : {customer.name}",
        font=("Arial", 15)
    ).pack(pady=10)

    Label(
        profile_frame,
        text=f"Customer ID : {customer.customer_id}",
        font=("Arial", 15)
    ).pack(pady=10)

    Label(
        profile_frame,
        text=f"Cart Items : {len(customer.cart)}",
        font=("Arial", 15)
    ).pack(pady=10)

    Label(
        profile_frame,
        text=f"Orders : {len(customer.orders)}",
        font=("Arial", 15)
    ).pack(pady=10)


# =========================================================
# LOGOUT
# =========================================================

def logout():

    answer = messagebox.askyesno(
        "Logout",
        "Do you want to logout?"
    )

    if answer:

        main_frame.pack_forget()

        login_frame.pack(pady=150)

        user.delete(0, END)
        pwd.delete(0, END)


# =========================================================
# MAIN PAGE
# =========================================================

def show_main_page():

    global main_frame
    global content_frame

    main_frame = Frame(root)

    main_frame.pack(
        fill=BOTH,
        expand=True
    )

    # =====================================================
    # SIDEBAR
    # =====================================================

    sidebar = Frame(
        main_frame,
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
        text="SHOPPING",
        font=("Arial", 20, "bold")
    ).pack(pady=25)

    Label(
        sidebar,
        text="SYSTEM",
        font=("Arial", 14)
    ).pack(pady=5)

    Button(
        sidebar,
        text="🏠 Dashboard",
        command=show_dashboard,
        width=20,
        height=2
    ).pack(pady=5)

    Button(
        sidebar,
        text="🛍 All Products",
        command=lambda: show_products("all"),
        width=20,
        height=2
    ).pack(pady=5)

    Button(
        sidebar,
        text="👕 Clothing",
        command=lambda: show_products("clothing"),
        width=20,
        height=2
    ).pack(pady=5)

    Button(
        sidebar,
        text="📱 Electronics",
        command=lambda: show_products("electronics"),
        width=20,
        height=2
    ).pack(pady=5)

    Button(
        sidebar,
        text="🛒 My Cart",
        command=show_cart,
        width=20,
        height=2
    ).pack(pady=5)

    Button(
        sidebar,
        text="📦 Orders",
        command=show_orders,
        width=20,
        height=2
    ).pack(pady=5)

    Button(
        sidebar,
        text="👤 Profile",
        command=show_profile,
        width=20,
        height=2
    ).pack(pady=5)

    Button(
        sidebar,
        text="🚪 Logout",
        command=logout,
        bg="red",
        fg="white",
        width=20,
        height=2
    ).pack(
        side=BOTTOM,
        pady=20
    )

    # =====================================================
    # CONTENT
    # =====================================================

    content_frame = Frame(main_frame)

    content_frame.pack(
        side=LEFT,
        fill=BOTH,
        expand=True
    )

    show_dashboard()


# =========================================================
# LOGIN
# =========================================================

def login():

    if user.get() == "admin" and pwd.get() == "1234":

        login_frame.pack_forget()

        show_main_page()

    else:

        messagebox.showerror(
            "Login Failed",
            "Invalid User ID or Password"
        )


# =========================================================
# CLEAR LOGIN
# =========================================================

def clear():

    user.delete(0, END)
    pwd.delete(0, END)


# =========================================================
# LOGIN FRAME
# =========================================================

login_frame = Frame(root)

login_frame.pack(pady=150)

Label(
    login_frame,
    text="ONLINE SHOPPING SYSTEM",
    font=("Arial", 24, "bold")
).grid(
    row=0,
    column=0,
    columnspan=2,
    pady=25
)

Label(
    login_frame,
    text="User ID",
    font=("Arial", 12)
).grid(
    row=1,
    column=0,
    padx=15,
    pady=10
)

user = Entry(
    login_frame,
    width=30,
    font=("Arial", 12)
)

user.grid(
    row=1,
    column=1,
    padx=15
)

Label(
    login_frame,
    text="Password",
    font=("Arial", 12)
).grid(
    row=2,
    column=0,
    padx=15,
    pady=10
)

pwd = Entry(
    login_frame,
    width=30,
    font=("Arial", 12),
    show="*"
)

pwd.grid(
    row=2,
    column=1,
    padx=15
)

Button(
    login_frame,
    text="Login",
    command=login,
    bg="green",
    fg="white",
    width=12,
    font=("Arial", 11, "bold")
).grid(
    row=3,
    column=0,
    pady=20
)

Button(
    login_frame,
    text="Clear",
    command=clear,
    bg="orange",
    fg="white",
    width=12,
    font=("Arial", 11, "bold")
).grid(
    row=3,
    column=1,
    pady=20
)


# =========================================================
# START PROGRAM
# =========================================================

root.mainloop()
