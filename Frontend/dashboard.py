# =========================================================
# ENTERPRISE KNOWLEDGE BASE DASHBOARD
# FRONTEND LAYER (UI ONLY)
# =========================================================
import streamlit as st
from streamlit_option_menu import option_menu
import plotly.graph_objects as go
import pandas as pd
import os

from api_client import (
    run_query,
    run_benchmarks,
    get_history,
)




# =========================================================
# PAGE CONFIG
# =========================================================

st.set_page_config(
    page_title="Enterprise Knowledge Base",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="expanded"
)

# =========================================================
# PROFESSIONAL DARK THEME
# =========================================================

st.markdown("""
<style>

/* =====================================================
GLOBAL
===================================================== */

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background: linear-gradient(
        135deg,
        #0B1120 0%,
        #111827 50%,
        #0F172A 100%
    );
    color: #F9FAFB;
}

/* =====================================================
SIDEBAR
===================================================== */

section[data-testid="stSidebar"] {

    background: linear-gradient(
        180deg,
        #111827 0%,
        #0F172A 100%
    );

    border-right: 1px solid #374151;
}

/* =====================================================
HEADINGS
===================================================== */

.main-title {

    font-size: 52px;
    font-weight: 800;
    color: #FFFFFF;
    margin-bottom: 10px;
}

.subtitle {

    font-size: 18px;
    color: #D1D5DB;
    margin-bottom: 30px;
}

/* =====================================================
CARDS
===================================================== */

.metric-card {

    background: rgba(17, 24, 39, 0.92);

    border: 1px solid rgba(139, 92, 246, 0.18);

    border-radius: 20px;

    padding: 24px;

    margin-bottom: 20px;

    box-shadow:
        0 10px 30px rgba(0,0,0,0.35);

    backdrop-filter: blur(12px);

    transition: 0.3s ease;
}

.metric-card:hover {

    transform: translateY(-3px);

    border: 1px solid rgba(139, 92, 246, 0.4);
}

.metric-card h1 {

    color: #FFFFFF;
    font-size: 36px;
    font-weight: 700;
}

.metric-card h3 {

    color: #CBD5E1;
    font-size: 18px;
}

.metric-card p {

    color: #E5E7EB;
    font-size: 15px;
}

/* =====================================================
WORKFLOW CARDS
===================================================== */

.agent-card {

    background: rgba(15, 23, 42, 0.95);

    border-left: 5px solid #8B5CF6;

    border-radius: 18px;

    padding: 18px;

    margin-bottom: 18px;

    box-shadow:
        0 6px 20px rgba(0,0,0,0.25);
}

.agent-card h4 {

    color: #F8FAFC;
    font-size: 20px;
}

.agent-card p {

    color: #E2E8F0;
    font-size: 15px;
}

/* =====================================================
SQL BOX
===================================================== */

.sql-box {

    background: #020617;

    border: 1px solid #22C55E;

    border-radius: 16px;

    padding: 18px;

    color: #4ADE80;

    font-family: monospace;

    font-size: 15px;

    overflow-x: auto;
}

/* =====================================================
BUTTONS
===================================================== */

.stButton > button {

    width: 100%;

    background: linear-gradient(
        90deg,
        #7C3AED,
        #8B5CF6
    );

    color: white;

    border-radius: 12px;

    border: none;

    padding: 14px;

    font-weight: 700;

    font-size: 15px;

    transition: 0.3s ease;
}

.stButton > button:hover {

    transform: scale(1.02);

    background: linear-gradient(
        90deg,
        #6D28D9,
        #7C3AED
    );
}

/* =====================================================
INPUTS
===================================================== */

.stTextInput input {

    background-color: #111827;

    color: #FFFFFF;

    border: 1px solid #374151;

    border-radius: 12px;

    padding: 12px;
}

/* =====================================================
HISTORY
===================================================== */

.history-card {

    background: rgba(17, 24, 39, 0.95);

    border-left: 4px solid #8B5CF6;

    padding: 12px;

    border-radius: 12px;

    margin-bottom: 12px;

    color: #F9FAFB;
}

/* =====================================================
STATUS COLORS
===================================================== */

.good {
    color: #22C55E;
    font-weight: bold;
}

.warning {
    color: #F59E0B;
    font-weight: bold;
}

.bad {
    color: #EF4444;
    font-weight: bold;
}

/* =====================================================
SECTION HEADINGS
===================================================== */

h2, h3 {

    color: #F8FAFC !important;
}

/* =====================================================
TABLES
===================================================== */

table {

    color: white !important;
}

</style>
""", unsafe_allow_html=True)

# =========================================================
# SIDEBAR
# =========================================================

