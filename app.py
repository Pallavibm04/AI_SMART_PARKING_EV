
import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="SmartPark AI",
    page_icon="🌸",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==========================================
# CUSTOM DESIGN
# ==========================================

st.markdown("""
<style>

.stApp {
    background-color: #FBF8FA;
    color: #493C4B;
}

[data-testid="stHeader"] {
    background: transparent;
}

[data-testid="stSidebar"] {
    background-color: #F5E8EF;
    border-right: 1px solid #EBD6E1;
}

[data-testid="stSidebar"] * {
    color: #63485A;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
}

h1, h2, h3 {
    color: #563D50 !important;
}

p {
    color: #776776;
}

.hero {
    background: linear-gradient(115deg, #F5E2EC, #EEE8FA, #F8EEDC);
    padding: 30px;
    border-radius: 20px;
    border: 1px solid #EBDCE8;
    margin-bottom: 25px;
}

.hero h1 {
    color: #563D50 !important;
    font-size: 34px;
    margin-bottom: 8px;
}

.hero p {
    color: #775F76;
    font-size: 15px;
}

.metric-card {
    background: white;
    border: 1px solid #EDDFE8;
    border-radius: 17px;
    padding: 21px;
    box-shadow: 0 4px 15px rgba(120, 78, 105, 0.06);
    min-height: 135px;
}

.metric-label {
    color: #947E91;
    font-size: 13px;
    font-weight: 600;
}

.metric-value {
    color: #684D68;
    font-size: 32px;
    font-weight: 700;
    margin-top: 9px;
}

.metric-note {
    color: #B47A9B;
    font-size: 12px;
    margin-top: 5px;
}

.panel {
    background: white;
    border: 1px solid #EDDFE8;
    border-radius: 17px;
    padding: 20px;
    box-shadow: 0 4px 15px rgba(120, 78, 105, 0.05);
}

.charger-card {
    background: linear-gradient(135deg, #FFFFFF, #F7EFF8);
    border: 1px solid #EADCEB;
    border-radius: 15px;
    padding: 18px;
}

.available {
    color: #419A78;
    font-weight: 700;
}

.occupied {
    color: #C16E91;
    font-weight: 700;
}

.slot {
    padding: 13px 5px;
    border-radius: 10px;
    text-align: center;
    font-size: 12px;
    font-weight: 600;
    margin-bottom: 8px;
}

.slot-free {
    background: #E2F3E9;
    color: #347D5D;
}

.slot-busy {
    background: #F8E2EC;
    color: #A44E74;
}

.slot-ev {
    background: #EEE7FA;
    color: #7756A4;
}

section[data-testid="stSidebar"] button {
    border-radius: 10px;
}

.stButton button {
    background: #B77A9D;
    color: white;
    border: none;
    border-radius: 10px;
}

.stButton button:hover {
    background: #9E6486;
    color: white;
    border: none;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# SIDEBAR
# ==========================================

with st.sidebar:

    st.markdown("# 🌸 SmartPark AI")
    st.caption("INTELLIGENT MOBILITY PLATFORM")

    st.divider()

    menu = st.radio(
        "NAVIGATION",
        [
            "Dashboard",
            "User Management",
            "Vehicle Management",
            "Parking Management",
            "EV Charging",
            "Weather Analysis",
            "Traffic Analysis",
            "Event Management",
            "ML Predictions",
            "Smart Allocation",
            "Analytics",
            "Admin Settings"
        ]
    )

    st.divider()

    st.markdown("### ✨ System Status")

    st.success("System Online")

    st.caption("AI-powered parking intelligence")
    st.caption("MCA Mini Project | 2026")


# ==========================================
# DEMONSTRATION DATA
# ==========================================

total_slots = 100
occupied_slots = 65
available_slots = 35

total_chargers = 20
occupied_chargers = 12
available_chargers = 8

hourly_data = pd.DataFrame({
    "Hour": [
        "8 AM", "9 AM", "10 AM", "11 AM",
        "12 PM", "1 PM", "2 PM", "3 PM",
        "4 PM", "5 PM"
    ],
    "Occupancy": [25, 38, 52, 65, 72, 80, 75, 68, 60, 45]
})

# ==========================================
# REUSABLE KPI CARD
# ==========================================

def metric_card(label, value, note, icon):

    st.markdown(f"""
    <div class="metric-card">
        <div style="font-size:24px;">{icon}</div>
        <div class="metric-label">{label}</div>
        <div class="metric-value">{value}</div>
        <div class="metric-note">{note}</div>
    </div>
    """, unsafe_allow_html=True)


# ==========================================
# DASHBOARD
# ==========================================

if menu == "Dashboard":

    st.markdown("""
    <div class="hero">
        <h1>🌷 Smart Parking Dashboard</h1>
        <p>
        Welcome to your intelligent mobility control center.
        Monitor parking availability, EV charging and
        AI-powered parking predictions.
        </p>
    </div>
    """, unsafe_allow_html=True)

    # KPI SECTION

    st.subheader("✨ Infrastructure Overview")

    c1, c2, c3, c4 = st.columns(4)

    with c1:
        metric_card(
            "TOTAL PARKING SLOTS",
            "100",
            "Overall capacity",
            "🅿️"
        )

    with c2:
        metric_card(
            "AVAILABLE SLOTS",
            "35",
            "35% availability",
            "🌸"
        )

    with c3:
        metric_card(
            "EV CHARGING STATIONS",
            "20",
            "Total chargers",
            "⚡"
        )

    with c4:
        metric_card(
            "AVAILABLE CHARGERS",
            "8",
            "40% availability",
            "🔋"
        )

    st.write("")

    # CHART SECTION

    left, right = st.columns(2)

    with left:

        st.markdown("### Parking Occupancy")

        fig = go.Figure(
            data=[
                go.Pie(
                    labels=["Occupied", "Available"],
                    values=[65, 35],
                    hole=0.70,
                    marker=dict(
                        colors=["#C47B9D", "#B7A0D8"]
                    ),
                    textinfo="label+percent"
                )
            ]
        )

        fig.update_layout(
            height=350,
            template="plotly_white",
            paper_bgcolor="white",
            plot_bgcolor="white",
            margin=dict(t=25, b=25, l=15, r=15),
            showlegend=False,
            annotations=[
                dict(
                    text="65%<br>Occupied",
                    x=0.5,
                    y=0.5,
                    showarrow=False,
                    font=dict(
                        size=19,
                        color="#684D68"
                    )
                )
            ]
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    with right:

        st.markdown("### Hourly Parking Demand")

        fig2 = px.area(
            hourly_data,
            x="Hour",
            y="Occupancy",
            markers=True
        )

        fig2.update_traces(
            line_color="#B77A9D",
            fillcolor="rgba(183,122,157,0.17)",
            marker=dict(size=8)
        )

        fig2.update_layout(
            height=350,
            template="plotly_white",
            paper_bgcolor="white",
            plot_bgcolor="white",
            yaxis_range=[0, 100],
            margin=dict(t=25, b=25, l=15, r=15),
            yaxis_title="Occupancy (%)",
            xaxis_title="Arrival Time"
        )

        st.plotly_chart(
            fig2,
            use_container_width=True
        )

    # PARKING SLOT VISUALIZATION

    st.divider()

    st.subheader("🅿️ Parking Space Overview")

    st.caption(
        "Illustrative parking layout – live slot integration "
        "will be added later."
    )

    slot_columns = st.columns(10)

    for i in range(1, 21):

        with slot_columns[(i - 1) % 10]:

            if i <= 13:
                status = "slot-busy"
                label = "Occupied"
            elif i <= 17:
                status = "slot-free"
                label = "Available"
            else:
                status = "slot-ev"
                label = "EV Slot"

            st.markdown(
                f"""
                <div class="slot {status}">
                    P{i:02d}<br>{label}
                </div>
                """,
                unsafe_allow_html=True
            )

    # CHARGING STATIONS

    st.divider()

    st.subheader("⚡ EV Charging Stations")

    charger_columns = st.columns(4)

    charger_details = [
        ("Charger 01", "Available", "7 kW", "AC"),
        ("Charger 02", "Occupied", "11 kW", "AC"),
        ("Charger 03", "Available", "22 kW", "DC"),
        ("Charger 04", "Occupied", "7 kW", "AC")
    ]

    for col, charger in zip(
        charger_columns,
        charger_details
    ):

        name, status, power, charger_type = charger

        with col:

            status_class = (
                "available"
                if status == "Available"
                else "occupied"
            )

            st.markdown(
                f"""
                <div class="charger-card">
                    <h4>⚡ {name}</h4>
                    <p>Type: {charger_type}</p>
                    <p>Power: {power}</p>
                    <p class="{status_class}">● {status}</p>
                </div>
                """,
                unsafe_allow_html=True
            )

    # RECENT VEHICLES

    st.divider()

    st.subheader("🚘 Recent Vehicle Activity")

    vehicle_data = pd.DataFrame({
        "Vehicle ID": ["V101", "V102", "V103", "V104"],
        "Vehicle Type": ["EV", "Normal", "EV", "Normal"],
        "Parking Slot": ["P01", "P05", "P08", "P12"],
        "Arrival Time": [
            "09:00 AM",
            "09:15 AM",
            "09:30 AM",
            "10:00 AM"
        ],
        "Status": [
            "Charging",
            "Parked",
            "Charging",
            "Parked"
        ]
    })

    st.dataframe(
        vehicle_data,
        use_container_width=True,
        hide_index=True
    )

    st.caption(
        "Demo dashboard | Sample data only | "
        "Database integration pending"
    )


# ==========================================
# OTHER MODULES
# ==========================================

else:

    st.markdown(f"""
    <div class="hero">
        <h1>🌸 {menu}</h1>
        <p>SmartPark AI – Intelligent Mobility Platform</p>
    </div>
    """, unsafe_allow_html=True)

    st.info(
        f"The {menu} module will be implemented "
        "and connected to the database in upcoming phases."
    )

    if menu == "ML Predictions":

        st.subheader("Machine Learning Models")

        st.write("""
        **Model 1:** Random Forest Regression – Parking Duration

        **Model 2:** Random Forest Regression – Parking Occupancy

        **Model 3:** XGBoost Regression – Energy Consumption

        **Model 4:** Random Forest Regression – Charging Duration
        """)

    elif menu == "Smart Allocation":

        st.subheader("Intelligent Resource Allocation")

        st.write("""
        The allocation mechanism will consider:

        - Parking availability
        - Vehicle type
        - EV battery percentage
        - Charger compatibility
        - Expected departure time
        - Charging priority
        """)

    elif menu == "Weather Analysis":

        st.subheader("Weather Parameters")

        st.write(
            "Temperature, humidity, rainfall "
            "and weather condition."
        )

    elif menu == "Traffic Analysis":

        st.subheader("Traffic Parameters")

        st.write(
            "Traffic density, arrival hour, day of week "
            "and historical parking occupancy."
        )

    elif menu == "Event Management":

        st.subheader("Event Information")

        st.write(
            "Event name, date, expected crowd "
            "and event category."
        )
