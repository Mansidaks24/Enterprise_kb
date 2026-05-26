import streamlit as st
from streamlit_option_menu import option_menu
import plotly.graph_objects as go
import asyncio
import os

from app.core.query_pipeline import (
    run_enterprise_query_stream
)

from app.ingestion.doc_ingestion import ingest_file

from app.memory.memory_manager import (
    load_conversation_history
)


# =========================================================
# PAGE CONFIG
# =========================================================

st.set_page_config(
    page_title="Enterprise Knowledge Base",
    layout="wide",
    initial_sidebar_state="expanded"
)


# =========================================================
# CUSTOM CSS
# =========================================================

st.markdown("""
<style>

.stApp {
    background-color: #0f1117;
    color: #ffffff;
}

section[data-testid="stSidebar"] {
    background-color: #111827;
    border-right: 1px solid #1f2937;
}

.metric-card {
    background: rgba(17, 24, 39, 0.85);
    border: 1px solid rgba(139, 92, 246, 0.2);
    padding: 20px;
    border-radius: 18px;
    backdrop-filter: blur(10px);
    box-shadow: 0px 4px 30px rgba(0,0,0,0.3);
    margin-bottom: 15px;
}

.agent-card {
    background: #151924;
    padding: 15px;
    border-radius: 15px;
    margin-bottom: 15px;
    border-left: 4px solid #10b981;
}

.sql-box {
    background-color: #111827;
    padding: 15px;
    border-radius: 12px;
    border: 1px solid #374151;
    font-family: monospace;
    color: #22c55e;
    margin-bottom: 20px;
}

.main-title {
    font-size: 42px;
    font-weight: bold;
    color: white;
}

.subtitle {
    color: #9ca3af;
    font-size: 18px;
}

.stButton>button {
    background: linear-gradient(90deg, #7c3aed, #8b5cf6);
    color: white;
    border-radius: 10px;
    border: none;
    padding: 10px 20px;
    font-weight: bold;
}

.history-card {
    background: #151924;
    padding: 10px;
    border-radius: 10px;
    margin-bottom: 10px;
    border-left: 3px solid #7c3aed;
}

.good {
    color: #10b981;
    font-weight: bold;
}

.warning {
    color: #f59e0b;
    font-weight: bold;
}

.bad {
    color: #ef4444;
    font-weight: bold;
}

</style>
""", unsafe_allow_html=True)


# =========================================================
# SIDEBAR
# =========================================================

with st.sidebar:

    st.markdown("## 🚀 Enterprise KB")

    selected = option_menu(
        menu_title=None,
        options=[
            "AI Workspace",
            "Knowledge Ingestion",
            "System Monitoring",
            "Vector Explorer",
        ],
        icons=[
            "robot",
            "database-add",
            "activity",
            "search",
        ],
        default_index=0,
    )

    st.write("")
    st.markdown("## 🕘 Query History")

    history = load_conversation_history(
        "enterprise_user"
    )

    for item in reversed(history[-5:]):

        st.markdown(f"""
        <div class="history-card">
            <b>{item['query']}</b>
        </div>
        """, unsafe_allow_html=True)


# =========================================================
# HEADER
# =========================================================

st.markdown(
    '<div class="main-title">Enterprise Knowledge Base</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">AI-Powered Multi-Agent Enterprise System</div>',
    unsafe_allow_html=True
)

st.write("")


# =========================================================
# AI WORKSPACE
# =========================================================

