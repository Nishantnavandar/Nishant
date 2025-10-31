import streamlit as st
import pandas as pd
import plotly.express as px
import io

# --- Data from the 'Asset Class.docx' file ---
# We hardcode the data here as CSV-style strings

LOW_RISK_DATA = """Asset Class,Risk,Reward,Time of Investment,Percentage
Equity large cap,Low,Moderate,5-10 years,10
Equity mid cap,Medium,Moderate,5-10 years,5
Equity small cap,Medium,Moderate,5-10 years,5
Debts,Low,Stable,5-10 years,50
Mutual funds,Low,Moderate,5-10 years,5
ETFs,Low,Moderate,5-10 years,5
Real Estate,Low,Steady,10+ years,5
Commodity,Medium,Hedge,5 years,0
Gold,Medium,Hedge,5 years,10
Silver,Medium,Hedge,5 years,0
Bank Deposits,Very Low,Stable,1-3 years,3
Corporate FD,Low,Stable,2-5 years,2
Sovereign Gold Bonds,Low,Hedge,5+ years,0
NFT,High,Speculative,5+ years,0
Bonds,Low,Stable,5-10 years,5
"""

MODERATE_RISK_DATA = """Asset Class,Risk,Reward,Time of Investment,Percentage
Equity large cap,Medium,High,10+ years,20
Equity mid cap,Medium,High,10+ years,15
Equity small cap,High,High,10+ years,10
Debts,Low,Stable,5-10 years,30
Mutual funds,Medium,High,10+ years,5
ETFs,Medium,High,10+ years,5
Real Estate,Medium,Steady,15+ years,5
Commodity,Medium,Hedge,5+ years,2
Gold,Medium,Hedge,5+ years,6
Silver,Medium,Hedge,5+ years,2
Bank Deposits,Low,Stable,2-5 years,0
Corporate FD,Low,Stable,2-5 years,0
Sovereign Gold Bonds,Low,Hedge,8+ years,3
NFT,High,Speculative,10+ years,0
Bonds,Low,Stable,5-10 years,7
"""

HIGH_RISK_DATA = """Asset Class,Risk,Reward,Time of Investment,Percentage
Equity large cap,Medium,High,15+ years,40
Equity mid cap,Medium,High,15+ years,20
Equity small cap,High,High,15+ years,15
Debts,Low,Stable,10+ years,15
Mutual funds,Medium,High,15+ years,5
ETFs,Medium,High,15+ years,2
Real Estate,Medium,Steady,20+ years,2
Commodity,Medium,Hedge,5+ years,1
Gold,Medium,Hedge,5+ years,3
Silver,Medium,Hedge,5+ years,1
Bank Deposits,Very Low,Stable,2-3 years,0
Corporate FD,Low,Stable,2-5 years,0
Sovereign Gold Bonds,Low,Hedge,8+ years,1
NFT,High,Speculative,15+ years,0
Bonds,Low,Stable,10+ years,5
"""

# --- Helper Function ---

@st.cache_data  # Cache the data loading for better performance
def load_data(csv_string):
    """Loads the CSV string data into a pandas DataFrame."""
    try:
        data = io.StringIO(csv_string)
        df = pd.read_csv(data)
        
        # Clean the 'Percentage' column (remove '%' and convert to integer)
        df['Percentage'] = df['Percentage'].astype(str).str.replace('%', '').astype(int)
        
        return df
    except Exception as e:
        st.error(f"Error loading data: {e}")
        return pd.DataFrame()

# --- Main Application ---
def main():
    # --- Page Configuration ---
    st.set_page_config(
        page_title="Investment Portfolio Allocator",
        page_icon="💰",
        layout="wide"
    )

    # --- Title and Description ---
    st.title("💰 Investment Portfolio Allocator")
    st.markdown("Select your risk profile to see a suggested asset allocation based on the data provided.")

    # --- Load DataFrames ---
    df_low = load_data(LOW_RISK_DATA)
    df_moderate = load_data(MODERATE_RISK_DATA)
    df_high = load_data(HIGH_RISK_DATA)

    # --- User Input: Risk Profile Selector ---
    profile_options = {
        "Low Risk Profile (Age 45-65)": df_low,
        "Moderate Risk Profile (Age 30-45)": df_moderate,
        "High Risk Profile (Age 25-30)": df_high
    }
    
    selected_profile_name = st.selectbox(
        "Please select your risk profile:",
        options=list(profile_options.keys())
    )
    
    # Get the corresponding DataFrame
    df_selected = profile_options[selected_profile_name]

    if not df_selected.empty:
        # --- Display the Allocation ---
        st.header(f"Suggested Allocation for: {selected_profile_name}")

        # Filter out assets with 0% allocation for the pie chart
        df_chart = df_selected[df_selected['Percentage'] > 0].copy()

        # --- 1. Interactive Pie Chart ---
        fig = px.pie(
            df_chart,
            values='Percentage',
            names='Asset Class',
            title='Portfolio Allocation by Asset Class',
            hole=0.3  # Creates a "donut" chart
        )
        
        fig.update_traces(
            textposition='inside',
            textinfo='percent+label',
            pull=[0.05 if row['Percentage'] < 10 else 0 for index, row in df_chart.iterrows()]
        )
        
        fig.update_layout(
            legend_title_text='Asset Classes',
            uniformtext_minsize=12, 
            uniformtext_mode='hide'
        )
        
        st.plotly_chart(fig, use_container_width=True)

        # --- 2. Detailed Data Table ---
        st.header("Detailed Breakdown")
        
        # Format the Percentage column to show '%'
        st.dataframe(
            df_selected.style.format({"Percentage": "{}%"}),
            use_container_width=True
        )
    else:
        st.warning("Could not display data for the selected profile.")

if __name__ == "__main__":
    main()
