
from pathlib import Path

import streamlit as st
import pandas as pd
import plotly.express as px


# =========================================================
# PAGE CONFIGURATION
# =========================================================

st.set_page_config(
    page_title="Student Fee Optimistic Rollup Dashboard",
    page_icon="⛓️",
    layout="wide",
    initial_sidebar_state="expanded"
)


# =========================================================
# FILE PATHS
# =========================================================

BASE_DIR = Path(__file__).parent

# Supports CSV files in either root or data folder.
def find_csv(filename):
    possible_paths = [
        BASE_DIR / "data" / filename,
        BASE_DIR / filename
    ]

    for path in possible_paths:
        if path.exists():
            return path

    return None


TRANSACTION_FILE = find_csv("transactions.csv")
RESULT_FILE = find_csv("simulation_results.csv")


# =========================================================
# CUSTOM CSS
# =========================================================

st.markdown("""
<style>

.stApp {
    background-color: #f3f6fb;
}

header[data-testid="stHeader"] {
    background-color: transparent;
}

.main-title {
    background: linear-gradient(120deg, #102a43, #176b87);
    padding: 28px;
    border-radius: 14px;
    color: white;
    margin-bottom: 22px;
}

.main-title h1 {
    color: white;
    font-size: 30px;
    margin-bottom: 8px;
}

.main-title p {
    color: #e0f2fe;
    font-size: 15px;
}

.metric-card {
    background: white;
    padding: 20px;
    border-radius: 12px;
    border: 1px solid #dce5ef;
    box-shadow: 0 2px 8px rgba(0,0,0,0.04);
    min-height: 115px;
}

.metric-label {
    color: #526477;
    font-size: 14px;
    font-weight: 600;
}

.metric-value {
    color: #102a43;
    font-size: 27px;
    font-weight: 700;
    margin-top: 9px;
}

.section-title {
    color: #102a43;
    font-size: 21px;
    font-weight: 700;
    margin-top: 22px;
    margin-bottom: 12px;
}

.info-card {
    background: white;
    padding: 18px;
    border-radius: 12px;
    border: 1px solid #dce5ef;
    color: #102a43;
}

.footer {
    text-align: center;
    color: #64748b;
    padding: 22px;
    margin-top: 30px;
    border-top: 1px solid #dce5ef;
}

</style>
""", unsafe_allow_html=True)


# =========================================================
# LOAD DATA
# =========================================================

@st.cache_data
def load_csv(path):
    if path is None:
        return pd.DataFrame()

    try:
        return pd.read_csv(path)
    except Exception:
        return pd.DataFrame()


transactions = load_csv(TRANSACTION_FILE)
results = load_csv(RESULT_FILE)


# =========================================================
# DATA VALIDATION
# =========================================================

if not results.empty:

    required_columns = [
        "scenario",
        "total_transactions",
        "successful_transactions",
        "rejected_transactions",
        "submitted_fees",
        "collected_fees",
        "average_fee",
        "processing_time",
        "throughput_tps",
        "verification_result"
    ]

    missing_columns = [
        col for col in required_columns
        if col not in results.columns
    ]

    if missing_columns:
        st.error(
            "The simulation results CSV is missing columns: "
            + ", ".join(missing_columns)
        )
        st.stop()

    numeric_columns = [
        "total_transactions",
        "successful_transactions",
        "rejected_transactions",
        "submitted_fees",
        "collected_fees",
        "average_fee",
        "processing_time",
        "throughput_tps"
    ]

    for col in numeric_columns:
        results[col] = pd.to_numeric(
            results[col], errors="coerce"
        ).fillna(0)


# =========================================================
# HEADER
# =========================================================

st.markdown("""
<div class="main-title">
    <h1>⛓️ Student Fee Payment Optimistic Rollup</h1>
    <p>
        Blockchain-based Layer 2 Simulation |
        CPSEF Performance and Security Evaluation Dashboard
    </p>
</div>
""", unsafe_allow_html=True)


# =========================================================
# SIDEBAR NAVIGATION
# =========================================================

st.sidebar.title("⛓️ Project Navigation")

page = st.sidebar.radio(
    "Select Dashboard Page",
    [
        "Overview",
        "Student Transactions",
        "Performance Analysis",
        "Simulation History"
    ]
)

