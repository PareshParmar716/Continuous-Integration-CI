import streamlit as st
st.title("Power calculotor")
st.write("Enter the number ")

n = st.number_input('Enter a ingear ',value=1,step=1    )

square = n ** 2 
cude = n **2 
fitfth_power = n ** 5 



st.write(f"THE AQUARE {n} is {square}")
st.write(f"THE AQUARE {n} is {cude}")
st.write(f"THE AQUARE {n} is {fitfth_power}")