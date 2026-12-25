import os
import dotenv
from typing import TypedDict, Annotated, List, Optional, Dict
from langchain_openai import ChatOpenAI
from langchain_core.messages import SystemMessage, HumanMessage, BaseMessage
from langgraph.graph import StateGraph, END
from langgraph.graph.message import add_messages
from pydantic import BaseModel, Field
from enum import Enum
import json

dotenv.load_dotenv()


class ThemeState(TypedDict):
    messages: Annotated[list[BaseMessage], add_messages]
    transcript: str
    themes: Optional[dict]


def initialize_theme_agent(state: ThemeState) -> ThemeState:
    """Initialize the theme analysis agent with system message"""
    system_message = SystemMessage(content="""You are AcmehealthAI, Acmehealth Labs' specialized AI for pharmaceutical business intelligence.

You have deep expertise in identifying strategic themes across pharmaceutical commercial operations:
• Sales strategy and field force effectiveness
• Marketing campaigns and brand positioning  
• HCP engagement and medical detailing
• Market access and competitive dynamics
• Regional performance and territory management
• Budget allocation and ROI optimization
• Regulatory compliance and risk management
• Digital transformation and omnichannel strategies
• Product lifecycle and portfolio management
• Operational efficiency and process improvement

You understand how pharmaceutical businesses organize and prioritize their strategic initiatives. You identify common themes that unite related discussion points, challenges, opportunities, and decisions.""")
    
    return {
        **state,
        "messages": [system_message]
    }

def generate_themes_node(state: ThemeState) -> ThemeState:
    """Generate the strategic themes analysis"""
    llm = ChatOpenAI(
        model="gpt-4o",
        temperature=0.3,
        api_key=os.getenv("OPENAI_API_KEY")
    )
    
    user_prompt = f"""Analyze this pharmaceutical meeting transcript and identify the KEY STRATEGIC THEMES discussed.

TRANSCRIPT:
{state['transcript']}

---

For each theme you identify:
1. Create a clear, business-focused THEME LABEL (2-5 words) that captures the strategic area
2. List 4-8 KEY POINTS under that theme - specific insights, challenges, decisions, metrics, or actions discussed

THEME CATEGORIES to consider (use these as inspiration, but create your own specific labels):
• Campaign Performance & ROI
• HCP Engagement & Detailing
• Regional Market Dynamics  
• Competitive Intelligence
• Budget & Resource Allocation
• Digital Marketing Strategy
• Sales Force Effectiveness
• Market Access & Distribution
• Regulatory Compliance
• Product Portfolio Strategy
• Operational Excellence
• Customer Experience
• Technology & Innovation
• Partnership & Collaboration
• Risk Management

OUTPUT FORMAT:
Return a JSON object where:
- Keys are theme labels (e.g., "Campaign Performance", "HCP Engagement")
- Values are arrays of key points (e.g., ["Point 1", "Point 2", "Point 3"])

EXAMPLE:
{{
  "Campaign Performance": [
    "Digital reach improved 25% month-over-month",
    "WhatsApp micro-learning series achieved 62% open rates",
    "Webinar attendance declining due to timing conflicts"
  ],
  "HCP Engagement": [
    "Metro cities show strong engagement with clinical data visuals",
    "Tier-2/3 areas need simpler, localized content",
    "Doctors prefer WhatsApp over email in smaller markets"
  ]
}}

Focus on:
- Strategic business themes, not just topics
- Specific, actionable insights from the discussion
- Quantifiable metrics and performance data
- Clear challenges and opportunities
- Business impact and implications

Return ONLY the JSON object, no additional text."""

    print("🎯 Generating strategic themes analysis...")
    
    try:
        response = llm.invoke([*state["messages"], HumanMessage(content=user_prompt)])
        
        # Parse the JSON response
        json_content = response.content.strip()
        
        # Clean up JSON if it's wrapped in markdown
        if json_content.startswith("```json"):
            json_content = json_content.replace("```json", "").replace("```", "").strip()
        elif json_content.startswith("```"):
            json_content = json_content.replace("```", "").strip()
        
        themes_dict = json.loads(json_content)
        
        return {
            **state,
            "messages": state["messages"] + [HumanMessage(content=user_prompt), response],
            "themes": themes_dict
        }
        
    except json.JSONDecodeError as e:
        print(f"⚠️  JSON parsing error: {e}")
        return {
            **state,
            "themes": {"Error": ["Unable to parse themes from meeting"]}
        }
    except Exception as e:
        print(f"❌ Error: {e}")
        return {
            **state,
            "themes": {"Error": [str(e)]}
        }

def create_theme_graph() -> StateGraph:
    """Create the LangGraph workflow for theme analysis generation"""
    workflow = StateGraph(ThemeState)
    
    # Add nodes
    workflow.add_node("initialize", initialize_theme_agent)
    workflow.add_node("generate", generate_themes_node)
    
    # Add edges
    workflow.set_entry_point("initialize")
    workflow.add_edge("initialize", "generate")
    workflow.add_edge("generate", END)
    
    return workflow.compile()

def generate_pharma_themes(transcript: str) -> Dict[str, List[str]]:
    """
    Generate strategic themes analysis using LangGraph workflow.
    """
    # Create and run the graph
    graph = create_theme_graph()
    
    # Initial state
    initial_state = {
        "messages": [],
        "transcript": transcript,
        "themes": None
    }
    
    # Run the graph
    result = graph.invoke(initial_state)
    
    return result["themes"]


def format_themes_display(themes: Dict[str, List[str]]) -> str:
    """Format themes for display"""
    if not themes:
        return "No themes identified."
    
    output = []
    output.append("=" * 80)
    output.append("STRATEGIC THEMES ANALYSIS")
    output.append("=" * 80)
    output.append("")
    
    for i, (theme, points) in enumerate(themes.items(), 1):
        output.append(f"THEME {i}: {theme.upper()}")
        output.append("-" * 50)
        for j, point in enumerate(points, 1):
            output.append(f"{j}. {point}")
        output.append("")
    
    return "\n".join(output)
