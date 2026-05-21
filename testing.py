import streamlit as st
from crewai import Crew

from agents import (
    case_analyst_agent,
    hunter_agent,
    client_lawyer,
    opposition_lawyer,
    judge_agent
)

from tasks import (
    case_analyst_agent_task,
    hunter_agent_task,
    client_lawyer_task,
    opposition_lawyer_task,
    judge_agent_task
)


# =========================
# PAGE CONFIG
# =========================

st.set_page_config(
    page_title="VerdictCrew AI Courtroom Simulator",
    page_icon="⚖️",
    layout="wide"
)


# =========================
# CUSTOM CSS
# =========================

st.markdown(
    """
    <style>

    .main {
        background-color: #0f172a;
    }

    .title {
        font-size: 45px;
        font-weight: bold;
        color: white;
        text-align: center;
        margin-bottom: 10px;
    }

    .subtitle {
        font-size: 18px;
        color: #cbd5e1;
        text-align: center;
        margin-bottom: 30px;
    }

    .report-box {
        background-color: #111827;
        padding: 20px;
        border-radius: 15px;
        border: 1px solid #374151;
        color: white;
        margin-top: 20px;
    }

    </style>
    """,
    unsafe_allow_html=True
)


# =========================
# HEADER
# =========================

st.markdown(
    '<div class="title">⚖️ AI_COURTROOM_SIMULATOR</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">AI Multi-Agent Courtroom Simulator & Legal Strategy Advisor</div>',
    unsafe_allow_html=True
)


# =========================
# SIDEBAR
# =========================

with st.sidebar:

    st.title("⚙️ Settings")

    st.markdown("### 👨‍⚖️ Active Agents")

    st.markdown("✅ Case Analyst")
    st.markdown("✅ Legal Hunter")
    st.markdown("✅ Defense Lawyer")
    st.markdown("✅ Opposition Lawyer")
    st.markdown("✅ Judge Agent")

    st.markdown("---")

    if st.button("🗑️ Clear Conversation"):

        st.session_state.messages = []
        st.session_state.full_case = ""

        st.rerun()


# =========================
# SESSION STATE
# =========================

if "messages" not in st.session_state:
    st.session_state.messages = []

if "full_case" not in st.session_state:
    st.session_state.full_case = ""


# =========================
# DISPLAY CHAT
# =========================

for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.markdown(message["content"])


# =========================
# CHAT INPUT
# =========================

user_input = st.chat_input(
    "Describe your case, evidence, FIR details, or add more information..."
)


# =========================
# HANDLE USER INPUT
# =========================

if user_input:

    # Store user message
    st.session_state.messages.append(
        {
            "role": "user",
            "content": user_input
        }
    )

    # Display user message
    with st.chat_message("user"):
        st.markdown(user_input)

    # Append to master case context
    st.session_state.full_case += f"\n{user_input}"



    # =========================
    # RUN CREW
    # =========================

    with st.chat_message("assistant"):

        with st.spinner("⚖️ AI courtroom simulation running..."):

            try:

                crew = Crew(

                    tasks=[
                        case_analyst_agent_task,
                        hunter_agent_task,
                        client_lawyer_task,
                        opposition_lawyer_task,
                        judge_agent_task
                    ],

                    agents=[
                        case_analyst_agent,
                        hunter_agent,
                        client_lawyer,
                        opposition_lawyer,
                        judge_agent
                    ],

                    verbose=True,
                    memory=True,
                    cache=True
                )


                result = crew.kickoff(
                    inputs={
                        "topic": st.session_state.full_case
                    }
                )


                result_text = str(result)


                st.markdown(
                    f"""
                    <div class="report-box">
                    {result_text}
                    </div>
                    """,
                    unsafe_allow_html=True
                )


                # Save assistant response
                st.session_state.messages.append(
                    {
                        "role": "assistant",
                        "content": result_text
                    }
                )


            except Exception as e:

                error_msg = f"❌ Error: {str(e)}"

                st.error(error_msg)

                st.session_state.messages.append(
                    {
                        "role": "assistant",
                        "content": error_msg
                    }
                )


# =========================
# FOOTER
# =========================

st.markdown("---")

st.markdown(
    """
    <center>
        <p style='color:gray;'>
            AI_COURTROOM_SIMULATOR • AI Courtroom Simulation System • Built with CrewAI + Streamlit
        </p>
    </center>
    """,
    unsafe_allow_html=True
)