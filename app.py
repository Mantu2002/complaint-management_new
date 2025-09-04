#!/usr/bin/python3
import streamlit as st
import sqlite3
from db import DBConnect  # reuse your same database class

# Initialize DB
conn = DBConnect()

st.set_page_config(page_title="Complaint Management System", layout="wide")

st.title("📋 Complaint Management System")

# ----------------- FORM -----------------
with st.form("complaint_form", clear_on_submit=True):
    col1, col2 = st.columns(2)

    with col1:
        name = st.text_input("Full Name")
        gender = st.radio("Gender", ["male", "female"], horizontal=True)

    with col2:
        phone = st.text_input("Phone Number")

    comment = st.text_area("Complaint")

    submitted = st.form_submit_button("Submit Complaint ✅")
    if submitted:
        if not name or not gender or not phone or not comment:
            st.error("All fields are required!")
        else:
            msg = conn.Add(name, gender, phone, comment)
            st.success(msg)

st.divider()

# ----------------- LIST COMPLAINTS -----------------
st.subheader("📑 Complaints List")

search = st.text_input("🔍 Search by Name or Phone")

# Fetch all complaints
cursor = conn.ListRequest()
complaints = [dict(row) for row in cursor]

# Apply search filter
if search:
    complaints = [
        c for c in complaints
        if search.lower() in c["Name"].lower() or search.lower() in (c["Phone"] or "").lower()
    ]

if complaints:
    st.dataframe(
        complaints,
        column_order=["ID", "Name", "Gender", "Phone", "Comment"],
        use_container_width=True,
        hide_index=True
    )
else:
    st.info("No complaints found.")

st.divider()

# ----------------- UPDATE / DELETE -----------------
st.subheader("✏️ Update / ❌ Delete Complaint")

if complaints:
    comp_id = st.selectbox("Select Complaint ID", [c["ID"] for c in complaints])

    # Buttons side by side
    col1, col2 = st.columns(2)

    with col1:
        if st.button("Delete Complaint", type="primary"):
            conn.Delete(comp_id)
            st.success(f"Complaint {comp_id} deleted successfully.")
            st.experimental_rerun()

    with col2:
        with st.expander("Update Complaint"):
            old = next(c for c in complaints if c["ID"] == comp_id)

            new_name = st.text_input("Name", old["Name"])
            new_gender = st.radio("Gender", ["male", "female"], index=0 if old["Gender"]=="male" else 1, horizontal=True)
            new_phone = st.text_input("Phone", old["Phone"])
            new_comment = st.text_area("Comment", old["Comment"])

            if st.button("Save Update ✅"):
                conn.Update(comp_id, new_name, new_gender, new_phone, new_comment)
                st.success(f"Complaint {comp_id} updated successfully.")
                st.experimental_rerun()
