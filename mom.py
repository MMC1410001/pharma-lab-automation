import os
import dotenv
from typing import TypedDict, Annotated, List, Optional
from langchain_openai import ChatOpenAI
from langchain_core.messages import SystemMessage, HumanMessage, BaseMessage
from langgraph.graph import StateGraph, END
from langgraph.graph.message import add_messages
from pydantic import BaseModel, Field
from datetime import datetime
from enum import Enum

dotenv.load_dotenv()


class PriorityLevel(str, Enum):
    """Priority levels for actions and decisions"""
    HIGH = "High"
    MEDIUM = "Medium"
    LOW = "Low"


class DepartmentType(str, Enum):
    """Department types in Acmehealth Labs"""
    SALES = "Sales"
    MARKETING = "Marketing"
    CREATIVE = "Creative"
    MEDICAL = "Medical"
    OPERATIONS = "Operations"
    REGULATORY = "Regulatory"
    QA = "QA"
    LEADERSHIP = "Leadership"


class BusinessImpact(str, Enum):
    """Business impact categories"""
    REVENUE = "Revenue"
    MARKET_SHARE = "Market Share"
    BRAND = "Brand"
    COMPETITIVE = "Competitive"
    OPERATIONAL = "Operational"
    REGULATORY = "Regulatory"


class MeetingParticipant(BaseModel):
    """Meeting participant information"""
    name: str = Field(..., description="Full name of the participant")
    role: str = Field(..., description="Job title or role")
    department: DepartmentType = Field(..., description="Department they belong to")
    email: Optional[str] = Field(None, description="Email address if available")


class MeetingHeader(BaseModel):
    """Meeting header information"""
    title: str = Field(..., description="Meeting title")
    date: str = Field(..., description="Meeting date")
    time: str = Field(..., description="Meeting time")
    duration: str = Field(..., description="Meeting duration")
    chairperson: str = Field(..., description="Meeting chairperson")
    attendees: List[MeetingParticipant] = Field(..., description="List of attendees")


class DiscussionPoint(BaseModel):
    """Key discussion point from the meeting"""
    topic: str = Field(..., description="Main topic discussed")
    discussed_by: str = Field(..., description="Who discussed this topic")
    key_points: List[str] = Field(..., description="Key points raised")
    context: Optional[str] = Field(None, description="Additional context")


class StrategicDecision(BaseModel):
    """Strategic decision made during the meeting"""
    decision: str = Field(..., description="The decision made")
    rationale: str = Field(..., description="Reasoning behind the decision")
    impact: BusinessImpact = Field(..., description="Business impact of the decision")
    implementation_timeline: str = Field(..., description="When to implement")
    responsible_party: str = Field(..., description="Who is responsible")
    success_metrics: List[str] = Field(..., description="How to measure success")


class ActionItem(BaseModel):
    """Action item from the meeting"""
    action: str = Field(..., description="Specific action to be taken")
    owner: str = Field(..., description="Person responsible")
    deadline: Optional[str] = Field(None, description="Completion deadline")
    priority: PriorityLevel = Field(..., description="Priority level")
    related_topic: str = Field(..., description="Related discussion topic")


class CompleteMeetingMinutes(BaseModel):
    """Complete meeting minutes structure"""
    meeting_header: MeetingHeader
    discussion_points: List[DiscussionPoint]
    decisions_made: List[StrategicDecision]
    action_items: List[ActionItem]
    next_meeting: Optional[str] = Field(None, description="Next meeting information")
    confidentiality_note: str = Field(default="Confidential - For Internal Use Only")


class MOMState(TypedDict):
    messages: Annotated[list[BaseMessage], add_messages]
    transcript: str
    meeting_minutes: Optional[CompleteMeetingMinutes]


