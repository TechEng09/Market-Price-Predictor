import streamlit as st
import re
import mysql.connector
from mysql.connector import Error

# Validate email function
def is_valid_email(email):
    email_pattern = r"^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-.]+\.[a-zA-Z0-9-.]+$"
    return re.match(email_pattern, email) is not None

# Create connection to MySQL database
def create_connection():
    try:
        conn = mysql.connector.connect(
            user='jafar',                  
            password='MySecurePass123',    
            host='127.0.0.1',              
            database='hackaton_database'   
        )
        if conn.is_connected():
            return conn
    except Error as e:
        st.error(f"Database connection error: {e}")
        return None
# Create table if not exists
def create_table(conn):
    cursor = conn.cursor()
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS contacts (
        id INT AUTO_INCREMENT PRIMARY KEY,
        name VARCHAR(255) NOT NULL,
        email VARCHAR(255) NOT NULL,
        message TEXT NOT NULL
    )
    """)
    conn.commit()

# Insert contact data
def insert_contact(conn, name, email, message):
    cursor = conn.cursor()
    sql = "INSERT INTO contacts (name, email, message) VALUES (%s, %s, %s)"
    cursor.execute(sql, (name, email, message))
    conn.commit()

# Streamlit form
def contact_form():
    with st.form("Contact Form"):
        name = st.text_input("Full Name")
        email = st.text_input("Email Address")
        message = st.text_area("Your Message")
        submit = st.form_submit_button("Submit")

        if submit:
            if not name:
                st.error("Please enter your name")
                st.stop()
            if not email or not is_valid_email(email):
                st.error("Please enter a valid email")
                st.stop()
            if not message:
                st.error("Please enter your message")
                st.stop()

            conn = create_connection()
            if conn:
                create_table(conn)
                insert_contact(conn, name, email, message)
                conn.close()
                st.success("Your message was submitted successfully!")
            else:
                st.error("Failed to connect to the database.")

if __name__ == "__main__":
    contact_form()
