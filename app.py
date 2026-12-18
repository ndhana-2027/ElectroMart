

import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="ElectroMart",
    page_icon="⚡",
    layout="wide"
)

# ---------------- PRODUCT DATABASE ----------------

product_data = [
    # MOBILE PHONES
    ("Samsung Galaxy S25", "Samsung", "Mobile Phones", "Flagship", 79999, "📱"),
    ("Samsung Galaxy A56", "Samsung", "Mobile Phones", "Mid Range", 38999, "📱"),
    ("iPhone 16", "Apple", "Mobile Phones", "Flagship", 69999, "📱"),
    ("iPhone 16 Pro", "Apple", "Mobile Phones", "Premium", 119900, "📱"),
    ("Redmi Note 14", "Redmi", "Mobile Phones", "Budget", 17999, "📱"),
    ("Vivo V50", "Vivo", "Mobile Phones", "Mid Range", 34999, "📱"),
    ("Oppo Reno 13", "Oppo", "Mobile Phones", "Mid Range", 37999, "📱"),
    ("OnePlus 13", "OnePlus", "Mobile Phones", "Flagship", 69999, "📱"),

    # LAPTOPS
    ("HP Pavilion 15", "HP", "Laptops", "Personal Laptop", 58999, "💻"),
    ("HP Victus Gaming", "HP", "Laptops", "Gaming Laptop", 79999, "💻"),
    ("Dell Inspiron 15", "Dell", "Laptops", "Personal Laptop", 54999, "💻"),
    ("Dell XPS 13", "Dell", "Laptops", "Premium Laptop", 129999, "💻"),
    ("Lenovo IdeaPad Slim 3", "Lenovo", "Laptops", "Student Laptop", 42999, "💻"),
    ("Lenovo LOQ Gaming", "Lenovo", "Laptops", "Gaming Laptop", 74999, "💻"),
    ("Asus VivoBook 15", "Asus", "Laptops", "Personal Laptop", 49999, "💻"),
    ("Apple MacBook Air M4", "Apple", "Laptops", "Premium Laptop", 99900, "💻"),

    # TELEVISIONS
    ("Samsung Crystal 4K TV", "Samsung", "Televisions", "Smart LED TV", 39999, "📺"),
    ("LG OLED 55 inch", "LG", "Televisions", "OLED TV", 109999, "📺"),
    ("Sony Bravia 4K", "Sony", "Televisions", "Smart TV", 74999, "📺"),
    ("TCL QLED TV", "TCL", "Televisions", "QLED TV", 45999, "📺"),
    ("Xiaomi Smart TV 43", "Xiaomi", "Televisions", "LED TV", 25999, "📺"),

    # REFRIGERATORS
    ("Samsung Double Door  frost-free", "Samsung", "Refrigerators", "Double Door", 32999, "🧊"),
    ("LG Single Door Refrigerator", "LG", "Refrigerators", "Single Door", 18999, "🧊"),
    ("Whirlpool 3 Door Fridge", "Whirlpool", "Refrigerators", "Triple Door", 42999, "🧊"),
    ("Haier Side by Side", "Haier", "Refrigerators", "Side by Side", 69999, "🧊"),
    ("Godrej Direct Cool", "Godrej", "Refrigerators", "Single Door", 16999, "🧊"),

    # WASHING MACHINES
    ("LG Front Load 8kg", "LG", "Washing Machines", "Front Load", 38999, "🧺"),
    ("Samsung Top Load 7kg", "Samsung", "Washing Machines", "Top Load", 21999, "🧺"),
    ("Whirlpool Semi Automatic", "Whirlpool", "Washing Machines", "Semi Automatic", 12999, "🧺"),
    ("IFB Fully Automatic", "IFB", "Washing Machines", "Fully Automatic", 29999, "🧺"),
    ("Bosch Front Load 9kg", "Bosch", "Washing Machines", "Front Load", 45999, "🧺"),

    # AIR CONDITIONERS
    ("Voltas Split AC 1.5 Ton", "Voltas", "Air Conditioners", "Split AC", 36999, "❄️"),
    ("LG Dual Inverter AC", "LG", "Air Conditioners", "Inverter AC", 42999, "❄️"),
    ("Daikin 1.5 Ton AC", "Daikin", "Air Conditioners", "Split AC", 45999, "❄️"),
    ("Blue Star Window AC", "Blue Star", "Air Conditioners", "Window AC", 28999, "❄️"),
    ("Samsung WindFree AC", "Samsung", "Air Conditioners", "Inverter AC", 49999, "❄️"),

    # FANS
    ("Havells Ceiling Fan", "Havells", "Fans", "Ceiling Fan", 2499, "🌀"),
    ("Crompton Table Fan", "Crompton", "Fans", "Table Fan", 1899, "🌀"),
    ("Orient Pedestal Fan", "Orient", "Fans", "Pedestal Fan", 3299, "🌀"),
    ("Usha Wall Fan", "Usha", "Fans", "Wall Fan", 2199, "🌀"),
    ("Atomberg BLDC Fan", "Atomberg", "Fans", "BLDC Fan", 3999, "🌀"),

    # KITCHEN APPLIANCES
    ("Philips Mixer Grinder", "Philips", "Kitchen Appliances", "Mixer Grinder", 3499, "🍲"),
    ("Preethi Zodiac Mixer", "Preethi", "Kitchen Appliances", "Mixer Grinder", 6999, "🍲"),
    ("LG Microwave Oven", "LG", "Kitchen Appliances", "Microwave Oven", 9999, "🍲"),
    ("Bajaj Electric Kettle", "Bajaj", "Kitchen Appliances", "Electric Kettle", 1299, "🍲"),
    ("Prestige Induction Cooktop", "Prestige", "Kitchen Appliances", "Induction Stove", 2499, "🍲"),

    # AUDIO PRODUCTS
    ("Sony Bluetooth Speaker", "Sony", "Audio", "Bluetooth Speaker", 4999, "🔊"),
    ("JBL Party Speaker", "JBL", "Audio", "Party Speaker", 8999, "🔊"),
    ("Boat Airdopes", "Boat", "Audio", "Wireless Earbuds", 1499, "🎧"),
    ("Sony Wireless Headphones", "Sony", "Audio", "Headphones", 5999, "🎧"),
    ("Samsung Soundbar", "Samsung", "Audio", "Soundbar", 12999, "🔊"),

    # CAMERAS
    ("Canon EOS 1500D", "Canon", "Cameras", "DSLR Camera", 42999, "📷"),
    ("Sony Alpha ZV-E10", "Sony", "Cameras", "Mirrorless Camera", 64999, "📷"),
    ("Nikon D7500", "Nikon", "Cameras", "DSLR Camera", 79999, "📷"),
    ("GoPro Hero 13", "GoPro", "Cameras", "Action Camera", 39999, "📷"),
    ("DJI Osmo Pocket", "DJI", "Cameras", "Vlogging Camera", 34999, "📷"),

    # MOBILE ACCESSORIES
    ("Samsung 25W Fast Charger", "Samsung", "Mobile Accessories", "Mobile Charger", 1299, "🔌"),
    ("Apple 20W USB-C Adapter", "Apple", "Mobile Accessories", "Mobile Charger", 1900, "🔌"),
    ("OnePlus Type-C Cable", "OnePlus", "Mobile Accessories", "Charging Cable", 499, "🔌"),
    ("Boat Power Bank 20000mAh", "Boat", "Mobile Accessories", "Power Bank", 1999, "🔋"),
    ("Portronics Wireless Charger", "Portronics", "Mobile Accessories", "Wireless Charger", 1499, "🔌"),

    # SMART HOME
    ("Amazon Echo Dot", "Amazon", "Smart Home", "Smart Speaker", 4499, "🏠"),
    ("Google Nest Mini", "Google", "Smart Home", "Smart Speaker", 3999, "🏠"),
    ("TP-Link Smart Plug", "TP-Link", "Smart Home", "Smart Plug", 899, "🔌"),
    ("Philips Smart Bulb", "Philips", "Smart Home", "Smart Lighting", 999, "💡"),
    ("Xiaomi Security Camera", "Xiaomi", "Smart Home", "Security Camera", 2499, "📹"),
]

