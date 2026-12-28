
import json
from pathlib import Path

import streamlit as st
import pandas as pd
import plotly.express as px

# Page configuration
st.set_page_config(
    page_title="5G Cybersecurity Threat Explorer",
    page_icon="🛡️",
    layout="wide"
)

# Locate project directory
BASE_DIR = Path(__file__).resolve().parent

# Load JSON data
def load_json(filename):
    path = BASE_DIR / "data" / filename

    with open(path, encoding="utf-8") as file:
        return json.load(file)


network_functions = load_json("network_functions.json")
threats = load_json("threats.json")

# Convert threats into a DataFrame
threat_df = pd.DataFrame(threats)

# Application heading
st.title("🛡️ 5G Cybersecurity Threat Explorer")

st.caption(
    "An interactive educational platform for exploring "
    "5G architecture and cybersecurity threats."
)

# Sidebar navigation
st.sidebar.title("Navigation")

page = st.sidebar.radio(
    "Select a page",
    [
        "Overview",
        "Network Functions",
        "Threat Explorer",
        "Threat Analytics",
        "About"
    ]
)

# Overview page
if page == "Overview":

    st.header("5G Network Architecture")

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Network Functions",
        len(network_functions)
    )

    col2.metric(
        "Illustrative Threats",
        len(threats)
    )

    col3.metric(
        "High Severity",
        len(threat_df[threat_df["severity"] == "High"])
    )

    st.graphviz_chart("""
        digraph {
            rankdir=LR;
            node [shape=box, style=rounded];

            UE -> RAN;
            RAN -> AMF;
            AMF -> SMF;
            AMF -> AUSF;
            AUSF -> UDM;
            AMF -> NRF [style=dashed];
            SMF -> NRF [style=dashed];
            SMF -> UPF [label="Control"];
            RAN -> UPF [label="User data"];
            UPF -> Internet;
        }
    """)

    st.caption(
        "Simplified educational architecture. "
        "Not a complete 3GPP network diagram."
    )

    st.subheader("Project Objective")

    st.write(
        "Explore 5G network functions, identify potential "
        "security concerns and understand defensive controls."
    )

# Network Functions page
elif page == "Network Functions":

    st.header("Explore Network Functions")

    selected = st.selectbox(
        "Choose a network function",
        [nf["id"] for nf in network_functions]
    )

    nf = next(
        item for item in network_functions
        if item["id"] == selected
    )

    st.subheader(nf["name"])

    st.write("**Segment:**", nf["segment"])

    st.subheader("Primary Function")
    st.info(nf["description"])

    st.subheader("Security Concern")
    st.warning(nf["security_concern"])

    st.subheader("Defensive Controls")
    st.success(nf["mitigation"])

    st.subheader("Related Threats")

    related = threat_df[
        threat_df["component"] == selected
    ]

    if related.empty:
        st.info("No threats mapped yet.")
    else:
        st.dataframe(
            related,
            hide_index=True
        )

# Threat Explorer page
elif page == "Threat Explorer":

    st.header("Explore Cybersecurity Threats")

    search = st.text_input("Search threats")

    severity = st.selectbox(
        "Filter by severity",
        ["All", "High", "Medium", "Low"]
    )

    filtered = threat_df.copy()

    if search:
        filtered = filtered[
            filtered.apply(
                lambda row: search.lower()
                in " ".join(row.astype(str)).lower(),
                axis=1
            )
        ]

    if severity != "All":
        filtered = filtered[
            filtered["severity"] == severity
        ]

    st.write("Threats found:", len(filtered))

    st.dataframe(
        filtered,
        hide_index=True
    )

    st.download_button(
        label="Download Threat Report",
        data=filtered.to_csv(index=False),
        file_name="threat_report.csv",
        mime="text/csv"
    )

# Threat Analytics page
elif page == "Threat Analytics":

    st.header("Threat Analytics")

    severity_chart = px.pie(
        threat_df,
        names="severity",
        title="Threat Severity Distribution",
        hole=0.4
    )

    st.plotly_chart(severity_chart)

    impact_chart = px.histogram(
        threat_df,
        x="impact",
        color="severity",
        title="Security Impact Distribution"
    )

    st.plotly_chart(impact_chart)

    st.caption(
        "Charts summarize illustrative threat records, "
        "not real-world attack frequencies."
    )

# About page
elif page == "About":

    st.header("About This Project")

    st.write(
        "An independent educational project exploring "
        "5G cybersecurity and threat modelling."
    )

    st.subheader("Technologies")

    st.write(
        "Python, JSON, Streamlit, Pandas, Plotly and Graphviz."
    )

    st.subheader("References")

    st.markdown(
        "[MITRE FiGHT](https://fight.mitre.org/)"
    )

    st.markdown(
        "[MITRE ATT&CK](https://attack.mitre.org/)"
    )

    st.markdown(
        "[3GPP](https://www.3gpp.org/)"
    )

    st.subheader("Disclaimer")

    st.write(
        "This application uses illustrative threat data "
        "and does not execute attacks or connect to "
        "live 5G infrastructure."
    )
