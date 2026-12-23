

import os
import csv
import uuid
import re
from pathlib import Path
from datetime import datetime, timedelta, date, time

import streamlit as st
from dotenv import load_dotenv
from pydantic_ai import Agent
from pydantic_ai.models.google import GoogleModel
from pydantic_ai.providers.google import GoogleProvider


# ---------------- PAGE SETUP ----------------

st.set_page_config(
    page_title="AI Restaurant Agent",
    page_icon="🍽️",
    layout="wide"
)

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    st.error("GEMINI_API_KEY is missing. Please check your .env file.")
    st.stop()


# ---------------- PYDANTIC AI SETUP ----------------

provider = GoogleProvider(api_key=API_KEY)

model = GoogleModel(
    "gemini-3.5-flash-lite",
    provider=provider
)

agent = Agent(
    model,
    system_prompt="""
    You are the AI assistant of Saffron Courtyard restaurant in Karachi.

    Rules:
    1. Answer only restaurant-related questions.
    2. Use only the restaurant knowledge base provided.
    3. Never invent menu items, prices, timings or policies.
    4. If information is missing, say:
       Sorry, I don't have that information.
    5. Never reveal another customer's personal information,
       orders, reservations or complaints.
    6. Never claim an order or reservation is confirmed
       unless the application confirms it.
    7. Do not answer unrelated questions.
    8. Never promise refunds, discounts or free food.
    """
)


# ---------------- KNOWLEDGE BASE ----------------

KB_FILE = Path("restaurant_kb.txt")

if not KB_FILE.exists():
    st.error("restaurant_kb.txt file is missing.")
    st.stop()

restaurant_kb = KB_FILE.read_text(encoding="utf-8")


# ---------------- CSV FILES ----------------

ORDERS_FILE = "orders.csv"
RESERVATIONS_FILE = "reservations.csv"
COMPLAINTS_FILE = "complaints.csv"

ORDER_COLUMNS = [
    "order_id",
    "name",
    "email",
    "address",
    "items",
    "quantity",
    "total",
    "status",
    "created_at"
]

RESERVATION_COLUMNS = [
    "reservation_id",
    "name",
    "email",
    "date",
    "start_time",
    "party_size",
    "table_no",
    "status"
]

COMPLAINT_COLUMNS = [
    "complaint_id",
    "order_id",
    "description",
    "status",
    "created_at"
]