with st.sidebar:

    st.markdown("""
    # 🚀 Enterprise KB
    ### Multi-Agent AI Platform
    """)

    selected = option_menu(
        menu_title=None,

        options=[
            "AI Workspace",
            "Agent Benchmarking",
            "System Monitoring",
            "Knowledge Ingestion",
            "Vector Explorer",
        ],

        icons=[
            "cpu",
            "bar-chart",
            "activity",
            "database-add",
            "search",
        ],

        default_index=0,
    )

    st.write("")

    st.markdown("## 🕘 Query History")

    history = get_history()

    if history:

        for item in reversed(history[-5:]):

            st.markdown(f"""
            <div class="history-card">
                {item.get('query', '')}
            </div>
            """, unsafe_allow_html=True)

# =========================================================
# HEADER
# =========================================================

st.markdown(
    """
    <div class="main-title">
        Enterprise Knowledge Base
    </div>
    """,
    unsafe_allow_html=True
)

st.markdown(
    """
    <div class="subtitle">
        AI-Powered Multi-Agent Enterprise Intelligence Platform
    </div>
    """,
    unsafe_allow_html=True
)

# =========================================================
# AI WORKSPACE
# =========================================================

if selected == "AI Workspace":

    col1, col2, col3, col4 = st.columns(4)

    cards = [

        ("🤖 Active Agents", "6"),

        ("📚 Vector Chunks", "1,248"),

        ("🗄 Enterprise Tables", "12"),

        ("⚡ Monitoring", "ACTIVE"),
    ]

    for col, (title, value) in zip(
        [col1, col2, col3, col4],
        cards
    ):

        with col:

            st.markdown(f"""
            <div class="metric-card">

                <h3>{title}</h3>

                <h1>{value}</h1>

            </div>
            """, unsafe_allow_html=True)

    st.write("")

    query = st.text_input(
        "Ask Enterprise Questions",
        placeholder="Example: What is the average salary in the AI department?"
    )

    submit = st.button(
        "🚀 Run Enterprise Query"
    )

    if submit and query:

        with st.spinner(
            "Running multi-agent enterprise workflow..."
        ):

            result = run_query(query)

        # =====================================================
        # WORKFLOW
        # =====================================================

        workflow_html = ""

        for step in result.get(
            "workflow",
            []
        ):

            workflow_html += f"""
            <div class="agent-card">

                <h4>
                ⚡ {step.get('agent', 'Unknown')}
                </h4>

                <p>
                {step.get('content', '')}
                </p>

                <p>
                <b>Latency:</b>
                {step.get('latency', 0)} ms
                </p>

                <p>
                <b>Tokens:</b>
                {step.get('tokens', 0)}
                </p>

            </div>
            """

        left, right = st.columns([1.4, 1])

        with left:

            st.markdown(f"""
            ## 🧠 Live Agent Workflow

            {workflow_html}
            """, unsafe_allow_html=True)

        with right:

            # =================================================
            # SQL
            # =================================================

            if result.get("generated_sql"):

                st.markdown(f"""
                ## 🧾 Generated SQL

                <div class="sql-box">
                {result.get("generated_sql")}
                </div>
                """, unsafe_allow_html=True)

            # =================================================
            # VALIDATION
            # =================================================

            validation = result.get(
                "validation",
                {}
            )

            confidence = validation.get(
                "confidence_score",
                0
            )

            if confidence >= 85:

                status_class = "good"

            elif confidence >= 70:

                status_class = "warning"

            else:

                status_class = "bad"

            st.markdown(f"""
            ## 🛡 Validation

            <div class="metric-card">

                <h3>Confidence Score</h3>

                <h1>
                {confidence}%
                </h1>

                <h3>Status</h3>

                <h2 class="{status_class}">
                {validation.get('status', 'UNKNOWN')}
                </h2>

            </div>
            """, unsafe_allow_html=True)

            # =================================================
            # CONSENSUS
            # =================================================

            consensus = result.get(
                "consensus",
                {}
            )

            st.markdown(f"""
            ## ⚖ Debate Consensus

            <div class="metric-card">

                <h3>Consensus Confidence</h3>

                <h1>
                {consensus.get('consensus_confidence', 0)}%
                </h1>

                <h3>Agreement Score</h3>

                <h1>
                {consensus.get('agreement_score', 0)}
                </h1>

            </div>
            """, unsafe_allow_html=True)

        # =====================================================
        # OBSERVABILITY
        # =====================================================

        metrics = result.get(
            "metrics",
            {}
        )

        st.markdown("## 📈 AI Observability")

        observability_cols = st.columns(3)

        with observability_cols[0]:

            st.markdown(f"""
            <div class="metric-card">

                <h3>Total Latency</h3>

                <h1>
                {metrics.get('total_latency_ms', 0)} ms
                </h1>

            </div>
            """, unsafe_allow_html=True)

        with observability_cols[1]:

            st.markdown(f"""
            <div class="metric-card">

                <h3>Total Tokens</h3>

                <h1>
                {metrics.get('total_tokens', 0)}
                </h1>

            </div>
            """, unsafe_allow_html=True)

        with observability_cols[2]:

            st.markdown(f"""
            <div class="metric-card">

                <h3>Success Rate</h3>

                <h1>
                {metrics.get('success_rate', 0)}%
                </h1>

            </div>
            """, unsafe_allow_html=True)

        # =====================================================
        # COST TRACKING
        # =====================================================

        cost_report = result.get(
            "cost_report",
            {}
        )

        st.markdown("## 💰 Cost Analytics")

        st.markdown(f"""
        <div class="metric-card">

            <h3>Total Query Cost</h3>

            <h1>
            ${cost_report.get('total_cost', 0)}
            </h1>

            <h3>Most Expensive Agent</h3>

            <h1>
            {cost_report.get('most_expensive_agent', 'N/A')}
            </h1>

        </div>
        """, unsafe_allow_html=True)

        # =====================================================
        # FINAL RESPONSE
        # =====================================================

        st.markdown(f"""
        ## ✅ Final Enterprise Response

        <div class="metric-card">

        {result.get('final_response', '')}

        </div>
        """, unsafe_allow_html=True)

