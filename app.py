


import streamlit as st
import sqlite3
import pandas as pd

from database import create_table
from agent import ask_ai


st.set_page_config(
    page_title="Inventory AI",
    page_icon="📦",
    layout="wide"
)
st.success("Your Streamlit app is running successfully!")

st.markdown("""
<style>

.stApp {
    background:
        radial-gradient(ellipse at 10% 10%, #4d3e50 0%, transparent 35%),
        radial-gradient(ellipse at 90% 15%, #9c526d55 0%, transparent 35%),
        radial-gradient(ellipse at 80% 90%, #a887ce44 0%, transparent 35%),
        linear-gradient(135deg, #171821, #292631, #171821) !important;
    color: #FFFFFF;
}

[data-testid="stMain"] {
    background: transparent !important;
}

.block-container {
    padding: 2rem 3rem;
}

[data-testid="stSidebar"] {
    background: linear-gradient(
        160deg,
        #292631,
        #171821 65%,
        #4d3e50
    ) !important;
    border-right: 1px solid #7b6e7f55;
}

[data-testid="stSidebar"] > div {
    background: transparent !important;
}

h1, h2, h3 {
    color: #FFFFFF !important;
    font-weight: 600;
}

p, label {
    color: #D0C6D8;
}

[data-testid="stMetric"] {
    background: linear-gradient(
        135deg,
        #4d3e50,
        #292631 60%,
        #171821
    ) !important;
    border: 1px solid #a887ce55;
    border-radius: 15px;
    padding: 22px;
    transition: all 0.3s ease;
}

[data-testid="stMetric"]:hover {
    transform: translateY(-5px);
    border-color: #a887ce;
    box-shadow: 0 10px 25px #a887ce33;
}

[data-testid="stMetricValue"] {
    color: #d8b9f3 !important;
}

[data-testid="stDataFrame"] {
    background: #171821 !important;
    border: 1px solid #7b6e7f66;
    border-radius: 14px;
    overflow: hidden;
}

[data-testid="stChatMessage"] {
    background: linear-gradient(
        135deg,
        #292631,
        #171821
    ) !important;
    border: 1px solid #7b6e7f55;
    border-radius: 14px;
}

[data-testid="stChatInput"] {
    background: #171821 !important;
    border: 1px solid #a887ce88 !important;
    border-radius: 30px !important;
    overflow: hidden;
    box-shadow: none !important;
}

[data-testid="stChatInput"] > div {
    background: #171821 !important;
    border-radius: 30px !important;
}

[data-testid="stChatInput"] textarea {
    background: #171821 !important;
    color: #FFFFFF !important;
    border: none !important;
    border-radius: 30px !important;
}

[data-testid="stChatInput"] textarea::placeholder {
    color: #9b91a4 !important;
}

[data-testid="stChatInput"] button {
    background: #171821 !important;
    color: #FFFFFF !important;
    border-radius: 50% !important;
}

.stButton > button {
    background: linear-gradient(
        120deg,
        #9c526d,
        #a887ce
    ) !important;
    color: #FFFFFF !important;
    border: 1px solid #a887ce55 !important;
    border-radius: 10px !important;
    padding: 12px 16px;
    transition: all 0.25s ease;
}

.stButton > button:hover {
    transform: translateY(-3px);
    box-shadow: 0 6px 20px #a887ce66;
    border-color: #d8b9f3 !important;
}

[data-testid="stSidebar"] .stButton > button {
    width: 100%;
    min-height: 48px;
    text-align: left;
}

.stTextInput input,
.stNumberInput input,
.stTextArea textarea {
    background: #171821 !important;
    color: #FFFFFF !important;
    border: 1px solid #7b6e7f88 !important;
    border-radius: 10px !important;
}

hr {
    border-color: #7b6e7f55 !important;
}

</style>
""", unsafe_allow_html=True)


create_table()


def get_products():

    conn = sqlite3.connect("inventory.db")

    cursor = conn.cursor()

    cursor.execute("""
        SELECT id, name, price, quantity, min_stock
        FROM products
    """)

    products = cursor.fetchall()

    conn.close()

    return products


def get_low_stock():

    conn = sqlite3.connect("inventory.db")

    cursor = conn.cursor()

    cursor.execute("""
        SELECT id, name, quantity, min_stock
        FROM products
        WHERE quantity < min_stock
    """)

    products = cursor.fetchall()

    conn.close()

    return products


if "page" not in st.session_state:
    st.session_state.page = "Dashboard"

if "messages" not in st.session_state:
    st.session_state.messages = []


with st.sidebar:

    st.title("📦 Inventory AI")

    st.caption("SMART INVENTORY MANAGEMENT")

    st.divider()

    if st.button(
        "▦   Dashboard",
        key="nav_dashboard",
        use_container_width=True
    ):
        st.session_state.page = "Dashboard"

    if st.button(
        "✦   AI Assistant",
        key="nav_assistant",
        use_container_width=True
    ):
        st.session_state.page = "AI Assistant"

    st.divider()

    st.caption("Powered by AI")


page = st.session_state.page


if page == "Dashboard":

    st.title("Inventory Dashboard")

    st.write("Monitor and manage your inventory.")

    products = get_products()

    low_stock = get_low_stock()

    total_products = len(products)

    total_quantity = sum(
        product[3] for product in products
    )

    low_stock_count = len(low_stock)

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "Total Products",
            total_products
        )

    with col2:
        st.metric(
            "Total Stock",
            total_quantity
        )

    with col3:
        st.metric(
            "Low Stock Products",
            low_stock_count
        )

    st.divider()

    
    st.subheader("Product Inventory")

    

    if products:

        df = pd.DataFrame(
            products,
            columns=[
                "ID",
                "Product Name",
                "Price",
                "Quantity",
                "Minimum Stock"
            ]
        )

        st.dataframe(
            df,
            use_container_width=True,
            hide_index=True
        )

    else:

        st.info("No products available yet. Add products using the AI Assistant.")

    st.divider()

    st.subheader("Low Stock Alerts")

    if low_stock:

        low_stock_df = pd.DataFrame(
            low_stock,
            columns=[
                "ID",
                "Product Name",
                "Available Quantity",
                "Minimum Stock"
            ]
        )

        st.dataframe(
            low_stock_df,
            use_container_width=True,
            hide_index=True
        )

    else:

        st.success("All products have sufficient stock!")


elif page == "AI Assistant":

    st.title("AI Inventory Assistant")

    st.caption(
        "Manage your products and stock using natural language."
    )

    for message in st.session_state.messages:

        with st.chat_message(message["role"]):

            st.write(message["content"])

    user_input = st.chat_input(
        "Ask your inventory assistant..."
    )

    if user_input:

        st.session_state.messages.append({
            "role": "user",
            "content": user_input
        })

        with st.chat_message("user"):
            st.write(user_input)

        with st.chat_message("assistant"):

            with st.spinner("AI is managing your inventory..."):

                try:

                    response = ask_ai(user_input)

                    if not isinstance(response, str):
                        response = str(response)

                    st.write(response)

                    st.session_state.messages.append({
                        "role": "assistant",
                        "content": response
                    })

                except Exception as e:

                    st.error(f"Something went wrong: {e}")

        st.rerun()

    if st.session_state.messages:

        if st.button("Clear Chat"):
            st.session_state.messages = []
            st.rerun()
