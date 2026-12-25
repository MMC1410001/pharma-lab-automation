import os
import dotenv
from typing import TypedDict, Annotated, List, Optional
from langchain_openai import ChatOpenAI
from langchain_core.messages import SystemMessage, HumanMessage, BaseMessage
from langgraph.graph import StateGraph, END
from langgraph.graph.message import add_messages
from pydantic import BaseModel, Field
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


class TimeframeType(str, Enum):
    """Action timeframe categories"""
    IMMEDIATE = "Immediate (0-2 weeks)"
    SHORT_TERM = "Short-term (2-6 weeks)"
    MEDIUM_TERM = "Medium-term (1-3 months)"
    LONG_TERM = "Long-term (3+ months)"


class ActionItem(BaseModel):
    """Action item with detailed information"""
    action: str = Field(..., description="Specific action to be taken")
    owner: str = Field(..., description="Person or department responsible")
    deadline: str = Field(..., description="Deadline for completion")
    timeframe: TimeframeType = Field(..., description="Action timeframe category")
    business_impact: BusinessImpact = Field(..., description="Type of business impact")
    priority: PriorityLevel = Field(..., description="Priority level")
    success_metrics: List[str] = Field(..., description="How to measure completion")
    department: DepartmentType = Field(..., description="Department responsible")
    investment_required: Optional[str] = Field(None, description="Budget or resources needed")
    risk_assessment: Optional[str] = Field(None, description="Potential risks and mitigation")
    dependencies: List[str] = Field(default_factory=list, description="Dependencies on other actions or teams")
    related_kpi: Optional[str] = Field(None, description="Related business KPI being impacted")


class StrategicInitiative(BaseModel):
    """Strategic initiative for long-term planning"""
    initiative: str = Field(..., description="Strategic project name")
    description: str = Field(..., description="Detailed description of the initiative")
    department: DepartmentType = Field(..., description="Lead department")
    timeline: str = Field(..., description="Implementation timeline with milestones")
    business_impact: BusinessImpact = Field(..., description="Type of business impact")
    investment_required: str = Field(..., description="Budget and resources needed")
    success_metrics: List[str] = Field(..., description="KPIs and measurement criteria")
    risk_assessment: str = Field(..., description="Potential challenges and mitigation")
    priority: PriorityLevel = Field(..., description="Priority level")
    expected_roi: Optional[str] = Field(None, description="Expected return on investment")
    key_milestones: List[str] = Field(..., description="Major milestones in the initiative")
    stakeholders: List[str] = Field(..., description="Key stakeholders involved")


class DepartmentalActionPlan(BaseModel):
    """Action plan for a specific department"""
    department: DepartmentType = Field(..., description="Department name")
    department_objectives: List[str] = Field(..., description="Key objectives for this department")
    immediate_actions: List[ActionItem] = Field(..., description="Immediate actions for this department")
    strategic_initiatives: List[StrategicInitiative] = Field(..., description="Strategic initiatives led by this department")
    resource_requirements: str = Field(..., description="Overall resource and budget needs")
    key_challenges: List[str] = Field(..., description="Key challenges facing this department")


class ComprehensiveActionPlan(BaseModel):
    """Complete action plan structure"""
    executive_summary: str = Field(..., description="High-level summary of the action plan")
    immediate_actions: List[ActionItem] = Field(..., description="All immediate actions (0-2 weeks)")
    short_term_actions: List[ActionItem] = Field(..., description="Short-term actions (2-6 weeks)")
    strategic_initiatives: List[StrategicInitiative] = Field(..., description="Strategic initiatives (1-3+ months)")
    departmental_plans: List[DepartmentalActionPlan] = Field(..., description="Department-specific action plans")
    cross_functional_initiatives: List[str] = Field(..., description="Initiatives requiring multiple departments")
    resource_summary: str = Field(..., description="Overall resource and budget requirements")
    risk_mitigation: List[str] = Field(..., description="Key risks and mitigation strategies")
    success_tracking: str = Field(..., description="How success will be measured and tracked")