# =========================================================
# AGENT BENCHMARKING
# =========================================================

elif selected == "Agent Benchmarking":

    st.markdown(
        "## 🧪 Enterprise Benchmarking"
    )

    st.markdown("""
    <div class="metric-card">

    Benchmarking evaluates:

    • Retrieval Accuracy  
    • Agent Reliability  
    • Workflow Stability  
    • Query Latency  
    • Debate Consensus  
    • Enterprise AI Performance  

    </div>
    """, unsafe_allow_html=True)

    if st.button(
        "🚀 Run Benchmarks"
    ):

        with st.spinner(
            "Running benchmark suite..."
        ):

            benchmark_data = run_benchmarks()

        summary = benchmark_data.get(
            "summary",
            {}
        )

        reports = benchmark_data.get(
            "reports",
            []
        )

        col1, col2, col3 = st.columns(3)

        with col1:

            st.metric(
                "🎯 Avg Accuracy",
                f"{summary.get('avg_accuracy', 0)}%"
            )

        with col2:

            st.metric(
                "⚡ Avg Latency",
                f"{summary.get('avg_latency', 0)} ms"
            )

        with col3:

            st.metric(
                "✅ Success Rate",
                f"{summary.get('success_rate', 0)}%"
            )

        if reports:

            st.write("")

            st.markdown(
                "## 📋 Benchmark Reports"
            )

            df = pd.DataFrame(reports)

            st.dataframe(
                df,
                use_container_width=True
            )

# =========================================================
# SYSTEM MONITORING
# =========================================================

elif selected == "System Monitoring":

    st.markdown(
        "## 📈 System Monitoring"
    )

    fig = go.Figure()

    fig.add_trace(go.Scatter(

        y=[210, 220, 205, 190, 215, 200, 216],

        mode='lines+markers',

        name='Latency'
    ))

    fig.update_layout(

        template="plotly_dark",

        height=450,

        paper_bgcolor="#0B1120",

        plot_bgcolor="#0B1120",
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

# =========================================================
# KNOWLEDGE INGESTION
# =========================================================

elif selected == "Knowledge Ingestion":

    st.markdown(
        "## 📂 Enterprise Knowledge Ingestion"
    )

    uploaded_file = st.file_uploader(
        "Upload enterprise files",
        type=["csv", "txt", "pdf"]
    )

    if uploaded_file:

        st.success(
            f"Uploaded: {uploaded_file.name}"
        )

        st.info(
            "Backend ingestion API integration can now be connected here."
        )

# =========================================================
# VECTOR EXPLORER
# =========================================================

elif selected == "Vector Explorer":

    st.markdown(
        "## 🔍 Vector Database Explorer"
    )

    st.markdown("""
    <div class="metric-card">

        <h3>Indexed Enterprise Sources</h3>

        <ul>
            <li>company_data.csv</li>
            <li>healthcare.txt</li>
            <li>enterprise_ai_policy.txt</li>
            <li>financial_reports.pdf</li>
        </ul>

    </div>
    """, unsafe_allow_html=True)