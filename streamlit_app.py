import streamlit as st
from calculator.operations import calculate

st.set_page_config(page_title="Python Calculator", page_icon="🧮", layout="wide")
st.title("🧮 Python Calculator Dashboard")
st.caption("A simple calculator built with Python and Streamlit")

if "history" not in st.session_state:
    st.session_state.history = []

left, right = st.columns([1, 1])
with left:
    st.subheader("Calculator")
    with st.form("calc_form"):
        a = st.number_input("First number", value=0.0, key="first")
        op = st.selectbox("Operation", ["+", "-", "*", "/", "%", "**"])
        b = st.number_input("Second number", value=0.0, key="second")
        submitted = st.form_submit_button("Calculate", use_container_width=True)
    if submitted:
        try:
            result = calculate(a, op, b)
            st.session_state.history.insert(0, {"Expression": f"{a:g} {op} {b:g}", "Result": result})
            st.success(f"Result: {result:g}")
        except (ValueError, ZeroDivisionError) as exc:
            st.error(str(exc))

with right:
    st.subheader("Calculation History")
    st.metric("Total calculations", len(st.session_state.history))
    if st.session_state.history:
        st.dataframe(st.session_state.history, use_container_width=True, hide_index=True)
        if st.button("Clear history"):
            st.session_state.history = []
            st.rerun()
    else:
        st.info("Your calculations will appear here.")

st.divider()
st.caption("Python Calculator Application | Python • Streamlit • Pytest")
