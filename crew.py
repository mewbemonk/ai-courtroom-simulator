from crewai import Crew,Process
from agents import case_analyst_agent,hunter_agent,client_lawyer,opposition_lawyer,judge_agent
from tasks import case_analyst_agent_task,hunter_agent_task,client_lawyer_task,opposition_lawyer_task,judge_agent_task




crew = Crew(
    tasks=[case_analyst_agent_task,hunter_agent_task,client_lawyer_task,opposition_lawyer_task,judge_agent_task],
    agents=[case_analyst_agent,hunter_agent,client_lawyer,opposition_lawyer,judge_agent],
    verbose=True,
    memory=True,
    cache=False,
    process=Process.sequential
)

user_case = input("Enter your case: ")
crew.kickoff(inputs={"topic":user_case})