import streamlit as st


def celsius_to_fahrenheit(c):
    return (c * 9 / 5) + 32

def fahrenheit_to_celsius(f):
    return (f - 32) * 5 / 9

def celsius_to_kelvin(c):
    return c + 273.15

def kelvin_to_celsius(k):
    return k - 273.15


st.title("Temperature Converter")

st.write("Convert temperature between Celsius, Fahrenheit, and Kelvin")

temperature = st.number_input("Enter temperature value", value=0.0)

conversion = st.selectbox(
    "Select Conversion Type",
    [
        "Celsius to Fahrenheit",
        "Fahrenheit to Celsius",
        "Celsius to Kelvin",
        "Kelvin to Celsius"
    ]
)


if conversion == "Celsius to Fahrenheit":
    result = celsius_to_fahrenheit(temperature)
    st.success(f"{temperature} °C = {result:.2f} °F")

elif conversion == "Fahrenheit to Celsius":
    result = fahrenheit_to_celsius(temperature)
    st.success(f"{temperature} °F = {result:.2f} °C")

elif conversion == "Celsius to Kelvin":
    result = celsius_to_kelvin(temperature)
    st.success(f"{temperature} °C = {result:.2f} K")

elif conversion == "Kelvin to Celsius":
    result = kelvin_to_celsius(temperature)
    st.success(f"{temperature} K = {result:.2f} °C")
