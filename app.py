import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

# Set page configuration
st.set_page_config(
    page_title="EV Charging Analysis",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for premium feel
st.markdown("""
<style>
    .reportview-container {
        background: #0e1117;
    }
    .main {
        color: #fafafa;
    }
    h1 {
        color: #00ADB5;
        font-family: 'Helvetica Neue', sans-serif;
        font-weight: 700;
    }
    h2, h3 {
        color: #EEEEEE;
        font-family: 'Helvetica Neue', sans-serif;
    }
    div[data-testid="stMetric"], .stMetric {
        background-color: #222831;
        padding: 15px;
        border-radius: 10px;
        border: 1px solid #393E46;
    }
    div[data-testid="stMetricValue"] {
        color: #00ADB5 !important;
    }
    div[data-testid="stMetricLabel"] {
        color: #EEEEEE !important;
    }
    .css-1d391kg {
        background-color: #222831;
    }
</style>
""", unsafe_allow_html=True)

# Load data
@st.cache_data
def load_data():
    try:
        df = pd.read_csv('ev_charging_data.csv')
        df['Start_Time'] = pd.to_datetime(df['Start_Time'])
        df['End_Time'] = pd.to_datetime(df['End_Time'])
        df['Hour'] = df['Start_Time'].dt.hour
        df['Day_of_Week'] = df['Start_Time'].dt.day_name()
        return df
    except FileNotFoundError:
        st.error("Data file not found. Please run 'generate_data.py' first.")
        return pd.DataFrame()

df = load_data()

if not df.empty:
    # Sidebar Filters
    st.sidebar.header("Filter Configuration")
    locations = st.sidebar.multiselect("Select Locations", options=df['Location'].unique(), default=df['Location'].unique())
    selected_vehicles = st.sidebar.multiselect("Select Vehicle Models", options=df['Vehicle_Model'].unique(), default=df['Vehicle_Model'].unique())
    
    filtered_df = df[(df['Location'].isin(locations)) & (df['Vehicle_Model'].isin(selected_vehicles))]

    # Header
    st.title("⚡ Electric Vehicle Charging Behavior Analysis")
    st.markdown("### Insights into Charging Patterns, Costs, and Efficiency")

    # Key Metrics
    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Total Sessions", len(filtered_df))
    col2.metric("Total Energy Consumed", f"{filtered_df['Energy_Consumed_kWh'].sum():,.0f} kWh")
    col3.metric("Avg. Charging Duration", f"{filtered_df['Duration_Minutes'].mean():.0f} min")
    col4.metric("Avg. Cost per Session", f"${filtered_df['Cost_USD'].mean():.2f}")

    st.markdown("---")

    # Layout: Row 1
    c1, c2 = st.columns((2, 1))

    with c1:
        st.subheader("📍  Charging Time vs Location")
        fig_loc = px.box(filtered_df, x='Location', y='Duration_Minutes', color='Location',
                         points="all", hover_data=['Vehicle_Model'],
                         color_discrete_sequence=px.colors.qualitative.Pastel)
        fig_loc.update_layout(paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)", font_color="white")
        st.plotly_chart(fig_loc, use_container_width=True)

    with c2:
        st.subheader("💰 Cost vs Battery Level")
        # Scatter plot to show relationship
        fig_cost = px.scatter(filtered_df, x='Energy_Consumed_kWh', y='Cost_USD', color='Location',
                              size='Duration_Minutes', hover_name='Vehicle_Model',
                              title="Cost vs Energy Consumed (Proxy for Battery Level Added)",
                              color_discrete_sequence=px.colors.qualitative.Pastel)
        fig_cost.update_layout(paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)", font_color="white")
        st.plotly_chart(fig_cost, use_container_width=True)

    # Layout: Row 2
    st.subheader("⏰ Peak Charging Hours")
    hourly_counts = filtered_df.groupby('Hour').size().reset_index(name='Sessions')
    
    fig_hist = px.bar(hourly_counts, x='Hour', y='Sessions', 
                      labels={'Hour': 'Hour of Day', 'Sessions': 'Number of Sessions'},
                      color='Sessions', color_continuous_scale='Tealgrn')
    fig_hist.update_layout(xaxis=dict(tickmode='linear', dtick=1),
                           paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)", font_color="white")
    st.plotly_chart(fig_hist, use_container_width=True)

    # DataFrame View
    with st.expander("View Raw Data"):
        st.dataframe(filtered_df.style.background_gradient(cmap="Blues", subset=['Cost_USD', 'Energy_Consumed_kWh']))
