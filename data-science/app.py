import streamlit as st
import pandas as pd
st.title("IEAP Predictive Dashboard")
data = {"Attrition Risk": [0.2, 0.4, 0.6], "Invoice Fraud Score": [0.1, 0.3, 0.7]}
st.table(pd.DataFrame(data))