st.sidebar.divider()

st.sidebar.info(
    "This project is an educational Python simulation "
    "of Optimistic Rollup concepts."
)


# =========================================================
# REUSABLE METRIC CARD
# =========================================================

def metric_card(label, value):
    st.markdown(
        f"""
        <div class="metric-card">
            <div class="metric-label">{label}</div>
            <div class="metric-value">{value}</div>
        </div>
        """,
        unsafe_allow_html=True
    )


# =========================================================
# OVERVIEW PAGE
# =========================================================

if page == "Overview":

    st.markdown(
        '<div class="section-title">Overall Simulation Summary</div>',
        unsafe_allow_html=True
    )

    if results.empty:

        st.warning(
            "No simulation results available. "
            "Check that simulation_results.csv exists "
            "in the repository root or data folder."
        )

    else:

        total_transactions = int(
            results["total_transactions"].sum()
        )

        successful = int(
            results["successful_transactions"].sum()
        )

        rejected = int(
            results["rejected_transactions"].sum()
        )

        total_collected = results[
            "collected_fees"
        ].sum()

        total_submitted = results[
            "submitted_fees"
        ].sum()

        average_throughput = results[
            "throughput_tps"
        ].mean()

        c1, c2, c3 = st.columns(3)

        with c1:
            metric_card(
                "Total Transactions",
                f"{total_transactions:,}"
            )

        with c2:
            metric_card(
                "Successful Transactions",
                f"{successful:,}"
            )

        with c3:
            metric_card(
                "Rejected Transactions",
                f"{rejected:,}"
            )

        c4, c5, c6 = st.columns(3)

        with c4:
            metric_card(
                "Total Fees Collected",
                f"PKR {total_collected:,.2f}"
            )

        with c5:
            metric_card(
                "Total Fees Submitted",
                f"PKR {total_submitted:,.2f}"
            )

        with c6:
            metric_card(
                "Average Throughput",
                f"{average_throughput:,.2f} TPS"
            )

        # Latest scenario
        st.markdown(
            '<div class="section-title">Latest Scenario Performance</div>',
            unsafe_allow_html=True
        )

        latest = results.iloc[-1]

        a, b, c, d = st.columns(4)

        with a:
            metric_card(
                "Scenario",
                str(latest["scenario"])
            )

        with b:
            metric_card(
                "Successful",
                str(int(latest["successful_transactions"]))
            )

        with c:
            metric_card(
                "Rejected",
                str(int(latest["rejected_transactions"]))
            )

        with d:
            metric_card(
                "Verification",
                str(latest["verification_result"])
            )

        st.markdown(
            '<div class="section-title">Scenario Comparison</div>',
            unsafe_allow_html=True
        )

        comparison = results.groupby(
            "scenario", as_index=False
        )[
            [
                "successful_transactions",
                "rejected_transactions",
                "collected_fees"
            ]
        ].sum()

        fig = px.bar(
            comparison,
            x="scenario",
            y=[
                "successful_transactions",
                "rejected_transactions"
            ],
            barmode="group",
            title="Successful vs Rejected Transactions",
            labels={
                "value": "Number of Transactions",
                "scenario": "Simulation Scenario",
                "variable": "Transaction Status"
            }
        )

        st.plotly_chart(fig, use_container_width=True)


# =========================================================
# STUDENT TRANSACTIONS PAGE
# =========================================================

