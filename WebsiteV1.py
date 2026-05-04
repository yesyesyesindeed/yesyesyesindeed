import streamlit as st

st.header("Calculator", divider = "gray")
st.markdown("#### What operation will you use?")
OPERATION = st.selectbox(
    "Choose your math operation:",
    ("Addition", "Subtraction", "Multiplication", "Division", "Exponents",)
)

X1=st.number_input("Enter a number:", step=1.000)
Y2=st.number_input("Enter a number/exponent:", step=1.000)
X2=st.text_input("Enter your password  (100% needed):")
st.markdown("###### nothing input here is actually given to me as info btw")

if OPERATION == "Addition":                    
    result = X1 + Y2
            

elif OPERATION == "Subtraction":
     result = X1 - Y2
            

elif OPERATION == "Multiplication":
    result = X1 * Y2
            

elif OPERATION == "Division":
    if Y2 != 0:
        result = X1 / Y2
    else:
        result = "infinity or smth idk"
elif OPERATION == "Exponents":
    try:
        result = X1 ** Y2
    except OverflowError:
        result = "too big number lowk (try smaller numbers)"

st.subheader("Your result is:", divider="gray")

if isinstance(result, str):
    st.error(result)
else:
    st.subheader(f"{result}")