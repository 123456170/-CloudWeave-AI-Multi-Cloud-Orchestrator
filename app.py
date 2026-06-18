import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px

st.set_page_config(page_title="CloudWeave AI", layout="wide")

# -----------------------------
# HEADER
# -----------------------------
st.title("☁️ CloudWeave AI – Multi-Cloud Orchestrator")
st.caption("Monitor AWS, Azure, GCP, Private Cloud & Edge workloads (Simulated Dashboard)")

# -----------------------------
# MOCK DATA
# -----------------------------
clouds = ["AWS", "Azure", "GCP", "Private Cloud", "Edge"]

data = pd.DataFrame({
    "Cloud": clouds,
    "Cost ($/hr)": np.random.randint(50, 300, len(clouds)),
    "Latency (ms)": np.random.randint(20, 200, len(clouds)),
    "CPU Utilization (%)": np.random.randint(10, 95, len(clouds)),
    "Risk Score": np.random.randint(1, 10, len(clouds))
})

# -----------------------------
# DASHBOARD METRICS
# -----------------------------
col1, col2, col3 = st.columns(3)

col1.metric("Total Cost/hr", f"${data['Cost ($/hr)'].sum()}")
col2.metric("Avg Latency", f"{data['Latency (ms)'].mean():.1f} ms")
col3.metric("Avg Risk Score", f"{data['Risk Score'].mean():.1f}/10")

st.divider()

# -----------------------------
# VISUALIZATIONS
# -----------------------------
st.subheader("📊 Cloud Cost Comparison")
fig1 = px.bar(data, x="Cloud", y="Cost ($/hr)", color="Cloud")
st.plotly_chart(fig1, use_container_width=True)

st.subheader("⚡ Latency Comparison")
fig2 = px.line(data, x="Cloud", y="Latency (ms)", markers=True)
st.plotly_chart(fig2, use_container_width=True)

st.subheader("🔥 CPU Utilization Heat View")
fig3 = px.scatter(data, x="Cloud", y="CPU Utilization (%)", size="Risk Score", color="Cloud")
st.plotly_chart(fig3, use_container_width=True)

# -----------------------------
# AI ORCHESTRATION ENGINE (SIMULATED)
# -----------------------------
st.divider()
st.subheader("🧠 CloudWeave AI Recommendations Engine")

highest_cost = data.loc[data["Cost ($/hr)"].idxmax(), "Cloud"]
lowest_latency = data.loc[data["Latency (ms)"].idxmin(), "Cloud"]
highest_risk = data.loc[data["Risk Score"].idxmax(), "Cloud"]

st.write(f"""
- 💸 **Cost Optimization:** Shift non-critical workloads away from *{highest_cost}*
- ⚡ **Latency Optimization:** Route real-time traffic to *{lowest_latency}*
- ⚠️ **Risk Alert:** *{highest_risk}* shows highest instability risk
""")

# -----------------------------
# SCENARIO SIMULATION
# -----------------------------
st.divider()
st.subheader("🌪️ Scenario Simulation")

scenario = st.selectbox(
    "Simulate event",
    ["No Failure", "AWS Outage", "Sudden Cost Spike", "Latency Surge in Edge"]
)

if scenario == "AWS Outage":
    st.error("AWS region failure detected → Auto-migrating workloads to Azure + GCP")
elif scenario == "Sudden Cost Spike":
    st.warning("Cost spike detected → shifting batch workloads to Private Cloud")
elif scenario == "Latency Surge in Edge":
    st.warning("Edge latency increase → rerouting to nearest cloud region")
else:
    st.success("All systems stable across multi-cloud infrastructure")

# -----------------------------
# SECURITY & SOVEREIGNTY
# -----------------------------
st.divider()
st.subheader("🔐 Data Sovereignty & Security Layer")

st.info("""
- Data residency policies enforced per region
- Sensitive workloads pinned to Private Cloud
- Encryption: AES-256 at rest, TLS in transit
- Zero-trust access model enabled
""")

# -----------------------------
# FOOTER
# -----------------------------
st.caption("CloudWeave AI – Simulation Mode | No real cloud credentials connected")