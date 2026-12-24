import streamlit as st


st.title("first UI")
st.title("second UI")
st.header("header UI")
st.subheader("header UI")
st.write("write UI")
st.caption("caption UI")

x=st.text_input("Enter your order name")
st.write("Value we got is:", x)

y=st.text_input("Enter your quantity")
st.write("User quantity:", y)



# st.write("hello world")

# st.text("this is plain text")

# st.markdown("** very easy to learn**")

# n=st.text_input("Enter the name")
# st.write("hello", n)