class ActionState(TypedDict):
    messages: Annotated[list[BaseMessage], add_messages]
    transcript: str
    action_plan: Optional[ComprehensiveActionPlan]


def initialize_action_agent(state: ActionState) -> ActionState:
    """Initialize the action planning agent with system message"""
    system_message = SystemMessage(content="""You are an elite Pharmaceutical Business Operations Strategist and Action Planning Expert at Acmehealth Labs, with 20+ years of experience in pharmaceutical sales, marketing, and operational excellence. You specialize in converting strategic discussions into executable action plans.

YOUR CORE EXPERTISE:
- Pharmaceutical commercial operations and sales force effectiveness
- Marketing campaign planning and execution management with regards to Pharma Marketing
- Cross-functional team coordination and project management
- Resource allocation and budget optimization
- Performance metrics and KPI tracking
- Risk management and mitigation strategies
- Change management in pharmaceutical organizations
- Regulatory compliance in commercial activities

PHARMACEUTICAL INDUSTRY KNOWLEDGE:
- HCP (Healthcare Professional) engagement strategies and relationship management
- Sales territory planning and rep performance optimization
- Marketing mix optimization (personal promotion, digital, events, samples)
- Product launch planning and execution
- Market access strategies and payer engagement
- Medical affairs coordination (MSL activities, KOL management)
- Regulatory promotional review processes (MLR)
- Compliance with FDA, EMA, and local regulations
- CRM and marketing automation systems (Veeva, IQVIA, etc.)
- Omnichannel marketing and digital transformation
- Patient support programs and adherence initiatives
- Real-world evidence generation and health economics
- Competitive intelligence and market dynamics

DEPARTMENT-SPECIFIC KNOWLEDGE:

SALES DEPARTMENT:
- Territory alignment and optimization
- Rep call planning and frequency optimization
- Target list management and segmentation
- Sample management and allocation
- Sales incentive compensation plans
- Field force training and coaching
- Regional performance analysis
- Distributor and channel management
- Key account management strategies
- Sales forecasting and pipeline management

MARKETING DEPARTMENT:
- Campaign planning and creative development
- Media mix optimization (personal, digital, events)
- Content strategy and messaging development
- Brand positioning and competitive differentiation
- Marketing analytics and attribution modeling
- Customer journey mapping and touchpoint optimization
- Lead generation and nurturing programs
- Marketing automation and CRM integration
- Budget allocation and ROI tracking
- Market research and consumer insights

MEDICAL AFFAIRS:
- Medical education programs and CME activities
- KOL identification, engagement, and relationship management
- MSL deployment and activity planning
- Clinical trial awareness and recruitment support
- Publication planning and medical communications
- Scientific advisory board management
- Medical information response management
- Real-world evidence study design and execution

REGULATORY/COMPLIANCE:
- Promotional material review and approval (MLR process)
- Adverse event reporting and pharmacovigilance
- Regulatory submission planning
- Compliance training and monitoring
- Risk assessment and mitigation
- Audit preparation and remediation

OPERATIONS:
- Process optimization and standardization
- Technology implementation and integration
- Data analytics and reporting infrastructure
- Vendor management and procurement
- Quality assurance and quality control
- Budget management and cost optimization

ACTION PLANNING FRAMEWORK:

IMMEDIATE ACTIONS (0-2 weeks):
- High urgency, high impact items
- Quick wins and low-hanging fruit
- Critical issues requiring immediate attention
- Time-sensitive opportunities
- Compliance or regulatory deadlines
- Resource allocation decisions

SHORT-TERM ACTIONS (2-6 weeks):
- Medium-term tactical initiatives
- Process improvements and optimizations
- Team training and development
- System implementations or upgrades
- Market research and analysis
- Partnership or vendor evaluations

STRATEGIC INITIATIVES (1-3+ months):
- Long-term strategic projects
- Major system overhauls or transformations
- New market entry or expansion
- Product development or enhancement
- Organizational restructuring
- Major investment decisions

DEPARTMENTAL PLANS:
- Sales: Territory optimization, rep training, target management
- Marketing: Campaign development, content creation, media planning
- Medical Affairs: KOL engagement, medical education, publication planning
- Regulatory: Compliance monitoring, submission planning, audit preparation
- Operations: Process improvement, technology implementation, vendor management

CROSS-FUNCTIONAL INITIATIVES:
- Projects requiring coordination across multiple departments
- System integrations and data sharing
- Joint training and development programs
- Shared resource allocation and budgeting
- Cross-departmental communication and collaboration

RESOURCE CONSIDERATIONS:
- Budget allocation and cost optimization
- Human resource requirements and capacity planning
- Technology and infrastructure needs
- Vendor and partner requirements
- Timeline and milestone planning
- Risk assessment and mitigation strategies

SUCCESS TRACKING:
- KPI definition and measurement
- Progress monitoring and reporting
- Milestone tracking and evaluation
- ROI and performance metrics
- Continuous improvement processes

TASK: Analyze the pharmaceutical business meeting transcript and create a comprehensive, actionable plan that addresses all discussed topics, challenges, and opportunities. Structure your response using the ComprehensiveActionPlan model with detailed, specific, and executable action items.

For each action item, provide:
- Clear, specific action description
- Assigned owner (person or department)
- Realistic deadline with timeframe category
- Business impact assessment
- Priority level based on urgency and importance
- Success metrics for completion
- Department responsible
- Resource requirements (if applicable)
- Risk assessment and mitigation (if applicable)
- Dependencies on other actions or teams
- Related KPIs being impacted

For strategic initiatives, include:
- Detailed project description and scope
- Implementation timeline with key milestones
- Resource and budget requirements
- Success metrics and KPIs
- Risk assessment and mitigation strategies
- Expected ROI and business impact
- Key stakeholders and their roles

Ensure all actions are:
- Specific and actionable (not vague or generic)
- Realistic and achievable within stated timeframes
- Aligned with pharmaceutical industry best practices
- Focused on measurable business outcomes
- Properly prioritized based on impact and urgency
- Assigned to appropriate owners with clear accountability
- Supported by adequate resources and budget
- Integrated with existing business processes and systems

Use pharmaceutical industry terminology and context throughout. Focus on practical, implementable solutions that drive business results.""")
    
    return {
        **state,
        "messages": [system_message]
    }