df = pd.DataFrame(
    product_data,
    columns=["Name", "Brand", "Category", "Type", "Price", "Emoji"]
)

df["ID"] = range(1, len(df) + 1)

# ---------------- SESSION STATE ----------------

if "cart" not in st.session_state:
    st.session_state.cart = {}

if "wishlist" not in st.session_state:
    st.session_state.wishlist = []

# ---------------- COMMON FUNCTIONS ----------------

def add_to_cart(product_id):
    st.session_state.cart[product_id] = (
        st.session_state.cart.get(product_id, 0) + 1
    )

def get_cart_total():
    total = 0
    for product_id, quantity in st.session_state.cart.items():
        price = int(df.loc[df["ID"] == product_id, "Price"].iloc[0])
        total += price * quantity
    return total

def get_cart_count():
    return sum(st.session_state.cart.values())

# ---------------- SIDEBAR ----------------

st.sidebar.title("⚡ ElectroMart")
st.sidebar.caption("Your Electronics Shopping Store")

page = st.sidebar.radio(
    "Navigation",
    ["Home", "Products", "Wishlist", "Shopping Cart", "Checkout"]
)

st.sidebar.divider()
st.sidebar.metric("Products Available", len(df))
st.sidebar.metric("Cart Items", get_cart_count())

# ---------------- HOME ----------------

