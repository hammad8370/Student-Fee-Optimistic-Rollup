
from pathlib import Path

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st


# ============================================================
# STUDENT FEE PAYMENT OPTIMISTIC ROLLUP
# CPSEF WEB DASHBOARD
# ============================================================

BASE_DIR = Path(__file__).parent
DATA_DIR = BASE_DIR / "data"

TRANSACTION_FILE = DATA_DIR / "transactions.csv"
RESULT_FILE = DATA_DIR / "simulation_results.csv"


# ============================================================
# PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="Student Fee Optimistic Rollup",
    page_icon="⛓️",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ============================================================
# CUSTOM CSS
# ============================================================

st.markdown("""
<style>

/* Main background */
.stApp {
    background: #f1f5f9;
}

/* Main content */
.block-container {
    padding-top: 1.5rem;
    padding-bottom: 2rem;
}

/* Header */
.main-title {
    color: #ffffff;
    font-size: 30px;
    font-weight: 800;
    margin-bottom: 5px;
}

.main-subtitle {
    color: #cbd5e1;
    font-size: 14px;
}

/* Dashboard header */
.dashboard-header {
    background: linear-gradient(120deg, #0f172a, #1e3a8a);
    padding: 28px;
    border-radius: 16px;
    margin-bottom: 24px;
    box-shadow: 0 5px 18px rgba(15, 23, 42, 0.15);
}

/* Metric cards */
.metric-card {
    background: #ffffff;
    border: 1px solid #dbeafe;
    border-left: 5px solid #2563eb;
    border-radius: 13px;
    padding: 20px;
    min-height: 120px;
    box-shadow: 0 3px 12px rgba(15, 23, 42, 0.06);
}

.metric-label {
    color: #64748b;
    font-size: 13px;
    font-weight: 600;
    margin-bottom: 12px;
}

.metric-value {
    color: #0f172a;
    font-size: 27px;
    font-weight: 800;
    overflow-wrap: anywhere;
}

.metric-note {
    color: #64748b;
    font-size: 12px;
    margin-top: 7px;
}

/* Section headings */
.section-heading {
    color: #172554;
    font-size: 22px;
    font-weight: 800;
    margin-top: 12px;
    margin-bottom: 15px;
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background: #0f172a;
}

section[data-testid="stSidebar"] * {
    color: #ffffff;
}

/* Buttons */
.stButton button {
    border-radius: 9px;
    font-weight: 600;
}

/* Dataframes */
[data-testid="stDataFrame"] {
    border-radius: 10px;
}

/* Footer */
.footer {
    text-align: center;
    color: #64748b;
    font-size: 12px;
    padding: 20px;
}

</style>
""", unsafe_allow_html=True)


# ============================================================
# LOAD DATA
# ============================================================

@st.cache_data(ttl=3)
def load_data():

    if TRANSACTION_FILE.exists():
        transactions = pd.read_csv(TRANSACTION_FILE)
    else:
        transactions = pd.DataFrame(
            columns=["student_id", "student_name", "amount"]
        )

    if RESULT_FILE.exists():
        results = pd.read_csv(RESULT_FILE)
    else:
        results = pd.DataFrame()

    return transactions, results


transactions, results = load_data()


# ============================================================
# HELPER FUNCTIONS
# ============================================================

def metric_card(label, value, note, color="#2563eb"):

    st.markdown(
        f"""
        <div class="metric-card" style="border-left-color:{color};">
            <div class="metric-label">{label}</div>
            <div class="metric-value">{value}</div>
            <div class="metric-note">{note}</div>
        </div>
        """,
        unsafe_allow_html=True
    )


def section_title(title):

    st.markdown(
        f'<div class="section-heading">{title}</div>',
        unsafe_allow_html=True
    )


# ============================================================
# SIDEBAR
# ============================================================

st.sidebar.markdown("# ⛓️ ROLLUP SYSTEM")
st.sidebar.markdown("### CPSEF Dashboard")
st.sidebar.success("Dashboard Online")

