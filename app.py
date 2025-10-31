import streamlit as st
import matplotlib.pyplot as plt
import plotly.express as px

# Line chart
chart_data = pd.DataFrame(np.random.randn(20, 3), columns=['A', 'B', 'C'])
st.line_chart(chart_data)

# Bar chart
st.bar_chart(chart_data)

# Matplotlib
fig, ax = plt.subplots()
ax.hist(np.random.randn(1000), bins=20)
st.pyplot(fig)

# Plotly
fig = px.scatter(df, x='Age', y='Name', size='Age', color='City')
st.plotly_chart(fig)