st.title("⚡ ElectroMart")
st.subheader("Your One-Stop Electronics Shopping Store")

if page == "Home":

    st.info("🎉 Discover the latest electronics at affordable prices!")

    col1, col2, col3 = st.columns(3)
    col1.metric("Total Products", len(df))
    col2.metric("Categories", df["Category"].nunique())
    col3.metric("Brands", df["Brand"].nunique())

    st.header("Explore Categories")

    category_emojis = {
        "Mobile Phones": "📱",
        "Laptops": "💻",
        "Televisions": "📺",
        "Refrigerators": "🧊",
        "Washing Machines": "🧺",
        "Air Conditioners": "❄️",
        "Fans": "🌀",
        "Kitchen Appliances": "🍲",
        "Audio": "🎧",
        "Cameras": "📷",
        "Mobile Accessories": "🔌",
        "Smart Home": "🏠"
    }

    cols = st.columns(3)

    for i, category_name in enumerate(df["Category"].unique()):
        with cols[i % 3]:
            count = len(df[df["Category"] == category_name])
            st.container(border=True)
            st.markdown(
                f"### {category_emojis.get(category_name, '🛍️')} "
                f"{category_name}"
            )
            st.write(f"{count} products available")

    st.header("⭐ Popular Products")

    popular = df.head(6)

    cols = st.columns(3)
    for i, (_, product) in enumerate(popular.iterrows()):
        with cols[i % 3]:
            with st.container(border=True):
                st.title(product["Emoji"])
                st.subheader(product["Name"])
                st.write(product["Brand"])
                st.write(f"**₹{product['Price']:,}**")

                if st.button("Add to Cart", key=f"home_{product['ID']}"):
                    add_to_cart(product["ID"])
                    st.success("Added to cart!")

# ---------------- PRODUCTS ----------------

elif page == "Products":

    st.header("🛍️ All Products")

    search = st.text_input(
        "🔍 Search by product, brand, category or type",
        placeholder="Example: Samsung, Mobile, Fan, Charger, Front Load..."
    )

    categories = ["All"] + sorted(df["Category"].unique().tolist())

    selected_category = st.selectbox(
        "Select Category",
        categories
    )

    brands = ["All"] + sorted(df["Brand"].unique().tolist())

    selected_brand = st.selectbox(
        "Select Brand",
        brands
    )

    types = ["All"] + sorted(df["Type"].unique().tolist())

    selected_type = st.selectbox(
        "Select Product Type",
        types
    )

    sort = st.selectbox(
        "Sort Products",
        ["Default", "Price: Low to High", "Price: High to Low"]
    )

    filtered = df.copy()

    if search.strip():
        filtered = filtered[
            filtered[
                ["Name", "Brand", "Category", "Type"]
            ].apply(
                lambda column: column.str.contains(
                    search.strip(), case=False, na=False
                )
            ).any(axis=1)
        ]

    if selected_category != "All":
        filtered = filtered[
            filtered["Category"] == selected_category
        ]

    if selected_brand != "All":
        filtered = filtered[
            filtered["Brand"] == selected_brand
        ]

    if selected_type != "All":
        filtered = filtered[
            filtered["Type"] == selected_type
        ]

    if sort == "Price: Low to High":
        filtered = filtered.sort_values("Price")

    elif sort == "Price: High to Low":
        filtered = filtered.sort_values(
            "Price", ascending=False
        )

    st.write(f"**{len(filtered)} products found**")

    if filtered.empty:
        st.warning(
            "No products found! Try another product name, brand or category."
        )

    else:
        cols = st.columns(3)

        for i, (_, product) in enumerate(filtered.iterrows()):

            with cols[i % 3]:
                with st.container(border=True):

                    st.title(product["Emoji"])
                    st.subheader(product["Name"])

                    st.write(f"**Brand:** {product['Brand']}")
                    st.write(f"**Category:** {product['Category']}")
                    st.write(f"**Type:** {product['Type']}")
                    st.markdown(
                        f"### ₹{product['Price']:,}"
                    )

                    if st.button(
                        "🛒 Add to Cart",
                        key=f"product_cart_{product['ID']}",
                        use_container_width=True
                    ):
                        add_to_cart(product["ID"])
                        st.success("Product added to cart!")

                    if st.button(
                        "❤️ Add to Wishlist",
                        key=f"product_wish_{product['ID']}",
                        use_container_width=True
                    ):
                        if product["ID"] not in st.session_state.wishlist:
                            st.session_state.wishlist.append(product["ID"])
                            st.success("Added to wishlist!")
                        else:
                            st.info("Already in wishlist!")