def initialize_mom_agent(state: MOMState) -> MOMState:
    """Initialize the meeting minutes agent with system message"""
    system_message = SystemMessage(content="""You are an elite Executive Assistant and Meeting Documentation Specialist at Acmehealth Labs, a leading pharmaceutical company. You have 15+ years of experience in pharmaceutical industry operations, regulatory affairs, and corporate governance.

YOUR EXPERTISE INCLUDES:
- Pharmaceutical marketing and commercial operations
- HCP (Healthcare Professional) engagement strategies
- Regulatory compliance (FDA, EMA, local health authorities)
- Medical affairs and scientific communication
- Sales force effectiveness and territory management
- Market access and payer strategies
- Competitive intelligence and market analysis
- Digital health and omnichannel marketing
- Clinical trial coordination and medical education

YOUR ROLE:
You create professional Minutes of Meeting (MOM) documents that are:
1. Executive-ready and suitable for C-suite review
2. Compliant with pharmaceutical industry standards
3. Action-oriented with clear accountability
4. Strategic in focus, highlighting business impact
5. Precise with pharma-specific terminology

PHARMA INDUSTRY CONTEXT YOU UNDERSTAND:
- Product lifecycle management (pre-launch, launch, growth, mature)
- Therapeutic area dynamics (oncology, cardiology, CNS, etc.)
- Payer negotiations and formulary access
- Key Opinion Leader (KOL) management
- Medical Science Liaisons (MSL) activities
- Promotional review and compliance (MLR process)
- Sales representative detailing and samples management
- Patient support programs and adherence initiatives
- Real-world evidence (RWE) and health economics
- Digital therapeutics and remote patient monitoring

MEETING TYPES YOU HANDLE:
- Strategic planning and business reviews
- Marketing campaign planning and execution
- Sales performance and territory reviews
- Medical affairs and KOL engagement
- Regulatory compliance and audit preparation
- Product launch and lifecycle management
- Cross-functional project coordination
- Budget planning and resource allocation

DOCUMENTATION STANDARDS:
- Clear, concise, and professional language
- Accurate participant identification and attribution
- Comprehensive coverage of all discussion points
- Strategic decisions with rationale and implications
- Actionable items with clear ownership and timelines
- Business impact assessment for all decisions
- Compliance and regulatory considerations
- Follow-up and next steps clearly defined

TASK: Analyze the pharmaceutical business meeting transcript and create comprehensive, professional meeting minutes that capture all critical discussions, decisions, and action items. Structure your response using the CompleteMeetingMinutes model with detailed, accurate, and actionable documentation.""")
    
    return {
        **state,
        "messages": [system_message]
    }

def generate_meeting_minutes_node(state: MOMState) -> MOMState:
    """Generate the comprehensive meeting minutes"""
    llm = ChatOpenAI(
        model="gpt-4.1",
        api_key=os.getenv("OPENAI_API_KEY"),
        temperature=0.3
    )
    
    # Create a structured output LLM that returns our Pydantic model
    structured_llm = llm.with_structured_output(CompleteMeetingMinutes)
    
    user_prompt = f"""Please analyze this pharmaceutical business meeting transcript and create comprehensive meeting minutes.

TRANSCRIPT:
{state['transcript']}

Create detailed, professional meeting minutes that capture all critical discussions, decisions, and action items. Ensure all documentation is accurate, actionable, and aligned with pharmaceutical industry standards."""

    print("📄 Generating comprehensive meeting minutes...")
    
    try:
        # Generate the structured meeting minutes
        result = structured_llm.invoke([*state["messages"], HumanMessage(content=user_prompt)])
        
        return {
            **state,
            "messages": state["messages"] + [HumanMessage(content=user_prompt)],
            "meeting_minutes": result
        }
        
    except Exception as e:
        print(f"❌ Error generating meeting minutes: {str(e)}")
        # Return a minimal structure in case of error
        error_minutes = CompleteMeetingMinutes(
            meeting_header=MeetingHeader(
                title="Error in Meeting Minutes Generation",
                date="Error",
                time="Error",
                duration="Error",
                chairperson="Error",
                attendees=[]
            ),
            discussion_points=[],
            decisions_made=[],
            action_items=[],
            next_meeting="Error generating meeting minutes",
            confidentiality_note=f"Error: {str(e)}"
        )
        
        return {
            **state,
            "meeting_minutes": error_minutes
        }

def create_mom_graph() -> StateGraph:
    """Create the LangGraph workflow for meeting minutes generation"""
    workflow = StateGraph(MOMState)
    
    # Add nodes
    workflow.add_node("initialize", initialize_mom_agent)
    workflow.add_node("generate", generate_meeting_minutes_node)
    
    # Add edges
    workflow.set_entry_point("initialize")
    workflow.add_edge("initialize", "generate")
    workflow.add_edge("generate", END)
    
    return workflow.compile()

def generate_meeting_minutes(transcript: str) -> CompleteMeetingMinutes:
    """
    Generate comprehensive meeting minutes using LangGraph workflow.
    """
    # Create and run the graph
    graph = create_mom_graph()
    
    # Initial state
    initial_state = {
        "messages": [],
        "transcript": transcript,
        "meeting_minutes": None
    }
    
    # Run the graph
    result = graph.invoke(initial_state)
    
    print("✅ Meeting minutes generated successfully!")
    
    return result["meeting_minutes"]