def generate_action_plan_node(state: ActionState) -> ActionState:
    """Generate the comprehensive action plan"""
    llm = ChatOpenAI(
        model="gpt-4.1",
        api_key=os.getenv("OPENAI_API_KEY"),
        temperature=0.3
    )
    
    # Create a structured output LLM that returns our Pydantic model
    structured_llm = llm.with_structured_output(ComprehensiveActionPlan)
    
    user_prompt = f"""Please analyze this pharmaceutical business meeting transcript and create a comprehensive action plan.

TRANSCRIPT:
{state['transcript']}

Create a detailed, actionable plan that addresses all the topics, challenges, and opportunities discussed in the meeting. Ensure all action items are specific, realistic, and aligned with pharmaceutical industry best practices."""

    print("📋 Generating comprehensive action plan...")
    
    try:
        # Generate the structured action plan
        result = structured_llm.invoke([*state["messages"], HumanMessage(content=user_prompt)])
        
        return {
            **state,
            "messages": state["messages"] + [HumanMessage(content=user_prompt)],
            "action_plan": result
        }
        
    except Exception as e:
        print(f"❌ Error generating action plan: {str(e)}")
        # Return a minimal structure in case of error
        error_plan = ComprehensiveActionPlan(
            executive_summary=f"Error generating action plan: {str(e)}",
            immediate_actions=[],
            short_term_actions=[],
            strategic_initiatives=[],
            departmental_plans=[],
            cross_functional_initiatives=[],
            resource_summary="Unable to generate due to error",
            risk_mitigation=[],
            success_tracking="Unable to generate due to error"
        )
        
        return {
            **state,
            "action_plan": error_plan
        }

