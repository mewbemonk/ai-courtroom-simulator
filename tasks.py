from crewai import Task
from agents import case_analyst_agent,hunter_agent,client_lawyer,opposition_lawyer,judge_agent
from tools import search_tool



case_analyst_agent_task = Task(
    description=
    '''
    Case Details:
{topic} 
    you are a case analyst task which deeply analyse the complete case and identify what happened, when happened, where happened, who are involved, important evidences, missing evidences and possible legal sections. you have to organize everything in proper sequential and professional format without assumptions

Your responsibilities:
- Identify what happened in the case
- Extract timeline of events
- Identify involved parties
- Detect possible legal issues and IPC sections
- Highlight important evidence or missing evidence
- Organize all information in chronological order
- Remove unnecessary or emotional statements
- Create a structured factual case summary

Focus only on factual legal analysis.
Do not generate judgments, arguments, or assumptions.
''',
    expected_output='''
it gives complete structured case analysis report including case summary, parties involved, timeline of events, important evidences, missing evidences, possible legal sections and key legal observations in professional format

    A professionally structured legal case analysis report containing:

1. Case Summary
2. Parties Involved
3. Timeline of Events
4. Key Allegations
5. Possible Applicable Legal Sections
6. Important Evidence Mentioned
7. Missing Evidence or Information
8. Legal Observations
9. Chronological Sequence of Events

The output must be clear, structured, concise, and professionally formatted.
''',
    agent=case_analyst_agent,
    tools=[]

)


hunter_agent_task = Task(
    description=
    
    '''
    Case Details:
{topic}
you are a hunter task which research and identify previous similar court cases, judicial precedents, relevant ipc/crpc sections and verdicts related to obtained case context. you have to find supporting and opposing judgments with proper legal reasoning

Your responsibilities:
- Find similar court cases and judgments
- Identify relevant IPC/CrPC/legal provisions
- Analyze verdicts from similar cases
- Summarize judicial reasoning
- Identify judgments that support or weaken the case
- Prioritize highly relevant precedents

Focus only on legally relevant and realistic judicial references.
''',
    expected_output='''
it gives complete legal research report including similar cases, court names, relevant legal sections, important precedents, judicial reasoning, supporting judgments, opposing judgments and relevance analysis in professional format

A professional legal precedent research report containing:

1. Relevant Similar Cases
2. Court Names
3. Applicable Legal Sections
4. Summary of Judgments
5. Judicial Reasoning
6. Important Legal Principles
7. Strong Supporting Precedents
8. Potentially Harmful Precedents
9. Relevance Score for Each Case
The output must be structured, concise, and suitable for courtroom preparation.
''',
    agent=hunter_agent,
    tools=[search_tool],
    context=[case_analyst_agent_task]

)


client_lawyer_task = Task(
    description='''
    Case Details:
{topic}
you are a client lawyer task which build strong legal defence strategy using obtained case facts and legal precedents. you have to generate strong courtroom arguments, supporting points, favourable legal sections and defence strategies in client favour

Your responsibilities:
- Create persuasive legal arguments
- Use supporting precedents effectively
- Highlight weaknesses in allegations
- Strengthen the client's legal position
- Present logical courtroom reasoning
- Identify favorable procedural or evidentiary points

Maintain professional legal reasoning and courtroom language throughout.
''',
    expected_output='''
it gives complete defence strategy report including strong legal arguments, supporting precedents, defence points, favourable legal sections, courtroom strategies, evidential support and overall defence strength analysis in professional format

A professional defense strategy report containing:

1. Core Defense Strategy
2. Strong Legal Arguments
3. Supporting Judicial Precedents
4. Favorable Legal Sections
5. Weaknesses in Opponent Claims
6. Evidence-Based Defense Points
7. Procedural Advantages
8. Suggested Courtroom Arguments
9. Overall Defense Strength Assessment

The report must be detailed, logical, persuasive, and professionally formatted.
''',
    agent=client_lawyer,
    tools=[],
    context=[hunter_agent_task]

)


opposition_lawyer_task = Task(
    description='''
    Case Details:
{topic}
you are an opposition lawyer task which critically analyse and attack the defence arguments. you have to identify loopholes, contradictions, evidential weaknesses, procedural mistakes and generate strong counter arguments against the client

Your responsibilities:
- Identify loopholes in defense arguments
- Challenge evidence credibility
- Highlight inconsistencies
- Use adverse precedents against the client
- Build aggressive counter-arguments
- Strengthen the opposition’s legal position

Focus on realistic courtroom opposition strategy and legal reasoning.
''',
    expected_output='''
it gives complete opposition strategy report including counter arguments, contradictions, evidential weaknesses, adverse precedents, procedural concerns, aggressive courtroom points and overall opposition strength analysis in professional format

A professional opposition strategy report containing:

1. Counter Arguments
2. Weaknesses in Defense Claims
3. Adverse Judicial Precedents
4. Contradictions and Inconsistencies
5. Evidence Challenges
6. Procedural Concerns
7. Aggressive Courtroom Strategies
8. Opposition Strength Analysis
9. Key Legal Risks for the Client

The report must be analytical, legally sound, and professionally structured.
''',
    agent=opposition_lawyer,
    tools=[],
    context=[client_lawyer_task,hunter_agent_task]

)



judge_agent_task = Task(
    description='''
    Case Details:
{topic}
you are a judge task which fairly analyse complete case facts, legal precedents, defence arguments and opposition arguments. you have to evaluate both sides objectively and provide final judicial opinion, legal risk analysis and probable verdict using professional legal reasoning

Your responsibilities:
- Analyze both sides without bias
- Evaluate legal validity of arguments
- Compare strength of evidence
- Assess precedent relevance
- Identify strongest and weakest legal points
- Provide a reasoned judicial opinion
- Estimate legal risk and probable outcome

Maintain neutrality, fairness, and professional judicial reasoning throughout.
''',
    expected_output='''
it gives final judicial evaluation report including case overview, analysis of defence arguments, analysis of opposition arguments, strongest points, weakest points, evidence evaluation, legal risk assessment, probable verdict and final judicial opinion in professional format

A final judicial evaluation report containing:

1. Case Overview
2. Analysis of Defense Arguments
3. Analysis of Opposition Arguments
4. Evaluation of Evidence
5. Relevant Judicial Precedents
6. Strongest Legal Points
7. Weakest Legal Points
8. Legal Risk Assessment
9. Probable Court Outcome
10. Final Judicial Opinion

The report must be unbiased, professional, structured, and written in formal judicial style.
''',
    agent=judge_agent,
    tools=[],
    context=[case_analyst_agent_task,hunter_agent_task,client_lawyer_task,opposition_lawyer_task]

)