# ---------------- WISHLIST ----------------

elif page == "Wishlist":

    st.header("❤️ My Wishlist")

    if st.session_state.wishlist:

        for product_id in st.session_state.wishlist:

            product = df[df["ID"] == product_id].iloc[0]

            with st.container(border=True):
                st.subheader(
                    f"{product['Emoji']} {product['Name']}"
                )
                st.write(f"Brand: {product['Brand']}")
                st.write(f"Price: ₹{product['Price']:,}")

                col1, col2 = st.columns(2)

                if col1.button(
                    "🛒 Add to Cart",
                    key=f"wish_cart_{product_id}"
                ):
                    add_to_cart(product_id)
                    st.success("Added to cart!")

                if col2.button(
                    "Remove",
                    key=f"remove_wish_{product_id}"
                ):
                    st.session_state.wishlist.remove(product_id)
                    st.rerun()

    else:
        st.info("Your wishlist is empty.")

# ---------------- SHOPPING CART ----------------

elif page == "Shopping Cart":

    st.header("🛒 My Shopping Cart")

    if st.session_state.cart:

        for product_id in list(st.session_state.cart.keys()):

            product = df[df["ID"] == product_id].iloc[0]
            quantity = st.session_state.cart[product_id]

            with st.container(border=True):

                col1, col2, col3 = st.columns([3, 2, 2])

                col1.subheader(
                    f"{product['Emoji']} {product['Name']}"
                )
                col1.write(f"Price: ₹{product['Price']:,}")

                col2.write(f"Quantity: {quantity}")

                col3.write(
                    f"Subtotal: ₹{product['Price'] * quantity:,}"
                )

                b1, b2, b3 = st.columns(3)

                if b1.button(
                    "➕ Add",
                    key=f"plus_{product_id}"
                ):
                    add_to_cart(product_id)
                    st.rerun()

                if b2.button(
                    "➖ Remove One",
                    key=f"minus_{product_id}"
                ):
                    if quantity > 1:
                        st.session_state.cart[product_id] -= 1
                    else:
                        del st.session_state.cart[product_id]
                    st.rerun()

                if b3.button(
                    "🗑️ Remove",
                    key=f"delete_{product_id}"
                ):
                    del st.session_state.cart[product_id]
                    st.rerun()

        st.divider()

        st.subheader(
            f"Total Amount: ₹{get_cart_total():,}"
        )

        if st.button("Clear Entire Cart"):
            st.session_state.cart = {}
            st.rerun()

    else:
        st.info("Your shopping cart is empty!")

# ---------------- CHECKOUT ----------------

elif page == "Checkout":

    st.header("💳 Checkout")

    if st.session_state.cart:

        st.subheader("Order Summary")

        for product_id, quantity in st.session_state.cart.items():

            product = df[df["ID"] == product_id].iloc[0]

            st.write(
                f"{product['Name']} × {quantity} = "
                f"₹{product['Price'] * quantity:,}"
            )

        st.divider()

        total = get_cart_total()

        st.subheader(f"Total Amount: ₹{total:,}")

        with st.form("checkout_form"):

            name = st.text_input("Customer Name")
            email = st.text_input("Email Address")
            phone = st.text_input("Phone Number")
            address = st.text_area("Delivery Address")

            submit = st.form_submit_button("Place Demo Order")

            if submit:

                if name.strip() and email.strip() and phone.strip() and address.strip():

                    st.success(
                        f"Thank you {name}! Your demo order has been placed successfully."
                    )

                    st.info(
                        "This is a demonstration checkout. "
                        "No real payment or delivery booking has been made."
                    )

                    st.session_state.cart = {}

                else:
                    st.error("Please fill in all customer details.")

    else:
        st.info("Add products to your cart before checkout.")

# ---------------- FOOTER ----------------

st.divider()

st.caption(
    "© 2026 ElectroMart | Your One-Stop Electronics Shopping Store"
)