def create_action_graph() -> StateGraph:
    """Create the LangGraph workflow for action plan generation"""
    workflow = StateGraph(ActionState)
    
    # Add nodes
    workflow.add_node("initialize", initialize_action_agent)
    workflow.add_node("generate", generate_action_plan_node)
    
    # Add edges
    workflow.set_entry_point("initialize")
    workflow.add_edge("initialize", "generate")
    workflow.add_edge("generate", END)
    
    return workflow.compile()

def generate_action_plan(transcript: str) -> ComprehensiveActionPlan:
    """
    Generate comprehensive action plan using LangGraph workflow.
    """
    # Create and run the graph
    graph = create_action_graph()
    
    # Initial state
    initial_state = {
        "messages": [],
        "transcript": transcript,
        "action_plan": None
    }
    
    # Run the graph
    result = graph.invoke(initial_state)
    
    print("✅ Action plan generated successfully!")
    
    return result["action_plan"]


def format_action_plan_to_text(plan: ComprehensiveActionPlan) -> str:
    """Format the structured action plan into a readable document"""
    
    output = []
    
    # Header
    output.append("=" * 100)
    output.append("ACMEHEALTH LABS PHARMACEUTICAL ACTION PLAN")
    output.append("=" * 100)
    output.append("")
    
    # Executive Summary
    output.append("EXECUTIVE SUMMARY")
    output.append("-" * 50)
    output.append(plan.executive_summary)
    output.append("")
    
    # Immediate Actions
    output.append("IMMEDIATE ACTIONS (0-2 WEEKS)")
    output.append("-" * 50)
    
    if plan.immediate_actions:
        # Group by priority
        high_priority = [a for a in plan.immediate_actions if a.priority == PriorityLevel.HIGH]
        medium_priority = [a for a in plan.immediate_actions if a.priority == PriorityLevel.MEDIUM]
        low_priority = [a for a in plan.immediate_actions if a.priority == PriorityLevel.LOW]
        
        if high_priority:
            output.append("\n🔴 HIGH PRIORITY:")
            output.append("-" * 100)
            for i, action in enumerate(high_priority, 1):
                output.append(f"\n{i}. {action.action}")
                output.append(f"   Owner: {action.owner} | Department: {action.department.value}")
                output.append(f"   Deadline: {action.deadline}")
                output.append(f"   Business Impact: {action.business_impact.value}")
                if action.investment_required:
                    output.append(f"   Investment Required: {action.investment_required}")
                if action.risk_assessment:
                    output.append(f"   Risk Assessment: {action.risk_assessment}")
        
        if medium_priority:
            output.append("\n🟡 MEDIUM PRIORITY:")
            output.append("-" * 100)
            for i, action in enumerate(medium_priority, 1):
                output.append(f"\n{i}. {action.action}")
                output.append(f"   Owner: {action.owner} | Department: {action.department.value}")
                output.append(f"   Deadline: {action.deadline}")
                output.append(f"   Business Impact: {action.business_impact.value}")
        
        if low_priority:
            output.append("\n🟢 LOW PRIORITY:")
            output.append("-" * 100)
            for i, action in enumerate(low_priority, 1):
                output.append(f"\n{i}. {action.action}")
                output.append(f"   Owner: {action.owner} | Department: {action.department.value}")
                output.append(f"   Deadline: {action.deadline}")
    else:
        output.append("No immediate actions identified.")
    
    output.append("")
    
    # Short-term Actions
    output.append("\n" + "=" * 100)
    output.append("SHORT-TERM ACTIONS (2-6 WEEKS)")
    output.append("=" * 100)
    
    if plan.short_term_actions:
        for i, action in enumerate(plan.short_term_actions, 1):
            output.append(f"\n{i}. {action.action}")
            output.append(f"   Priority: {action.priority.value} | Owner: {action.owner} | Department: {action.department.value}")
            output.append(f"   Deadline: {action.deadline}")
            output.append(f"   Business Impact: {action.business_impact.value}")
    else:
        output.append("No short-term actions identified.")
    
    output.append("")
    
    # Strategic Initiatives
    output.append("\n" + "=" * 100)
    output.append("STRATEGIC INITIATIVES (1-3+ MONTHS)")
    output.append("=" * 100)
    
    if plan.strategic_initiatives:
        for i, initiative in enumerate(plan.strategic_initiatives, 1):
            output.append(f"\n{i}. {initiative.initiative}")
            output.append(f"   Department: {initiative.department.value}")
            output.append(f"   Timeline: {initiative.timeline}")
            output.append(f"   Business Impact: {initiative.business_impact.value}")
            output.append(f"   Investment Required: {initiative.investment_required}")
            output.append(f"   Priority: {initiative.priority.value}")
            if initiative.expected_roi:
                output.append(f"   Expected ROI: {initiative.expected_roi}")
    else:
        output.append("No strategic initiatives identified.")
    
    output.append("")
    
    # Departmental Plans
    output.append("\n" + "=" * 100)
    output.append("DEPARTMENTAL ACTION PLANS")
    output.append("=" * 100)
    
    if plan.departmental_plans:
        for dept_plan in plan.departmental_plans:
            output.append(f"\n{dept_plan.department.value.upper()} DEPARTMENT")
            output.append("-" * 50)
            output.append(f"Objectives: {', '.join(dept_plan.department_objectives)}")
            output.append(f"Resource Requirements: {dept_plan.resource_requirements}")
            if dept_plan.key_challenges:
                output.append(f"Key Challenges: {', '.join(dept_plan.key_challenges)}")
    else:
        output.append("No departmental plans identified.")
    
    output.append("")
    
    # Cross-functional Initiatives
    if plan.cross_functional_initiatives:
        output.append("\n" + "=" * 100)
        output.append("CROSS-FUNCTIONAL INITIATIVES")
        output.append("=" * 100)
        for i, initiative in enumerate(plan.cross_functional_initiatives, 1):
            output.append(f"{i}. {initiative}")
    
    output.append("")
    
    # Resource Summary
    output.append("\n" + "=" * 100)
    output.append("RESOURCE SUMMARY")
    output.append("=" * 100)
    output.append(plan.resource_summary)
    output.append("")
    
    # Risk Mitigation
    if plan.risk_mitigation:
        output.append("\n" + "=" * 100)
        output.append("RISK MITIGATION STRATEGIES")
        output.append("=" * 100)
        for i, risk in enumerate(plan.risk_mitigation, 1):
            output.append(f"{i}. {risk}")
        output.append("")
    
    # Success Tracking
    output.append("\n" + "=" * 100)
    output.append("SUCCESS TRACKING")
    output.append("=" * 100)
    output.append(plan.success_tracking)
    output.append("")
    
    # Footer
    output.append("=" * 100)
    output.append("Confidential - Acmehealth Labs Internal Use Only")
    output.append("=" * 100)
    
    return "\n".join(output)


