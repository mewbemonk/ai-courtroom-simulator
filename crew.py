from crewai import Crew,Process
from agents import case_analyst_agent,client_lawyer,opposition_lawyer,judge_agent
from tasks import case_analyst_agent_task,hunter_agent_task,client_lawyer_task,opposition_lawyer_task,judge_agent_task
from tools import search_tool



crew = Crew(
    tasks=[case_analyst_agent_task,hunter_agent_task,client_lawyer_task,opposition_lawyer_task,judge_agent_task],
    agents=[case_analyst_agent,client_lawyer,opposition_lawyer,judge_agent],
    verbose=False,
    memory=False,
    cache=False,
    max_rpm=5,
    process=Process.sequential
)

user_case = input("Enter your case: ")

precedent_data = search_tool(
    f"""
    Indian IPC BNS IT Act cyber crime
    Supreme Court India precedents
    {user_input}
    """
)

full_topic = f"""
Case Details:
{user_case}

Relevant Internet Legal Research:
{precedent_data}
"""

crew.kickoff(inputs={"topic":user_case})