if selected == "AI Workspace":

    col1, col2, col3, col4 = st.columns(4)

    metrics = [
        ("🤖 Agents Online", "4 / 4"),
        ("📚 Vector Chunks", "1,248"),
        ("🗄 SQL Tables", "12"),
        ("⚡ Avg Latency", "216 ms"),
    ]

    for col, (title, value) in zip(
        [col1, col2, col3, col4],
        metrics
    ):

        with col:
            st.markdown(f"""
            <div class="metric-card">
                <h3>{title}</h3>
                <h1>{value}</h1>
            </div>
            """, unsafe_allow_html=True)

    st.write("")
    st.write("")

    query = st.text_input(
        "Ask enterprise questions",
        placeholder="What is the average salary in the AI department?"
    )

    submit = st.button("Run Enterprise Query")

    if submit and query:

        left, right = st.columns([1.3, 1])

        workflow_placeholder = left.empty()

        sql_placeholder = right.empty()

        validation_placeholder = right.empty()

        metrics_placeholder = right.empty()

        response_placeholder = right.empty()

        async def process_stream():

            async for result in run_enterprise_query_stream(query):

                # =========================================
                # WORKFLOW
                # =========================================

                workflow_html = ""

                for step in result["workflow"]:

                    workflow_html += f"""
                    <div class="agent-card">
                        <h4>⚡ {step['agent']}</h4>
                        <p>{step['content']}</p>
                    </div>
                    """

                workflow_placeholder.markdown(
                    f"""
                    ## 🧠 Live Agent Workflow
                    {workflow_html}
                    """,
                    unsafe_allow_html=True
                )

                # =========================================
                # SQL
                # =========================================

                if result["generated_sql"]:

                    sql_placeholder.markdown(f"""
                    ## 🧾 Generated SQL

                    <div class="sql-box">
                    {result["generated_sql"]}
                    </div>
                    """, unsafe_allow_html=True)

                # =========================================
                # VALIDATION
                # =========================================

                validation = result["validation"]

                confidence = validation["confidence_score"]

                hallucination = validation["hallucination_risk"]

                status = validation["status"]

                if confidence >= 85:
                    status_class = "good"

                elif confidence >= 70:
                    status_class = "warning"

                else:
                    status_class = "bad"

                validation_placeholder.markdown(f"""
                ## 🛡 Response Validation

                <div class="metric-card">

                <h3>Confidence Score</h3>
                <h1>{confidence}%</h1>

                <h3>Hallucination Risk</h3>
                <h1>{hallucination}%</h1>

                <h3>Status</h3>
                <h2 class="{status_class}">
                {status}
                </h2>

                </div>
                """, unsafe_allow_html=True)

                # =========================================
                # OBSERVABILITY METRICS
                # =========================================

                metrics = result["metrics"]

                metrics_html = ""

                for agent_metric in metrics["agent_metrics"]:

                    metrics_html += f"""
                    <div class="metric-card">
                        <h4>{agent_metric['agent']}</h4>
                        <p>Latency: {agent_metric['latency']} ms</p>
                        <p>Tokens: {agent_metric['tokens']}</p>
                    </div>
                    """

                metrics_placeholder.markdown(f"""
                ## 📈 AI Observability

                {metrics_html}

                <div class="metric-card">
                    <h3>Total Latency</h3>
                    <h1>{metrics['total_latency']} ms</h1>

                    <h3>Total Tokens</h3>
                    <h1>{metrics['total_tokens']}</h1>

                    <h3>Retrieval Accuracy</h3>
                    <h1>{metrics['retrieval_accuracy']}%</h1>
                </div>
                """, unsafe_allow_html=True)

                # =========================================
                # FINAL RESPONSE
                # =========================================

                response_placeholder.markdown(f"""
                ## ✅ Enterprise Response

                <div class="metric-card">
                {result["final_response"]}
                </div>
                """, unsafe_allow_html=True)

        asyncio.run(process_stream())


# =========================================================
# KNOWLEDGE INGESTION
# =========================================================

elif selected == "Knowledge Ingestion":

    st.markdown("## 📂 Enterprise Knowledge Ingestion")

    uploaded_file = st.file_uploader(
        "Upload enterprise files",
        type=["csv", "txt", "pdf"]
    )

    if uploaded_file is not None:

        save_path = os.path.join(
            "temp",
            uploaded_file.name
        )

        os.makedirs("temp", exist_ok=True)

        with open(save_path, "wb") as f:
            f.write(uploaded_file.getbuffer())

        st.success(f"Uploaded: {uploaded_file.name}")

        if st.button("Ingest File"):

            with st.spinner("Processing enterprise document..."):

                result = ingest_file(save_path)

            st.success(result)


# =========================================================
# SYSTEM MONITORING
# =========================================================

elif selected == "System Monitoring":

    st.markdown("## 📈 System Monitoring")

    fig = go.Figure()

    fig.add_trace(go.Scatter(
        y=[210, 220, 205, 190, 215, 200, 216],
        mode='lines+markers',
        name='Latency'
    ))

    fig.update_layout(
        template="plotly_dark",
        height=400,
        paper_bgcolor="#0f1117",
        plot_bgcolor="#0f1117",
    )

    st.plotly_chart(fig, use_container_width=True)


# =========================================================
# VECTOR EXPLORER
# =========================================================

elif selected == "Vector Explorer":

    st.markdown("## 🔍 Vector Database Explorer")

    st.markdown("""
    <div class="metric-card">
        <h3>Indexed Sources</h3>
        <ul>
            <li>healthcare.txt</li>
            <li>vaccine_data.txt</li>
            <li>ai_guidelines.txt</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)