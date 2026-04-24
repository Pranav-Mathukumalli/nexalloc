import streamlit as st
import pandas as pd
import random

st.title("🚀 NexAlloc - Smart Resource Dashboard")

locations = ["Hospital A", "Warehouse B", "City Grid C", "Relief Camp D"]
resources = [random.randint(10, 100) for _ in locations]

df = pd.DataFrame({
    "Location": locations,
    "Resource Level": resources
})

st.dataframe(df)
st.bar_chart(df.set_index("Location"))

st.write("System running successfully ✅")