st.sidebar.markdown("---")

st.sidebar.markdown("### Navigation")

page = st.sidebar.radio(
    "Select Dashboard Section",
    [
        "Overview",
        "Student Transactions",
        "Performance Analysis",
        "Simulation History"
    ]
)

st.sidebar.markdown("---")

if st.sidebar.button("🔄 Refresh Dashboard", use_container_width=True):
    st.cache_data.clear()
    st.rerun()

st.sidebar.markdown("### Simulation Instructions")
st.sidebar.code(
    "python main.py",
    language="powershell"
)

st.sidebar.caption(
    "Run your simulation in another terminal, then refresh this dashboard."
)


# ============================================================
# HEADER
# ============================================================

st.markdown(
    """
    <div class="dashboard-header">
        <div class="main-title">
            ⛓️ Student Fee Payment Optimistic Rollup
        </div>
        <div class="main-subtitle">
            Combined Performance and Security Evaluation Framework (CPSEF)
        </div>
        <br>
        <span style="
            background:#16a34a;
            color:white;
            padding:6px 12px;
            border-radius:20px;
            font-size:12px;
            font-weight:700;">
            ● SYSTEM DASHBOARD
        </span>
    </div>
    """,
    unsafe_allow_html=True
)


# ============================================================
# DATA VALIDATION
# ============================================================

required_transaction_columns = {
    "student_id", "student_name", "amount"
}

required_result_columns = {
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
}

if not required_transaction_columns.issubset(transactions.columns):

    st.error(
        "Transaction CSV is missing required columns. "
        "Required: student_id, student_name, amount."
    )
    st.stop()

if not results.empty and not required_result_columns.issubset(results.columns):

    st.error(
        "Simulation results CSV has an unexpected format. "
        "Please check data/simulation_results.csv."
    )
    st.stop()


# Convert numerical columns safely
if not transactions.empty:
    transactions["amount"] = pd.to_numeric(
        transactions["amount"], errors="coerce"
    ).fillna(0)

if not results.empty:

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

    for column in numeric_columns:
        results[column] = pd.to_numeric(
            results[column], errors="coerce"
        ).fillna(0)


# ============================================================
# PAGE 1: OVERVIEW
# ============================================================

