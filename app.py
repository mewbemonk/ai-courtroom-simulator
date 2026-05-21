import os
os.environ["LITELLM_DISABLE_MESSAGE_CACHE"] = "True"

import streamlit as st
from crewai import Crew, Process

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
    page_title="AI Courtroom Simulator",
    page_icon="⚖️",
    layout="wide"
)


# =========================
# HEADER
# =========================

st.title("⚖️ AI Courtroom Simulator")
st.write(
    "Multi-Agent Legal Simulation System using CrewAI 🚀"
)


# =========================
# SIDEBAR
# =========================

with st.sidebar:

    st.header("👨‍⚖️ Active Agents")

    st.success("✅ Case Analyst")
    st.success("✅ Legal Hunter")
    st.success("✅ Defense Lawyer")
    st.success("✅ Opposition Lawyer")
    st.success("✅ Judge")

    st.divider()

    st.info(
        """
        This AI system:
        - Analyzes legal cases
        - Finds precedents
        - Builds defense strategy
        - Creates opposition arguments
        - Gives judicial opinion
        """
    )


# =========================
# INPUT
# =========================

case_input = st.text_area(
    "📝 Enter Complete Case Details",
    height=250,
    placeholder="""
Example:

FIR filed under IPC 420.
Accused allegedly took ₹5 lakh and failed to deliver promised services.
Complainant claims fraud and cheating.
Incident happened in Pune in 2023.
"""
)


# =========================
# BUTTON
# =========================

if st.button("⚖️ Start Courtroom Simulation"):

    if case_input:

        with st.status(
            "⚖️ AI Courtroom Simulation Running...",
            expanded=True
        ) as status:

            st.write("📂 Case Analyst is examining facts...")
            st.write("🔍 Legal Hunter is researching precedents...")
            st.write("🛡️ Defense Lawyer is building arguments...")
            st.write("⚔️ Opposition Lawyer is preparing counter arguments...")
            st.write("👨‍⚖️ Judge is evaluating both sides...")

            try:

                # =========================
                # CREW SETUP
                # =========================

                crew = Crew(

                    agents=[
                        case_analyst_agent,
                        hunter_agent,
                        client_lawyer,
                        opposition_lawyer,
                        judge_agent
                    ],

                    tasks=[
                        case_analyst_agent_task,
                        hunter_agent_task,
                        client_lawyer_task,
                        opposition_lawyer_task,
                        judge_agent_task
                    ],

                    verbose=True,
                    memory=False,
                    cache=False,
                    process=Process.sequential
                )


                # =========================
                # RUN CREW
                # =========================

                result = crew.kickoff(
                    inputs={
                        "topic": case_input
                    }
                )

                result_text = str(result)

                status.update(
                    label="✅ Simulation Completed!",
                    state="complete"
                )

                # =========================
                # OUTPUT
                # =========================

                st.success("Courtroom Simulation Completed 🎉")

                st.markdown("## 📄 Final Legal Report")

                st.markdown(result_text)

                # Raw Output
                with st.expander("🔍 Show Raw Output"):

                    st.write(result_text)

            except Exception as e:

                st.error(f"❌ Error: {str(e)}")

    else:

        st.warning("⚠️ Please enter case details.")