elif page == "Student Transactions":

    st.markdown(
        '<div class="section-title">Student Fee Transactions</div>',
        unsafe_allow_html=True
    )

    if transactions.empty:

        st.warning(
            "No student transaction data found. "
            "Check transactions.csv in the root or data folder."
        )

    else:

        required = [
            "student_id",
            "student_name",
            "amount"
        ]

        if all(col in transactions.columns for col in required):

            transactions["amount"] = pd.to_numeric(
                transactions["amount"],
                errors="coerce"
            ).fillna(0)

            total_students = len(transactions)
            total_fees = transactions["amount"].sum()

            c1, c2 = st.columns(2)

            with c1:
                metric_card(
                    "Total Student Records",
                    str(total_students)
                )

            with c2:
                metric_card(
                    "Total Fee Amount",
                    f"PKR {total_fees:,.2f}"
                )

            st.markdown("### Student Fee Records")

            st.dataframe(
                transactions,
                use_container_width=True,
                hide_index=True
            )

            fig = px.bar(
                transactions,
                x="student_name",
                y="amount",
                color="student_name",
                title="Student-wise Fee Collection",
                labels={
                    "student_name": "Student",
                    "amount": "Fee Amount (PKR)"
                }
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

        else:
            st.error(
                "transactions.csv must contain "
                "student_id, student_name, and amount columns."
            )


# =========================================================
# PERFORMANCE ANALYSIS PAGE
# =========================================================

elif page == "Performance Analysis":

    st.markdown(
        '<div class="section-title">CPSEF Performance Analysis</div>',
        unsafe_allow_html=True
    )

    if results.empty:

        st.warning("No simulation results available.")

    else:

        # 1. Transaction Status
        status_data = results[
            [
                "scenario",
                "successful_transactions",
                "rejected_transactions"
            ]
        ].melt(
            id_vars="scenario",
            var_name="Transaction Status",
            value_name="Transactions"
        )

        fig1 = px.bar(
            status_data,
            x="scenario",
            y="Transactions",
            color="Transaction Status",
            barmode="group",
            title="1. Transaction Status Comparison"
        )

        st.plotly_chart(
            fig1,
            use_container_width=True
        )

        # 2. Throughput
        fig2 = px.bar(
            results,
            x="scenario",
            y="throughput_tps",
            color="scenario",
            title="2. Throughput Comparison",
            labels={
                "throughput_tps": "Throughput (TPS)",
                "scenario": "Scenario"
            }
        )

        st.plotly_chart(
            fig2,
            use_container_width=True
        )

        # 3. Processing Time
        fig3 = px.bar(
            results,
            x="scenario",
            y="processing_time",
            color="scenario",
            title="3. Processing Time Comparison",
            labels={
                "processing_time": "Processing Time (Seconds)",
                "scenario": "Scenario"
            }
        )

        st.plotly_chart(
            fig3,
            use_container_width=True
        )

        # 4. Fee Comparison
        fee_data = results[
            [
                "scenario",
                "submitted_fees",
                "collected_fees"
            ]
        ].melt(
            id_vars="scenario",
            var_name="Fee Type",
            value_name="Amount"
        )

        fig4 = px.bar(
            fee_data,
            x="scenario",
            y="Amount",
            color="Fee Type",
            barmode="group",
            title="4. Fee Comparison",
            labels={
                "Amount": "Fee Amount (PKR)",
                "scenario": "Scenario"
            }
        )

        st.plotly_chart(
            fig4,
            use_container_width=True
        )

        # 5. Average Fee
        fig5 = px.bar(
            results,
            x="scenario",
            y="average_fee",
            color="scenario",
            title="5. Average Fee Comparison",
            labels={
                "average_fee": "Average Fee (PKR)",
                "scenario": "Scenario"
            }
        )

        st.plotly_chart(
            fig5,
            use_container_width=True
        )

        st.markdown("### Detailed Performance Data")

        st.dataframe(
            results,
            use_container_width=True,
            hide_index=True
        )


# =========================================================
# SIMULATION HISTORY PAGE
# =========================================================

elif page == "Simulation History":

    st.markdown(
        '<div class="section-title">Simulation History</div>',
        unsafe_allow_html=True
    )

    if results.empty:

        st.warning("No simulation history found.")

    else:

        st.dataframe(
            results,
            use_container_width=True,
            hide_index=True
        )

        st.markdown("### Download Simulation Results")

        csv_data = results.to_csv(
            index=False
        ).encode("utf-8")

        st.download_button(
            label="Download Simulation Results CSV",
            data=csv_data,
            file_name="simulation_results.csv",
            mime="text/csv"
        )


# =========================================================
# FOOTER
# =========================================================

st.markdown("""
<div class="footer">
    <b>Student Fee Payment Optimistic Rollup</b><br>
    Blockchain Project | CPSEF Evaluation Framework<br><br>
    Educational Python simulation only.
    It does not connect to a real blockchain network.<br>
    TPS represents local Python simulation throughput,
    not actual blockchain network throughput.
</div>
""", unsafe_allow_html=True)
