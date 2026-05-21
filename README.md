# ⚖️ AI Courtroom Simulator

AI Courtroom Simulator is a powerful multi-agent legal reasoning system built using CrewAI.  
It simulates a complete courtroom workflow — from case analysis to final judicial opinion — using specialized AI agents working collaboratively.

The system helps analyze legal cases, research precedents, generate defense and opposition arguments, and produce a final judicial evaluation report.

---

# 🚀 Features

✅ Multi-Agent Legal Workflow  
✅ AI-Based Case Analysis  
✅ Legal Precedent Research  
✅ Defense & Opposition Argument Generation  
✅ Final Judicial Opinion Simulation  
✅ Streamlit Web Interface  
✅ Sequential Agent Collaboration  
✅ Real-Time Web Search using DuckDuckGo  

---

# 🧠 AI Agents

The simulator contains 5 specialized AI agents:

| Agent | Responsibility |
|---|---|
| 👨‍⚖️ Case Analyst | Extracts facts, evidence, timeline, IPC sections |
| 🔍 Legal Hunter | Searches similar judgments and legal precedents |
| 🛡️ Defense Lawyer | Builds strong legal defense arguments |
| ⚔️ Opposition Lawyer | Attacks defense and finds loopholes |
| 🏛️ Judge | Evaluates both sides and delivers final opinion |

---

# 📂 Project Structure

```bash
ai-courtroom-simulator/
│
├── LLM/
│   ├── case_analyst_agent_llm.py
│   ├── client_lawyer_llm.py
│   ├── hunter_agent_llm.py
│   ├── judge_agent_llm.py
│   └── opposition_lawyer_llm.py
│
├── agents.py
├── tasks.py
├── tools.py
├── app.py
├── crew.py
├── requirements.txt
├── .env
└── README.md
```

---

# ⚙️ Tech Stack

- **CrewAI** → Multi-agent orchestration
- **Gemini 2.5 Flash** → LLM for agents
- **LangChain** → Tool integration
- **DuckDuckGo Search** → Legal research
- **Streamlit** → Frontend UI
- **Python** → Backend logic

---

# 🛠️ Installation

## 1️⃣ Clone Repository

```bash
git clone https://github.com/mewbemonk/ai-courtroom-simulator.git

cd ai-courtroom-simulator
```

---

## 2️⃣ Create Virtual Environment

### Windows

```bash
python -m venv venv

venv\Scripts\activate
```

### macOS/Linux

```bash
python3 -m venv venv

source venv/bin/activate
```

---

## 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

---

# 🔑 Environment Variables

Create a `.env` file in the root directory:

```env
API_KEY_1=your_api_key
API_KEY_2=your_api_key
API_KEY_3=your_api_key
API_KEY_4=your_api_key
API_KEY_5=your_api_key
```

---

# ▶️ Run Application

```bash
streamlit run app.py
```

---

# 💻 How It Works

1. User enters case details
2. Case Analyst extracts legal facts
3. Hunter Agent researches precedents
4. Defense Lawyer builds legal defense
5. Opposition Lawyer attacks defense
6. Judge evaluates both sides
7. Final courtroom-style report is generated

---

# 📄 Example Input

```text
A businessman in Pune accused his partner of financial fraud under IPC 420.
The complainant alleges ₹10 lakh loss due to fake investment promises.
```

---

# 📑 Output Includes

✅ Case Summary  
✅ Timeline of Events  
✅ IPC Sections  
✅ Similar Court Judgments  
✅ Supporting & Opposing Arguments  
✅ Legal Risks  
✅ Final Judicial Opinion  

---

# 📦 Requirements

```txt
crewai
langchain
langchain-community
google-generativeai
duckduckgo-search
streamlit
python-dotenv
numpy
```

---

# ⚠️ Known Limitations

- Gemini API free-tier rate limits
- Web search quality depends on DuckDuckGo
- AI-generated legal analysis may contain inaccuracies
- Not a substitute for professional legal advice

---

# 🛣️ Future Improvements

- PDF Export
- Voice-Based Courtroom Simulation
- Indian Kanoon Integration
- Multi-Language Support
- FastAPI Backend
- Structured JSON Outputs
- Database Support
- Real-Time Legal Citation Engine

---

# ⚖️ Disclaimer

AI Courtroom Simulator is intended for educational and research purposes only.

The generated legal analysis does not constitute professional legal advice.  
Always consult a qualified legal professional for real legal matters.

---

# 👨‍💻 Author

**Rishabh Pandey**

Built using CrewAI + Streamlit 🚀