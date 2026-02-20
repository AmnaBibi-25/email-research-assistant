# 📧 Email Research Assistant

A multi-agent AI system that researches topics on the web and automatically drafts professional emails based on the findings.

**Note:** This is a learning project to understand multi-agent AI systems with clean, modular architecture.

## What It Does

This project demonstrates a simple multi-agent workflow with proper code organization:

1. **Research Agent** - Searches the web using DuckDuckGo for current information
2. **Email Writer Agent** - Takes research findings and drafts a professional email
3. **Orchestration** - LangGraph manages the workflow and state between agents

**Input:** A question or topic  
**Output:** A professionally written email with your name saved to `email_draft.txt`

---

## Architecture

```
User Question
     ↓
[Web Search Agent] ──► Searches DuckDuckGo
     ↓
[Email Writer Agent] ──► Drafts email using LLM
     ↓
email_draft.txt
```

The system uses **LangGraph** for agent orchestration and **state management** to pass data between agents.

---

## Project Structure

```
email_research_assistant/
├── agents/                      # Agent modules
│   ├── research_agent.py        # Web search agent
│   └── email_writer_agent.py    # Email drafting agent
├── graph/                       # Workflow orchestration
│   └── workflow.py              # LangGraph workflow builder
├── utils/                       # Shared utilities
│   └── state.py                 # State definition
├── main.py                      # Entry point
├── requirements.txt             # Dependencies
├── .env                         # Environment variables (not in git)
├── .env.example                 # Example env file
├── .gitignore                   # Git ignore rules
└── README.md                    # This file
```

### Why This Modular Structure?

✅ **Separation of Concerns** - Each file has one clear responsibility  
✅ **Easy to Test** - Each agent can be tested independently  
✅ **Scalable** - Add new agents by creating new files in `agents/`  
✅ **Maintainable** - Easy to find and modify specific functionality  

---

## Getting Started

### Prerequisites

- Python 3.8+
- Groq API key (free tier available)

### Installation

1. **Clone the repository**
```bash
git clone https://github.com/AmnaBibi-25/email-research-assistant.git
cd email_research_assistant
```

2. **Create virtual environment**
```bash
python -m venv venv
```

3. **Activate virtual environment**

**Windows:**
```bash
venv\Scripts\activate
```

**Mac/Linux:**
```bash
source venv/bin/activate
```

4. **Install dependencies**
```bash
pip install -r requirements.txt
```

5. **Set up environment variables**

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key_here
GROQ_MODEL=llama-3.3-70b-versatile
OUTPUT_FILENAME=email_draft.txt
SENDER_NAME=Your Name
RECIPIENT_NAME=Recipient Name
```

**Get your free Groq API key:** https://console.groq.com

---

## Usage

Run the script:

```bash
python main.py
```

### Customizing the Question

Edit the `user_question` variable in `main.py`:

```python
user_question = "What are the latest advancements in Multi-agent AI systems?"
```

Change it to any topic you want to research!

### Personalizing Emails

The system uses your name and recipient from the `.env` file:

```env
SENDER_NAME=John Doe
RECIPIENT_NAME=Max Doe
```

Generated emails will automatically use these names:
```
Dear Max Doe,
...
Best regards,
John Doe
```

### Output

The system will:
1. Print progress in the console
2. Save complete output to `email_draft.txt` including:
   - Original question
   - Web search findings
   - Draft email
   - Workflow log

---

## Technologies Used

- **LangChain** - Framework for building LLM applications
- **LangGraph** - Agent orchestration and workflow management
- **Groq** - Fast LLM inference (Llama 3.3 70B)
- **DuckDuckGo Search** - Web search tool
- **Python dotenv** - Environment variable management

---

## How It Works

### State Management

The system uses a shared state (`AgentState`) that passes between agents:

```python
class AgentState(TypedDict):
    question: str                    # User's question
    web_search_results: str          # Research findings
    email_draft: str                 # Final email
    messages: Annotated[list, ...]   # Workflow log
```

### Agent 1: Web Search Agent (`agents/research_agent.py`)

```python
def web_search_agent(state: AgentState) -> AgentState:
    # Searches DuckDuckGo
    # Updates state["web_search_results"]
    # Returns updated state
```

### Agent 2: Email Writer Agent (`agents/email_writer_agent.py`)

```python
def email_writer_agent(state: AgentState) -> AgentState:
    # Reads state["web_search_results"]
    # Uses Groq LLM to draft email
    # Personalizes with sender/recipient names from .env
    # Updates state["email_draft"]
    # Returns updated state
```

### Workflow Graph (`graph/workflow.py`)

```python
graph_builder = StateGraph(AgentState)
graph_builder.add_node("web_search", web_search_agent)
graph_builder.add_node("email_writer", email_writer_agent)
graph_builder.set_entry_point("web_search")
graph_builder.add_edge("web_search", "email_writer")
graph_builder.add_edge("email_writer", END)
```

---

## Learning Outcomes

By building this project, you learn:

- ✅ Multi-agent system architecture
- ✅ Modular Python project structure
- ✅ LangGraph for workflow orchestration
- ✅ State management between agents
- ✅ LangChain tool integration
- ✅ LLM API usage (Groq)
- ✅ Web search tool integration
- ✅ Professional code organization
- ✅ Configuration management with environment variables

---

## Configuration

### Changing the LLM Model

Edit `.env`:

```env
GROQ_MODEL=llama-3.3-70b-versatile
```

Available Groq models:
- `llama-3.3-70b-versatile` (recommended)
- `mixtral-8x7b-32768`
- `gemma2-9b-it`

### Changing Output Filename

Edit `.env`:

```env
OUTPUT_FILENAME=my_custom_output.txt
```

### Customizing Email Personalization

Edit `.env`:

```env
SENDER_NAME=Jane Smith
RECIPIENT_NAME=Lara
```

---


## Troubleshooting

### ModuleNotFoundError

Make sure you're running from the project root:
```bash
python main.py  # Not python agents/research_agent.py
```

### ImportError: No module named 'duckduckgo_search'

```bash
pip install -U duckduckgo-search
```

### Groq API Error 400

Check your `.env` file:
- Ensure `GROQ_API_KEY` is set correctly
- Verify the model name is correct

### Rate Limiting

Groq free tier has rate limits. If you hit them:
- Wait a few minutes
- Consider upgrading to paid tier

---

## Adding New Agents

Want to expand the system? Here's how to add a new agent:

1. **Create new agent file** in `agents/` folder
2. **Update `AgentState`** in `utils/state.py` with new fields
3. **Modify workflow** in `graph/workflow.py` to include new agent

---

## License

MIT License - Feel free to use this project for learning and portfolio purposes.

---

## Acknowledgments

- LangChain team for the framework
- Groq for fast LLM inference
- DuckDuckGo for search API
