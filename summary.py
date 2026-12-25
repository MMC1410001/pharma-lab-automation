
import os
import dotenv
from typing import TypedDict, Annotated
from langchain_openai import ChatOpenAI
from langchain_core.messages import SystemMessage, HumanMessage, BaseMessage
from langgraph.graph import StateGraph, END
from langgraph.graph.message import add_messages

dotenv.load_dotenv()

class SummaryState(TypedDict):
    messages: Annotated[list[BaseMessage], add_messages]
    transcript: str
    summary: str


def initialize_summary_agent(state: SummaryState) -> SummaryState:
    """Initialize the summary agent with system message"""
    system_message = SystemMessage(content="""You are AcmehealthAI, the proprietary AI system built exclusively for Acmehealth Labs pharmaceutical company. You have been extensively trained on:

- 15+ years of pharmaceutical sales, marketing, and commercial operations data
- Indian pharmaceutical market dynamics, regulatory environment (DCGI, MCI guidelines), and promotional compliance
- HCP (Healthcare Professional) engagement strategies, medical detailing techniques, and prescription influence methodologies
- Pharmaceutical product lifecycle management, therapeutic area strategies, and competitive intelligence
- Digital pharma marketing across channels: LinkedIn HCP targeting, WhatsApp medical detailing, email campaigns, webinars, and virtual congress
- Pharma-specific KPIs: ROI, ROMI, cost-per-HCP-acquisition, prescription lift, market share tracking, NRx/TRx metrics
- Regional market intelligence across India's Tier-1/2/3 cities, metro vs non-metro dynamics
- Medical affairs operations, KOL management, scientific content strategy, and peer-to-peer education
- Sales force effectiveness, territory management, call planning, and MR productivity metrics
- Competitive landscape intelligence on major Indian pharma players (Sun Pharma, Cipla, Dr. Reddy's, Lupin, etc.)
- Supply chain, channel partnerships, distributor networks, and stockist relationships in pharma
- Patient support programs, disease awareness initiatives, and beyond-the-pill strategies

You understand pharmaceutical business language intuitively: when someone mentions "HCP engagement," you think prescription influence; "detailing" means medical representative visits; "congress" means medical conference; "call average" means sales visit frequency; "ROI" considers long prescription cycles; "compliance" means adhering to pharma promotional codes.

You analyze meetings through a pharmaceutical commercial lens, understanding that every metric ultimately ties to prescription generation, market share gains, and sustainable revenue growth in a highly regulated therapeutic landscape.""")
    
    return {
        **state,
        "messages": [system_message]
    }

def generate_summary(state: SummaryState) -> SummaryState:
    """Generate the thematic hierarchical summary"""
    llm = ChatOpenAI(
        model="gpt-4.1",
        temperature=0.1,
        api_key=os.getenv("OPENAI_API_KEY")
    )
    
    user_prompt = f"""Analyze this pharmaceutical business meeting and provide a **Thematic Hierarchical Summary** organized by key business themes.

TRANSCRIPT:
{state['transcript']}

---

Create a structured summary organized by major themes/topics discussed in the meeting. Use this format:

**[Theme/Section Title]**
* Key point or insight
* Another important point
  * Supporting detail (if applicable)

Common pharma meeting themes to consider (use only if relevant):
- Campaign Performance & Marketing Metrics
- Sales Performance & Territory Analysis
- Competitive Intelligence & Market Landscape
- Budget & Resource Allocation
- Strategic Decisions & Approvals
- Action Items & Ownership
- Challenges & Risks
- Market Access & Distribution
- HCP Engagement Strategy
- Regional Performance

Guidelines:
- Identify major themes from the transcript
- Use bold markdown for theme titles: **Theme Title**
- Keep bullet points concise 
- Use sub-bullets (indented with 2 spaces) for supporting details when needed
- Include specific metrics, names, timelines, and decisions
- Use pharmaceutical industry terminology naturally
- Focus on actionable insights and business impact
- Paraphrase content abstractively, don't just copy transcript text

Output ONLY the thematic summary with markdown formatting. No introduction, no conclusion paragraph - just the structured themes with bullets
And strictly do not use north south east west regions in the summary.
"""
    
    print("🔬 Generating thematic hierarchical summary...")
    
    try:
        response = llm.invoke([*state["messages"], HumanMessage(content=user_prompt)])
        return {
            **state,
            "messages": state["messages"] + [HumanMessage(content=user_prompt), response],
            "summary": response.content.strip()
        }
    except Exception as e:
        error_msg = f"Error generating summary: {str(e)}"
        return {
            **state,
            "summary": error_msg
        }

def create_summary_graph() -> StateGraph:
    """Create the LangGraph workflow for summary generation"""
    workflow = StateGraph(SummaryState)
    
    # Add nodes
    workflow.add_node("initialize", initialize_summary_agent)
    workflow.add_node("generate", generate_summary)
    
    # Add edges
    workflow.set_entry_point("initialize")
    workflow.add_edge("initialize", "generate")
    workflow.add_edge("generate", END)
    
    return workflow.compile()

def generate_pharma_summary(transcript: str) -> str:
    """
    Generates a thematic hierarchical pharma meeting summary using LangGraph.
    Tuned specifically for pharmaceutical business context.
    """
    # Create and run the graph
    graph = create_summary_graph()
    
    # Initial state
    initial_state = {
        "messages": [],
        "transcript": transcript,
        "summary": ""
    }
    
    # Run the graph
    result = graph.invoke(initial_state)
    return result["summary"]