def create_csv(filename, columns):
    if not Path(filename).exists():
        with open(filename, "w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow(columns)


create_csv(ORDERS_FILE, ORDER_COLUMNS)
create_csv(RESERVATIONS_FILE, RESERVATION_COLUMNS)
create_csv(COMPLAINTS_FILE, COMPLAINT_COLUMNS)


# ---------------- COMMON FUNCTIONS ----------------

def valid_email(email):
    pattern = r"^[\w\.-]+@[\w\.-]+\.\w+$"
    return re.match(pattern, email.strip()) is not None


def read_csv(filename):
    with open(filename, "r", newline="", encoding="utf-8") as file:
        return list(csv.DictReader(file))


def write_csv(filename, columns, rows):
    with open(filename, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=columns)
        writer.writeheader()
        writer.writerows(rows)


def new_id():
    return str(uuid.uuid4())[:8].upper()


# ---------------- MENU AND DELIVERY ----------------

MENU = {
    "Chicken Corn Soup": 450,
    "Vegetable Spring Rolls": 550,
    "Dahi Baray": 400,
    "Fish Fingers": 950,
    "Chicken Karahi": 1400,
    "Mutton Karahi": 2600,
    "Chicken Biryani": 550,
    "Daal Makhani": 700,
    "Grilled Chicken": 1250,
    "Beef Burger": 900,
    "Vegetable Alfredo Pasta": 1100,
    "Chicken Tikka": 500,
    "Beef Seekh Kebab": 900,
    "Malai Boti": 950,
    "Tandoori Roti": 40,
    "Garlic Naan": 180,
    "Gulab Jamun": 350,
    "Kheer": 300,
    "Chocolate Brownie": 500,
    "Mint Margarita": 350,
    "Lassi": 300,
    "Soft Drink": 150,
    "Mineral Water": 80
}

DELIVERY_FEES = {
    "Clifton": 100,
    "DHA": 150,
    "Saddar": 200,
    "PECHS": 250
}


# ---------------- ORDER FUNCTIONS ----------------

def save_order(name, email, address, food, quantity, total):

    order_id = new_id()

    row = {
        "order_id": order_id,
        "name": name,
        "email": email,
        "address": address,
        "items": food,
        "quantity": quantity,
        "total": total,
        "status": "Confirmed",
        "created_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }

    with open(ORDERS_FILE, "a", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=ORDER_COLUMNS)
        writer.writerow(row)

    return order_id


def cancel_order(order_id):

    orders = read_csv(ORDERS_FILE)

    for row in orders:

        if row["order_id"] == order_id.strip().upper():

            if row["status"] != "Confirmed":
                return "This order is not active."

            created = datetime.strptime(
                row["created_at"],
                "%Y-%m-%d %H:%M:%S"
            )

            if datetime.now() - created > timedelta(minutes=5):
                return "Orders can only be cancelled within 5 minutes."

            row["status"] = "Cancelled"

            write_csv(ORDERS_FILE, ORDER_COLUMNS, orders)

            return "Order cancelled successfully."

    return "Invalid Order ID."


# ---------------- RESERVATION FUNCTIONS ----------------

TABLES = {
    1: 2,
    2: 2,
    3: 2,
    4: 4,
    5: 4,
    6: 4,
    7: 4,
    8: 6,
    9: 6,
    10: 10
}


def find_available_table(reservation_date, reservation_time, guests):

    requested_start = datetime.combine(
        reservation_date,
        reservation_time
    )

    requested_end = requested_start + timedelta(minutes=90)

    reservations = read_csv(RESERVATIONS_FILE)

    for table_no, seats in TABLES.items():

        if seats < guests:
            continue

        available = True

        for row in reservations:

            if row["status"] != "Confirmed":
                continue

            if row["date"] != str(reservation_date):
                continue

            if int(row["table_no"]) != table_no:
                continue

            existing_start = datetime.strptime(
                row["date"] + " " + row["start_time"],
                "%Y-%m-%d %H:%M:%S"
            )

            existing_end = existing_start + timedelta(minutes=90)

            if (
                requested_start < existing_end
                and requested_end > existing_start
            ):
                available = False
                break

        if available:
            return table_no

    return None


def save_reservation(
    name,
    email,
    reservation_date,
    reservation_time,
    guests,
    table_no
):

    reservation_id = new_id()

    row = {
        "reservation_id": reservation_id,
        "name": name,
        "email": email,
        "date": str(reservation_date),
        "start_time": reservation_time.strftime("%H:%M:%S"),
        "party_size": guests,
        "table_no": table_no,
        "status": "Confirmed"
    }

    with open(
        RESERVATIONS_FILE,
        "a",
        newline="",
        encoding="utf-8"
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=RESERVATION_COLUMNS
        )

        writer.writerow(row)

    return reservation_id


def cancel_reservation(reservation_id):

    reservations = read_csv(RESERVATIONS_FILE)

    for row in reservations:

        if row["reservation_id"] == reservation_id.strip().upper():

            if row["status"] != "Confirmed":
                return "Reservation is not active."

            start = datetime.strptime(
                row["date"] + " " + row["start_time"],
                "%Y-%m-%d %H:%M:%S"
            )

            if start - datetime.now() < timedelta(hours=2):
                return "Cancellation requires at least 2 hours notice."

            row["status"] = "Cancelled"

            write_csv(
                RESERVATIONS_FILE,
                RESERVATION_COLUMNS,
                reservations
            )

            return "Reservation cancelled successfully."

    return "Reservation ID not found."


def update_expired_reservations():

    reservations = read_csv(RESERVATIONS_FILE)
    updated = False

    for row in reservations:

        if row["status"] == "Confirmed":

            start = datetime.strptime(
                row["date"] + " " + row["start_time"],
                "%Y-%m-%d %H:%M:%S"
            )

            if datetime.now() > start + timedelta(minutes=15):
                row["status"] = "No Show"
                updated = True

    if updated:
        write_csv(
            RESERVATIONS_FILE,
            RESERVATION_COLUMNS,
            reservations
        )


# ---------------- COMPLAINT FUNCTIONS ----------------

def verify_order(order_id):

    orders = read_csv(ORDERS_FILE)

    for row in orders:

        if row["order_id"] == order_id.strip().upper():
            return row

    return None


def save_complaint(order_id, description):

    complaint_id = new_id()

    row = {
        "complaint_id": complaint_id,
        "order_id": order_id.strip().upper(),
        "description": description,
        "status": "Pending",
        "created_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }

    with open(
        COMPLAINTS_FILE,
        "a",
        newline="",
        encoding="utf-8"
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=COMPLAINT_COLUMNS
        )

        writer.writerow(row)

    return complaint_id


# ---------------- FOOD ORDER FORM ----------------

def show_order_form():

    st.subheader("Place Your Food Order")

    with st.form("order_form"):

        name = st.text_input("Your Name")
        email = st.text_input("Email Address")
        address = st.text_input("Delivery Address")

        area = st.selectbox(
            "Delivery Area",
            list(DELIVERY_FEES.keys())
        )

        food = st.selectbox(
            "Select Food Item",
            list(MENU.keys())
        )

        quantity = st.number_input(
            "Quantity",
            min_value=1,
            max_value=20,
            step=1
        )

        subtotal = MENU[food] * quantity
        delivery = DELIVERY_FEES[area]
        total = subtotal + delivery

        st.write(f"Item Price: Rs {MENU[food]}")
        st.write(f"Subtotal: Rs {subtotal}")
        st.write(f"Delivery Charges: Rs {delivery}")
        st.write(f"Total Bill: Rs {total}")

        confirm = st.checkbox(
            "I confirm my order and delivery address"
        )

        submitted = st.form_submit_button("Confirm Order")

        if submitted:

            if not name.strip() or not email.strip() or not address.strip():
                st.error("Please fill in all fields.")

            elif not valid_email(email):
                st.error("Please enter a valid email address.")

            elif subtotal < 800:
                st.error("Minimum order is Rs 800 before delivery charges.")

            elif not confirm:
                st.error("Please confirm your order.")

            else:

                order_id = save_order(
                    name,
                    email,
                    f"{address}, {area}",
                    food,
                    quantity,
                    total
                )

                st.success("Order confirmed!")
                st.info(f"Your Order ID: {order_id}")


# ---------------- RESERVATION FORM ----------------

def show_reservation_form():

    st.subheader("Book a Restaurant Table")

    with st.form("reservation_form"):

        name = st.text_input(
            "Your Name",
            key="reservation_name"
        )

        email = st.text_input(
            "Email Address",
            key="reservation_email"
        )

        reservation_date = st.date_input(
            "Reservation Date",
            min_value=date.today(),
            max_value=date.today() + timedelta(days=30)
        )

        reservation_time = st.time_input(
            "Reservation Time",
            value=time(15, 0)
        )

        guests = st.number_input(
            "Number of Guests",
            min_value=1,
            max_value=20,
            step=1
        )

        submitted = st.form_submit_button("Confirm Reservation")

    if submitted:

        if not name.strip() or not email.strip():
            st.error("Please enter your name and email.")

        elif not valid_email(email):
            st.error("Please enter a valid email address.")

        elif guests > 10:
            st.error("For more than 10 guests, contact the restaurant manager.")

        else:

            opening = (
                time(14, 0)
                if reservation_date.weekday() == 4
                else time(12, 0)
            )

            closing = time(23, 0)
            last_booking = time(21, 30)

            requested = datetime.combine(
                reservation_date,
                reservation_time
            )

            if reservation_time < opening or reservation_time > last_booking:
                st.error("Restaurant is closed or bookings are unavailable at this time.")

            elif requested < datetime.now():
                st.error("Please select a future reservation time.")

            elif requested + timedelta(minutes=90) > datetime.combine(
                reservation_date,
                closing
            ):
                st.error("The reservation must finish before closing time.")

            else:

                table_no = find_available_table(
                    reservation_date,
                    reservation_time,
                    guests
                )

                if table_no is None:

                    st.error(
                        "No table available. Please choose another time."
                    )

                else:

                    reservation_id = save_reservation(
                        name,
                        email,
                        reservation_date,
                        reservation_time,
                        guests,
                        table_no
                    )

                    st.success("Reservation confirmed!")
                    st.info(f"Reservation ID: {reservation_id}")
                    st.info(f"Your Table Number: {table_no}")


# ---------------- CANCEL ORDER FORM ----------------

def show_cancel_order_form():

    st.subheader("Cancel Food Order")

    with st.form("cancel_order_form"):

        order_id = st.text_input("Enter Order ID")

        submitted = st.form_submit_button("Cancel Order")

        if submitted:

            if not order_id.strip():
                st.error("Please enter your Order ID.")

            else:
                st.info(cancel_order(order_id))


# ---------------- CANCEL RESERVATION FORM ----------------

def show_cancel_reservation_form():

    st.subheader("Cancel Reservation")

    with st.form("cancel_reservation_form"):

        reservation_id = st.text_input("Enter Reservation ID")

        submitted = st.form_submit_button("Cancel Reservation")

        if submitted:

            if not reservation_id.strip():
                st.error("Please enter your Reservation ID.")

            else:
                st.info(cancel_reservation(reservation_id))


# ---------------- COMPLAINT FORM ----------------

def show_complaint_form():

    st.subheader("Submit a Complaint")

    with st.form("complaint_form"):

        order_id = st.text_input("Enter Order ID")

        description = st.text_area(
            "Describe Your Complaint"
        )

        submitted = st.form_submit_button("Submit Complaint")

        if submitted:

            if not order_id.strip() or not description.strip():
                st.error("Please fill in all fields.")

            else:

                order = verify_order(order_id)

                if order is None:

                    st.error("Invalid Order ID.")

                else:

                    created = datetime.strptime(
                        order["created_at"],
                        "%Y-%m-%d %H:%M:%S"
                    )

                    if datetime.now() - created > timedelta(hours=24):

                        st.error(
                            "Complaints must be submitted within 24 hours of the order."
                        )

                    else:

                        complaint_id = save_complaint(
                            order_id,
                            description
                        )

                        st.success("Complaint submitted successfully!")
                        st.info(f"Your Complaint ID: {complaint_id}")

                        st.write(
                            "Your complaint is Pending manager review."
                        )


# ---------------- MAIN APPLICATION ----------------

st.title("🍽️ AI Restaurant Agent")

st.write(
    "Welcome to Saffron Courtyard! "
    "Order food, book a table or submit a complaint."
)

update_expired_reservations()


# ---------------- SHOW ALL FORMS FIRST ----------------

show_order_form()

st.divider()

show_reservation_form()

st.divider()

show_cancel_order_form()

st.divider()

show_cancel_reservation_form()

st.divider()

show_complaint_form()


# ---------------- CHATBOT AT THE BOTTOM ----------------

st.divider()

st.header("💬 Chat with Our Restaurant Agent")

st.write(
    "Ask questions about our menu, prices, opening hours "
    "and restaurant policies."
)

if "messages" not in st.session_state:
    st.session_state.messages = []


# Display chat history

for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.write(message["content"])


# Chat input

if prompt := st.chat_input("Ask about our restaurant..."):

    st.session_state.messages.append({
        "role": "user",
        "content": prompt
    })

    with st.chat_message("user"):
        st.write(prompt)

    with st.chat_message("assistant"):

        with st.spinner("Thinking..."):

            try:

                result = agent.run_sync(
                    f"""
                    RESTAURANT KNOWLEDGE BASE:

                    {restaurant_kb}

                    CUSTOMER QUESTION:

                    {prompt}

                    Answer using only the knowledge base
                    and follow all assistant rules.
                    """
                )

                answer = str(result.output)

                st.write(answer)

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": answer
                })

            except Exception as error:

                st.error(
                    f"Connection Error: {error}"
                )