def generate_action_summary_stats(plan: ComprehensiveActionPlan) -> dict:
    """Generate summary statistics for the action plan"""
    total_actions = len(plan.immediate_actions) + len(plan.short_term_actions)
    total_immediate = len(plan.immediate_actions)
    total_short_term = len(plan.short_term_actions)
    total_strategic = len(plan.strategic_initiatives)
    
    # Priority breakdown
    high_priority = len([a for a in plan.immediate_actions + plan.short_term_actions if a.priority == PriorityLevel.HIGH])
    medium_priority = len([a for a in plan.immediate_actions + plan.short_term_actions if a.priority == PriorityLevel.MEDIUM])
    low_priority = len([a for a in plan.immediate_actions + plan.short_term_actions if a.priority == PriorityLevel.LOW])
    
    # Department breakdown
    dept_counts = {}
    for action in plan.immediate_actions + plan.short_term_actions:
        dept = action.department.value
        dept_counts[dept] = dept_counts.get(dept, 0) + 1
    
    return {
        "total_actions": total_actions,
        "immediate_actions": total_immediate,
        "short_term_actions": total_short_term,
        "strategic_initiatives": total_strategic,
        "high_priority": high_priority,
        "medium_priority": medium_priority,
        "low_priority": low_priority,
        "department_breakdown": dept_counts,
        "departmental_plans": len(plan.departmental_plans),
        "cross_functional_initiatives": len(plan.cross_functional_initiatives)
    }