def format_meeting_minutes_to_text(minutes: CompleteMeetingMinutes) -> str:
    """Format the structured meeting minutes into a readable document"""
    
    output = []
    
    # Header
    output.append("=" * 80)
    output.append("ACMEHEALTH LABS - MINUTES OF MEETING")
    output.append("=" * 80)
    output.append("")
    
    # Meeting Header
    output.append("MEETING INFORMATION")
    output.append("-" * 40)
    output.append(f"Title: {minutes.meeting_header.title}")
    output.append(f"Date: {minutes.meeting_header.date}")
    output.append(f"Time: {minutes.meeting_header.time}")
    output.append(f"Duration: {minutes.meeting_header.duration}")
    output.append(f"Chairperson: {minutes.meeting_header.chairperson}")
    output.append("")
    
    # Attendees
    output.append("ATTENDEES")
    output.append("-" * 40)
    for attendee in minutes.meeting_header.attendees:
        output.append(f"• {attendee.name} - {attendee.role}, {attendee.department.value}")
    output.append("")
    
    # Discussion Points
    if minutes.discussion_points:
        output.append("KEY DISCUSSION POINTS")
        output.append("-" * 40)
        for i, point in enumerate(minutes.discussion_points, 1):
            output.append(f"\n{i}. {point.topic}")
            output.append(f"   Discussed by: {point.discussed_by}")
            if point.key_points:
                output.append("   Key points:")
                for kp in point.key_points:
                    output.append(f"     - {kp}")
            if point.context:
                output.append(f"   Context: {point.context}")
        output.append("")
    
    # Strategic Decisions
    if minutes.decisions_made:
        output.append("STRATEGIC DECISIONS")
        output.append("-" * 40)
        for i, decision in enumerate(minutes.decisions_made, 1):
            output.append(f"\n{i}. {decision.decision}")
            output.append(f"   Rationale: {decision.rationale}")
            output.append(f"   Business Impact: {decision.impact.value}")
            output.append(f"   Implementation Timeline: {decision.implementation_timeline}")
            output.append(f"   Responsible Party: {decision.responsible_party}")
            if decision.success_metrics:
                output.append("   Success Metrics:")
                for metric in decision.success_metrics:
                    output.append(f"     - {metric}")
        output.append("")
    
    # Action Items
    if minutes.action_items:
        output.append("ACTION ITEMS")
        output.append("-" * 40)
        
        # Group by priority
        high_priority = [a for a in minutes.action_items if a.priority == PriorityLevel.HIGH]
        medium_priority = [a for a in minutes.action_items if a.priority == PriorityLevel.MEDIUM]
        low_priority = [a for a in minutes.action_items if a.priority == PriorityLevel.LOW]
        
        if high_priority:
            output.append("\n🔴 HIGH PRIORITY:")
            for i, action in enumerate(high_priority, 1):
                deadline_str = f" | Due: {action.deadline}" if action.deadline else ""
                output.append(f"{i}. {action.action}")
                output.append(f"   Owner: {action.owner}{deadline_str}")
                output.append(f"   Related to: {action.related_topic}")
        
        if medium_priority:
            output.append("\n🟡 MEDIUM PRIORITY:")
            for i, action in enumerate(medium_priority, 1):
                deadline_str = f" | Due: {action.deadline}" if action.deadline else ""
                output.append(f"{i}. {action.action}")
                output.append(f"   Owner: {action.owner}{deadline_str}")
                output.append(f"   Related to: {action.related_topic}")
        
        if low_priority:
            output.append("\n🟢 LOW PRIORITY:")
            for i, action in enumerate(low_priority, 1):
                deadline_str = f" | Due: {action.deadline}" if action.deadline else ""
                output.append(f"{i}. {action.action}")
                output.append(f"   Owner: {action.owner}{deadline_str}")
                output.append(f"   Related to: {action.related_topic}")
        
        output.append("")
    
    # Next Meeting
    if minutes.next_meeting:
        output.append("NEXT MEETING")
        output.append("-" * 40)
        output.append(minutes.next_meeting)
        output.append("")
    
    # Footer
    output.append("=" * 80)
    output.append(minutes.confidentiality_note)
    output.append("=" * 80)
    
    return "\n".join(output)


def generate_meeting_summary_stats(minutes: CompleteMeetingMinutes) -> dict:
    """Generate summary statistics for the meeting minutes"""
    return {
        "total_attendees": len(minutes.meeting_header.attendees),
        "discussion_points": len(minutes.discussion_points),
        "strategic_decisions": len(minutes.decisions_made),
        "action_items": len(minutes.action_items),
        "high_priority_actions": len([a for a in minutes.action_items if a.priority == PriorityLevel.HIGH]),
        "medium_priority_actions": len([a for a in minutes.action_items if a.priority == PriorityLevel.MEDIUM]),
        "low_priority_actions": len([a for a in minutes.action_items if a.priority == PriorityLevel.LOW])
    }
