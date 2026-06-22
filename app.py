import streamlit as st
import pandas as pd
import plotly.express as px
from agents.chat_agent import ask_treasury
from sui_tools.balances import get_balances
from utils.portfolio_analyzer import analyze_portfolio_structure
from memory.report_store import save_report, load_reports
from yield_pkg.opportunities import get_yield_opportunities
from utils.rebalancer import generate_rebalance_plan
from agents.analyst_agent import analyze_wallet

# -------------------------
# Page Config
# -------------------------
st.set_page_config(page_title="TreasuryOS")
# -------------------------
# Session State
# -------------------------
if "messages" not in st.session_state:
    st.session_state.messages = []

# -------------------------
# Header
# -------------------------
st.title("TreasuryOS")
st.caption("AI Financial Copilot for Sui")

# -------------------------
# Wallet Input
# -------------------------
wallet_address = st.text_input(
    "Sui Wallet Address"
)

balances = []
portfolio = ""
analysis = None
rebalance_plan = []

agent_analysis = {}
# -------------------------
# Load Wallet Data
# -------------------------
if wallet_address:

    balances = get_balances(wallet_address)

    if balances:

        yield_data = get_yield_opportunities(balances)

        analysis = analyze_portfolio_structure(balances)

        agent_analysis = analyze_wallet(
            analysis["allocation"]
        )

        rebalance_plan = generate_rebalance_plan(
            analysis["allocation"], agent_analysis, yield_data
        )

        portfolio = "Portfolio Summary\n\n"

        top_holdings = [
            coin
            for coin in sorted(
                analysis["allocation"],
                key=lambda x: x["allocation"],
                reverse=True
            )
            if coin["allocation"] >= 1
        ]

        for coin in top_holdings:

            portfolio += (
                f"{coin['amount']} "
                f"{coin['value']} "
                f"({coin['allocation']}%)\n"
            )

        portfolio += (
            f"\nLargest Position: "
            f"{analysis['largest_position']}"
        )

        portfolio += (
            f"\nDiversification: "
            f"{analysis['diversification']}"
        )

        portfolio += (
            f"\nRisk Score: "
            f"{analysis['risk']}"
        )

# -------------------------
# Report History
# -------------------------
history = []

if wallet_address:
    history = load_reports(wallet_address)

previous_report = ""

if len(history) >= 2:
    previous_report = history[-2]["report"]

# -------------------------
# Sidebar
# -------------------------
with st.sidebar:
    if balances:
        total_usd = round(
            sum(
                coin["value"]
                for coin in balances
            ),
            2
        )

        st.metric(
            "Portfolio Value",
            f"${total_usd}"
        )

        st.divider()

    st.header("Portfolio")

    top_balances = balances[:10]

    for coin in top_balances:
        st.metric(
            coin["symbol"],
            f"${coin['value']:.2f}"
        )

    if analysis:

        st.divider()

        st.subheader("Overview")

        st.write(
            "Largest Position:",
            analysis["largest_position"]
        )

        st.write(
            "Diversification:",
            analysis["diversification"]
        )

        st.write(
            "Risk:",
            analysis["risk"]
        )

        st.write(
            "Stablecoin %",
            f"{agent_analysis['stablecoin_pct']}%"
        )

        st.write(
            "Dry Powder",
            "Yes" if agent_analysis["dry_powder"]
            else "No"
        )

        if agent_analysis["concentration_warning"]:
            st.warning(
                "Portfolio concentration detected."
            )

    st.divider()

    st.subheader("History")

    st.write(
        f"{len(history)} reports saved"
    )

    if history:

        with st.expander(
                "View Recent Reports"
        ):

            for item in reversed(history[-5:]):

                st.caption(
                    item["timestamp"]
                )

                st.markdown(
                    item["report"]
                )

                st.divider()

    if st.button(
            "Clear Conversation"
    ):

        st.session_state.messages = []

        st.rerun()

# -------------------------
# Welcome Message
# -------------------------
if len(st.session_state.messages) == 0:

    st.info(
        """
👋 Welcome to TreasuryOS

Try asking:

• Am I too exposed to SUI?
• How can I earn yield?
• Should I rebalance?
• What's my biggest risk?
"""
    )

# -------------------------
# Portfolio
# -------------------------
st.markdown("### Portfolio")

if portfolio:

    st.code(portfolio)

else:

    st.info(
        "Enter a Sui wallet address to begin."
    )

st.subheader("Yield Opportunities")




if len(yield_data) > 0:

    df = pd.DataFrame(yield_data)

    st.dataframe(
        df,
        width="stretch"
    )

else:

    st.warning("No yield opportunities found.")

# st.dataframe(
#     yield_data,
#     width="stretch"
# )

# -------------------------
# Allocation Chart
# -------------------------
if analysis:

    chart_data = sorted(
        analysis["allocation"],
        key=lambda x: x["allocation"],
        reverse=True
    )

    # remove tiny positions
    chart_data = [
        coin
        for coin in chart_data
        if coin["allocation"] >= 1
    ]

    if chart_data:

        st.subheader(
            "Portfolio Allocation"
        )

        fig = px.pie(
            values=[
                coin["allocation"]
                for coin in chart_data
            ],
            names=[
                coin["symbol"]
                for coin in chart_data
            ],
            title="Allocation by Value (%)"
        )

        st.plotly_chart(
            fig,
            width="stretch"
        )

st.subheader("Suggested Rebalance")

if rebalance_plan:

    rebalance_df = pd.DataFrame(
        rebalance_plan
    )

    st.dataframe(
        rebalance_df,
        width="stretch"
    )

else:

    st.success(
        "Portfolio allocations look healthy."
    )

# -------------------------
# Quick Questions
# -------------------------
st.subheader(
    "Quick Questions"
)

col1, col2 = st.columns(2)

with col1:
    risk_btn = st.button(
        "Analyze Risk"
    )

with col2:
    yield_btn = st.button(
        "Earn Yield"
    )

col3, col4 = st.columns(2)

with col3:
    div_btn = st.button(
        "Am I Diversified?"
    )

with col4:
    rebalance_btn = st.button(
        "Should I Rebalance?"
    )

compare_btn = st.button(
    "Compare With Previous Report"
)

# -------------------------
# Determine Question
# -------------------------
question = None

if risk_btn:
    question = (
        "Analyze my portfolio risk."
    )

elif yield_btn:
    question = (
        "How can I earn yield?"
    )

elif div_btn:
    question = (
        "Am I diversified?"
    )

elif rebalance_btn:
    question = (
        "Should I rebalance?"
    )

elif compare_btn:
    question = (
        "Compare my current portfolio "
        "with the previous report and "
        "explain what changed."
    )

# -------------------------
# Chat Input
# -------------------------
user_input = st.chat_input(
    "Ask TreasuryOS about your portfolio..."
)

if user_input:
    question = user_input

# -------------------------
# Chat History
# -------------------------
for msg in st.session_state.messages:

    with st.chat_message(
            msg["role"]):
        st.markdown(
            msg["content"]
        )

# -------------------------
# Handle Question
# -------------------------
if question:

    st.session_state.messages.append(
        {
            "role": "user",
            "content": question
        }
    )

    with st.chat_message(
            "user"):

        st.markdown(question)

    with st.spinner("TreasuryOS is thinking..."):

        answer = ask_treasury(
            portfolio,
            question,
            st.session_state.messages,
            previous_report,
            balances,
            yield_data,
            rebalance_plan
        )

    if wallet_address:

        save_report(
            wallet_address,
            answer
        )

    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": answer
        }
    )

    with st.chat_message(
            "assistant"):

        st.markdown(answer)