if page == "Overview":

    section_title("📊 Overall Simulation Summary")

    if results.empty:

        st.warning(
            "No simulation results available. "
            "Run python main.py to generate simulation results."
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

        submitted = float(
            results["submitted_fees"].sum()
        )

        collected = float(
            results["collected_fees"].sum()
        )

        col1, col2, col3, col4 = st.columns(4)

        with col1:
            metric_card(
                "Total Transactions",
                f"{total_transactions:,}",
                "All recorded simulation transactions",
                "#2563eb"
            )

        with col2:
            metric_card(
                "Successful Transactions",
                f"{successful:,}",
                "Transactions finalized successfully",
                "#16a34a"
            )

        with col3:
            metric_card(
                "Rejected Transactions",
                f"{rejected:,}",
                "Transactions rejected during verification",
                "#dc2626"
            )

        with col4:
            metric_card(
                "Fees Collected",
                f"PKR {collected:,.0f}",
                "Fees from finalized batches",
                "#7c3aed"
            )

        st.markdown("<br>", unsafe_allow_html=True)

        col1, col2, col3 = st.columns(3)

        with col1:
            metric_card(
                "Submitted Fees",
                f"PKR {submitted:,.0f}",
                "Total submitted across recorded runs",
                "#0891b2"
            )

        with col2:
            success_rate = (
                successful / total_transactions * 100
                if total_transactions else 0
            )

            metric_card(
                "Success Rate",
                f"{success_rate:.1f}%",
                "Successful / total transactions",
                "#16a34a"
            )

        with col3:
            metric_card(
                "Simulation Runs",
                f"{len(results):,}",
                "Number of recorded scenarios",
                "#d97706"
            )

        st.markdown("---")

        # Latest scenario performance

        section_title("⚡ Latest Scenario Performance")

        valid_rows = results[
            results["scenario"] == "Valid Batch"
        ]

        fraud_rows = results[
            results["scenario"] == "Fraud Batch"
        ]

        valid = (
            valid_rows.iloc[-1]
            if not valid_rows.empty else None
        )

        fraud = (
            fraud_rows.iloc[-1]
            if not fraud_rows.empty else None
        )

        col1, col2, col3, col4 = st.columns(4)

        with col1:

            if valid is not None:
                metric_card(
                    "Valid Batch Throughput",
                    f"{valid['throughput_tps']:,.2f} TPS",
                    "Latest valid simulation",
                    "#2563eb"
                )
            else:
                metric_card(
                    "Valid Batch Throughput",
                    "No data",
                    "Run a valid batch",
                    "#2563eb"
                )

        with col2:

            if valid is not None:
                metric_card(
                    "Valid Processing Time",
                    f"{valid['processing_time']:.5f} sec",
                    "Latest valid batch processing",
                    "#0891b2"
                )
            else:
                metric_card(
                    "Valid Processing Time",
                    "No data",
                    "Run a valid batch",
                    "#0891b2"
                )

        with col3:

            if fraud is not None:
                metric_card(
                    "Fraud Batch Status",
                    str(fraud["verification_result"]),
                    "Latest fraud/tampering test",
                    "#dc2626"
                )
            else:
                metric_card(
                    "Fraud Batch Status",
                    "No data",
                    "Run a fraud test",
                    "#dc2626"
                )

        with col4:

            if fraud is not None:
                metric_card(
                    "Fraud Batch Collected",
                    f"PKR {fraud['collected_fees']:,.0f}",
                    "Fees accepted from fraud batch",
                    "#7c3aed"
                )
            else:
                metric_card(
                    "Fraud Batch Collected",
                    "No data",
                    "Run a fraud test",
                    "#7c3aed"
                )

        st.markdown("---")

        # Recent history

        section_title("📋 Recent Simulation Records")

        st.dataframe(
            results.tail(10).iloc[::-1],
            use_container_width=True,
            hide_index=True
        )


# ============================================================
# PAGE 2: STUDENT TRANSACTIONS
# ============================================================

elif page == "Student Transactions":

    section_title("👨‍🎓 Student Fee Collection")

    if transactions.empty:

        st.warning("No student transaction data available.")

    else:

        total_fees = transactions["amount"].sum()

        col1, col2, col3 = st.columns(3)

        with col1:
            metric_card(
                "Total Students",
                f"{len(transactions)}",
                "Students in the transaction file",
                "#2563eb"
            )

        with col2:
            metric_card(
                "Total Fee Amount",
                f"PKR {total_fees:,.0f}",
                "Total uploaded fee amount",
                "#16a34a"
            )

        with col3:
            average_fee = (
                total_fees / len(transactions)
                if len(transactions) else 0
            )

            metric_card(
                "Average Student Fee",
                f"PKR {average_fee:,.0f}",
                "Average amount per student",
                "#7c3aed"
            )

        st.markdown("---")

        fee_chart = px.bar(
            transactions,
            x="student_name",
            y="amount",
            color="student_name",
            text="amount",
            title="Student-wise Fee Collection",
            labels={
                "student_name": "Student",
                "amount": "Fee Amount (PKR)"
            }
        )

        fee_chart.update_traces(
            texttemplate="PKR %{text:,.0f}",
            textposition="outside"
        )

        fee_chart.update_layout(
            showlegend=False,
            template="plotly_white"
        )

        st.plotly_chart(
            fee_chart,
            use_container_width=True
        )

        section_title("📋 Student Records")

        st.dataframe(
            transactions,
            use_container_width=True,
            hide_index=True
        )


# ============================================================
# PAGE 3: PERFORMANCE ANALYSIS
# ============================================================

elif page == "Performance Analysis":

    section_title("📈 CPSEF Performance Analysis")

    if results.empty:

        st.warning("Run simulations to display performance graphs.")

    else:

        # Transaction status

        status_data = results.groupby(
            "scenario", as_index=False
        )[
            [
                "successful_transactions",
                "rejected_transactions"
            ]
        ].sum()

        status_long = status_data.melt(
            id_vars="scenario",
            var_name="Transaction Status",
            value_name="Transactions"
        )

        status_chart = px.bar(
            status_long,
            x="scenario",
            y="Transactions",
            color="Transaction Status",
            barmode="group",
            text="Transactions",
            title="Successful vs Rejected Transactions"
        )

        status_chart.update_layout(template="plotly_white")

        st.plotly_chart(
            status_chart,
            use_container_width=True
        )

        # Throughput

        section_title("🚀 Throughput Comparison")

        throughput_chart = px.bar(
            results,
            x="scenario",
            y="throughput_tps",
            color="scenario",
            text="throughput_tps",
            title="Local Python Simulation Throughput",
            labels={
                "scenario": "Scenario",
                "throughput_tps": "Throughput (TPS)"
            }
        )

        throughput_chart.update_traces(
            texttemplate="%{text:.2f} TPS",
            textposition="outside"
        )

        throughput_chart.update_layout(
            template="plotly_white",
            showlegend=False
        )

        st.plotly_chart(
            throughput_chart,
            use_container_width=True
        )

        # Processing time

        section_title("⏱️ Processing Time Comparison")

        time_chart = px.bar(
            results,
            x="scenario",
            y="processing_time",
            color="scenario",
            text="processing_time",
            title="Batch Processing Time",
            labels={
                "scenario": "Scenario",
                "processing_time": "Seconds"
            }
        )

        time_chart.update_traces(
            texttemplate="%{text:.5f} sec",
            textposition="outside"
        )

        time_chart.update_layout(
            template="plotly_white",
            showlegend=False
        )

        st.plotly_chart(
            time_chart,
            use_container_width=True
        )

        # Fee comparison

        section_title("💰 Submitted vs Collected Fees")

        fee_data = results.groupby(
            "scenario", as_index=False
        )[
            ["submitted_fees", "collected_fees"]
        ].sum()

        fee_long = fee_data.melt(
            id_vars="scenario",
            var_name="Fee Type",
            value_name="Amount"
        )

        fee_chart = px.bar(
            fee_long,
            x="scenario",
            y="Amount",
            color="Fee Type",
            barmode="group",
            text="Amount",
            title="Submitted vs Collected Fees (PKR)"
        )

        fee_chart.update_layout(template="plotly_white")

        st.plotly_chart(
            fee_chart,
            use_container_width=True
        )


# ============================================================
# PAGE 4: SIMULATION HISTORY
# ============================================================

elif page == "Simulation History":

    section_title("📚 Complete Simulation History")

    if results.empty:

        st.warning("No simulation history available.")

    else:

        st.dataframe(
            results,
            use_container_width=True,
            hide_index=True
        )

        csv_data = results.to_csv(
            index=False
        ).encode("utf-8")

        st.download_button(
            label="⬇ Download Simulation Results CSV",
            data=csv_data,
            file_name="simulation_results.csv",
            mime="text/csv"
        )

        st.markdown("---")

        section_title("📊 Verification Summary")

        verification_counts = results[
            "verification_result"
        ].value_counts().reset_index()

        verification_counts.columns = [
            "Verification Result",
            "Count"
        ]

        verification_chart = px.pie(
            verification_counts,
            names="Verification Result",
            values="Count",
            hole=0.45,
            title="Batch Verification Results"
        )

        st.plotly_chart(
            verification_chart,
            use_container_width=True
        )


# ============================================================
# FOOTER
# ============================================================

st.markdown(
    """
    <div class="footer">
        <b>Student Fee Payment Optimistic Rollup</b><br>
        CPSEF Performance and Security Evaluation Dashboard<br>
        Educational Python Simulation — Not a Production Blockchain<br>
        TPS represents local Python simulation throughput.
    </div>
    """,
    unsafe_allow_html=True
)
