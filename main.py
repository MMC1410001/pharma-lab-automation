import os
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from dotenv import load_dotenv
from summary import generate_pharma_summary
from action import generate_action_plan
from mom import generate_meeting_minutes
from theme import generate_pharma_themes
import colorama
from colorama import Fore, Style
from typing import TypedDict, Annotated
from langgraph.graph import StateGraph, END
from langgraph.graph.message import add_messages
from langchain_core.messages import BaseMessage

colorama.init()
load_dotenv()

class MasterAnalysisState(TypedDict):
    messages: Annotated[list[BaseMessage], add_messages]
    transcript: str
    summary: str
    action_plan: dict
    meeting_minutes: dict
    themes: dict
    results: dict

# Individual analysis functions removed - now using single parallel function

def run_parallel_analyses(state: MasterAnalysisState) -> MasterAnalysisState:
    """Run all analyses in parallel using ThreadPoolExecutor"""
    print("⚡ Running all analyses in parallel for maximum speed...")
    
    def run_analysis(analysis_func, name):
        try:
            print(f"🔄 Starting {name}...")
            result = analysis_func(state["transcript"])
            print(f"✅ Completed {name}")
            return name, result
        except Exception as e:
            print(f"❌ {name} failed: {e}")
            return name, {"error": str(e)}
    
    # Run all analyses in parallel
    with ThreadPoolExecutor(max_workers=4) as executor:
        futures = [
            executor.submit(run_analysis, generate_pharma_summary, "Summary Analysis"),
            executor.submit(run_analysis, generate_action_plan, "Action Plan Analysis"),
            executor.submit(run_analysis, generate_meeting_minutes, "Meeting Minutes Analysis"),
            executor.submit(run_analysis, generate_pharma_themes, "Theme Analysis")
        ]
        
        # Collect results
        results = {}
        for future in as_completed(futures):
            name, result = future.result()
            if name == "Summary Analysis":
                results["summary"] = result
            elif name == "Action Plan Analysis":
                results["action_plan"] = result.model_dump() if hasattr(result, 'model_dump') else result
            elif name == "Meeting Minutes Analysis":
                results["meeting_minutes"] = result.model_dump() if hasattr(result, 'model_dump') else result
            elif name == "Theme Analysis":
                results["themes"] = result
    
    print("🎉 All parallel analyses completed!")
    return {
        **state,
        **results,
        "results": results
    }

def create_master_analysis_graph() -> StateGraph:
    """Create the master LangGraph workflow that orchestrates all analyses in parallel"""
    workflow = StateGraph(MasterAnalysisState)
    
    # Add single node that runs all analyses in parallel
    workflow.add_node("parallel_analyses", run_parallel_analyses)
    
    # Set entry point
    workflow.set_entry_point("parallel_analyses")
    workflow.add_edge("parallel_analyses", END)
    
    return workflow.compile()

def format_action_plan(result):
    """Format action plan for clean display"""
    output = []
    output.append(f"{Fore.CYAN}{'='*80}{Style.RESET_ALL}")
    output.append(f"{Fore.YELLOW}📋 ACTION PLAN - EXECUTIVE SUMMARY{Style.RESET_ALL}")
    output.append(f"{Fore.CYAN}{'='*80}{Style.RESET_ALL}")
    
    # Handle both Pydantic objects and dictionaries
    if isinstance(result, dict):
        # Dictionary format (from parallel processing)
        if 'executive_summary' in result:
            output.append(result['executive_summary'])
            output.append("")
            
            # Immediate Actions
            if 'immediate_actions' in result and result['immediate_actions']:
                output.append(f"{Fore.GREEN}🚨 IMMEDIATE ACTIONS (0-2 WEEKS){Style.RESET_ALL}")
                output.append(f"{Fore.CYAN}{'-'*80}{Style.RESET_ALL}")
                for i, action in enumerate(result['immediate_actions'], 1):
                    if isinstance(action, dict):
                        output.append(f"{i}. {action.get('action', 'N/A')}")
                        output.append(f"   👤 Owner: {action.get('owner', 'N/A')}")
                        output.append(f"   ⏰ Deadline: {action.get('deadline', 'N/A')}")
                        priority = action.get('priority', {})
                        if isinstance(priority, dict) and 'value' in priority:
                            output.append(f"   🎯 Priority: {priority['value']}")
                        else:
                            output.append(f"   🎯 Priority: {priority}")
                        output.append("")
                    else:
                        output.append(f"{i}. {str(action)}")
                        output.append("")
        else:
            output.append("No executive summary available")
    elif hasattr(result, 'executive_summary'):
        # Pydantic object format
        output.append(result.executive_summary)
        output.append("")
        
        # Immediate Actions
        if hasattr(result, 'immediate_actions') and result.immediate_actions:
            output.append(f"{Fore.GREEN}🚨 IMMEDIATE ACTIONS (0-2 WEEKS){Style.RESET_ALL}")
            output.append(f"{Fore.CYAN}{'-'*80}{Style.RESET_ALL}")
            for i, action in enumerate(result.immediate_actions, 1):
                output.append(f"{i}. {action.action}")
                output.append(f"   👤 Owner: {action.owner}")
                output.append(f"   ⏰ Deadline: {action.deadline}")
                output.append(f"   🎯 Priority: {action.priority.value}")
                output.append("")
    else:
        output.append("Unable to format action plan data")
    
    return "\n".join(output)

def format_meeting_minutes(result):
    """Format meeting minutes for clean display"""
    output = []
    output.append(f"{Fore.CYAN}{'='*80}{Style.RESET_ALL}")
    output.append(f"{Fore.YELLOW}📄 MEETING MINUTES{Style.RESET_ALL}")
    output.append(f"{Fore.CYAN}{'='*80}{Style.RESET_ALL}")
    
    # Handle both Pydantic objects and dictionaries
    if isinstance(result, dict):
        # Dictionary format (from parallel processing)
        if 'meeting_header' in result:
            header = result['meeting_header']
            if isinstance(header, dict):
                output.append(f"Meeting: {header.get('title', 'N/A')}")
                output.append(f"Date: {header.get('date', 'N/A')}")
                output.append(f"Chairperson: {header.get('chairperson', 'N/A')}")
                output.append("")
                
                # Attendees
                if 'attendees' in header and header['attendees']:
                    output.append(f"{Fore.GREEN}👥 ATTENDEES:{Style.RESET_ALL}")
                    for attendee in header['attendees']:
                        if isinstance(attendee, dict):
                            name = attendee.get('name', 'N/A')
                            role = attendee.get('role', 'N/A')
                            dept = attendee.get('department', {})
                            if isinstance(dept, dict) and 'value' in dept:
                                dept_value = dept['value']
                            else:
                                dept_value = str(dept)
                            output.append(f"• {name} - {role}, {dept_value}")
                    output.append("")
        else:
            output.append("Meeting: N/A")
            output.append("Date: N/A")
            output.append("Chairperson: N/A")
            output.append("")
        
        # Key Discussion Points
        if 'discussion_points' in result and result['discussion_points']:
            output.append(f"{Fore.GREEN}💬 KEY DISCUSSION POINTS:{Style.RESET_ALL}")
            for i, point in enumerate(result['discussion_points'], 1):
                if isinstance(point, dict):
                    output.append(f"\n{i}. {point.get('topic', 'N/A')}")
                    output.append(f"   Discussed by: {point.get('discussed_by', 'N/A')}")
                    key_points = point.get('key_points', [])
                    if key_points:
                        output.append(f"   Key points:")
                        for kp in key_points[:3]:  # Show first 3 key points
                            output.append(f"     - {kp}")
                else:
                    output.append(f"\n{i}. {str(point)}")
            output.append("")
        
        # Action Items
        if 'action_items' in result and result['action_items']:
            output.append(f"{Fore.GREEN}✅ ACTION ITEMS:{Style.RESET_ALL}")
            for i, action in enumerate(result['action_items'][:5], 1):  # Show first 5 actions
                if isinstance(action, dict):
                    output.append(f"\n{i}. {action.get('action', 'N/A')}")
                    output.append(f"   Owner: {action.get('owner', 'N/A')}")
                    output.append(f"   Deadline: {action.get('deadline', 'N/A')}")
                    priority = action.get('priority', {})
                    if isinstance(priority, dict) and 'value' in priority:
                        output.append(f"   Priority: {priority['value']}")
                    else:
                        output.append(f"   Priority: {priority}")
                else:
                    output.append(f"\n{i}. {str(action)}")
    
    elif hasattr(result, 'meeting_header'):
        # Pydantic object format
        output.append(f"Meeting: {result.meeting_header.title}")
        output.append(f"Date: {result.meeting_header.date}")
        output.append(f"Chairperson: {result.meeting_header.chairperson}")
        output.append("")
        
        # Attendees
        output.append(f"{Fore.GREEN}👥 ATTENDEES:{Style.RESET_ALL}")
        for attendee in result.meeting_header.attendees:
            output.append(f"• {attendee.name} - {attendee.role}, {attendee.department.value}")
        output.append("")
        
        # Key Discussion Points
        if hasattr(result, 'discussion_points') and result.discussion_points:
            output.append(f"{Fore.GREEN}💬 KEY DISCUSSION POINTS:{Style.RESET_ALL}")
            for i, point in enumerate(result.discussion_points, 1):
                output.append(f"\n{i}. {point.topic}")
                output.append(f"   Discussed by: {point.discussed_by}")
                if point.key_points:
                    output.append(f"   Key points:")
                    for kp in point.key_points[:3]:  # Show first 3 key points
                        output.append(f"     - {kp}")
            output.append("")
        
        # Action Items
        if hasattr(result, 'action_items') and result.action_items:
            output.append(f"{Fore.GREEN}✅ ACTION ITEMS:{Style.RESET_ALL}")
            for i, action in enumerate(result.action_items[:5], 1):  # Show first 5 actions
                output.append(f"\n{i}. {action.action}")
                output.append(f"   Owner: {action.owner}")
                output.append(f"   Deadline: {action.deadline}")
                output.append(f"   Priority: {action.priority.value}")
    else:
        output.append("Unable to format meeting minutes data")
    
    return "\n".join(output)

def format_theme_analysis(result):
    """Format theme analysis for clean display"""
    if isinstance(result, dict):
        output = []
        output.append(f"{Fore.CYAN}{'='*80}{Style.RESET_ALL}")
        output.append(f"{Fore.YELLOW}🎯 STRATEGIC THEMES ANALYSIS{Style.RESET_ALL}")
        output.append(f"{Fore.CYAN}{'='*80}{Style.RESET_ALL}")
        output.append("")
        
        for i, (theme, points) in enumerate(result.items(), 1):
            output.append(f"{Fore.GREEN}THEME {i}: {theme.upper()}{Style.RESET_ALL}")
            output.append(f"{Fore.CYAN}{'-'*50}{Style.RESET_ALL}")
            for j, point in enumerate(points, 1):
                output.append(f"{j}. {point}")
            output.append("")
        
        return "\n".join(output)
    
    # Fallback for other types
    return f"Theme Analysis Results:\n{str(result)}"

def format_executive_summary(result):
    """Format executive summary for clean display"""
    if isinstance(result, str):
        output = []
        output.append(f"{Fore.CYAN}{'='*80}{Style.RESET_ALL}")
        output.append(f"{Fore.YELLOW}📊 EXECUTIVE SUMMARY{Style.RESET_ALL}")
        output.append(f"{Fore.CYAN}{'='*80}{Style.RESET_ALL}")
        output.append("")
        output.append(result)
        return "\n".join(output)
    return str(result)

def main():
    # Your transcript
    transcript = """
[00:00] Ms. Priyanka Rao (Head of Marketing):
 Morning everyone, thanks for making time. We're here to go over recent campaign performance, feedback, digital channel updates, creative work, and competitor marketing. Present are Arnav, Jyoti, Kabir, and Mehul.
[00:15] Mr. Arnav Verma (Digital Marketing Lead):
 Good morning, Priyanka. Morning team.
[00:17] Ms. Jyoti Menon (Brand Manager – Cardiovascular):
 Hi all.
[00:20] Mr. Kabir Singh (Medical Communications Specialist):
 Hello.
[00:22] Mr. Mehul Joshi (Creative / Content Lead):
 Morning everyone.
[00:25] Ms. Priyanka Rao:
 Arnav, let's start with digital campaign metrics. How are things performing?
[00:30] Mr. Arnav Verma:
 So, digital reach has improved by ~25 % month-over-month. The WhatsApp micro-learning series for cardiologists got good engagement: open rates ~62 %, click-throughs ~18 %. However, webinar attendance has dropped slightly — doctors are saying timings conflict with clinic hours. Social media content for disease awareness is doing well in metro cities, but Tier-2/3 areas lag behind in engagement.
[02:00] Ms. Jyoti Menon:
 That aligns with the brand feedback. Our cardiovascular awareness posts are resonating in big cities: the posts with clinical data visuals are being shared. But simpler posts for smaller towns need more localization. Some doctors in those areas comment that the content is too technical or uses clinical jargon.
[03:00] Mr. Mehul Joshi:
 Yes, design team noticed that too. We used infographics and diagrams, but they may be overwhelming for certain doctor profiles or clinics. We should consider simpler visuals, maybe more pictorial stories or even short videos that explain in lay terms, but still medically accurate.
[04:10] Mr. Kabir Singh:
 Also, in terms of medical-comms, there have been queries from HCPs about side-effect profiles of a competing ACE inhibitor. They want us to share published studies or comparative safety data. We need to ensure all our claims are well referenced, compliant, and easy for reps or digital channels to use.
[05:30] Ms. Priyanka Rao:
 Good point. What about compliance / content review status? Any delays?
[05:50] Mr. Arnav Verma:
 Yes. Some content is stuck in Medical-Legal-Regulatory (MLR) review. For example, the video script for the inhaler demo is awaiting sign-off for two weeks. That's slowing down posting and rep training.
[06:40] Ms. Jyoti Menon:
 Doctors in several regions mentioned they'd already seen competitor content with similar claims. If our content is delayed, we lose first-mover advantage.
[07:20] Mr. Mehul Joshi:
 We also noticed that some regional content translation quality is inconsistent. Regional language posts sometimes have errors or awkward phrasing; that lowers credibility with local doctors.
[08:10] Mr. Kabir Singh:
 Also digital feedback: doctors in small towns are preferring WhatsApp updates rather than email newsletters. The email open rates are dropping in those markets.
[09:00] Ms. Priyanka Rao:
 Let's talk competitor marketing. Any new campaigns we should watch out for?
[09:20] Mr. Arnav Verma:
 Yes. Competitor A launched a multi-channel asthma education campaign combining video, social media, and physician-led outlets. They are using video demos of inhaler use with prominent visuals. Also, competitor B is partnering with KOLs (Key Opinion Leaders) for video testimonials in YouTube and webinars.
[10:10] Ms. Jyoti Menon:
 And competitor C has started patient-awareness digital ads for hypertension management, emphasizing wellness, diet, exercise—indirectly building brand trust. Even though they can't advertise prescription meds directly to consumers, their educational campaigns are strong.
[11:10] Mr. Mehul Joshi:
 We need to monitor those closely—both message and design. Their creative is simple, emotionally resonant, and likely cheaper to produce.
[12:00] Ms. Priyanka Rao:
 How are we doing on content production capacity?
[12:15] Mr. Mehul Joshi:
 Workload is up. We have several upcoming content pieces: disease awareness infographics, video demos, regional translations, digital ads, emailers. Resource constraint in design & video editing is felt. Some items are getting delayed by 3-4 days due to rework.
[13:10] Mr. Kabir Singh:
 The rework often comes from content not anticipating compliance queries. If initial drafts included disclaimers or robust referencing, fewer rounds would be needed.
[14:00] Ms. Jyoti Menon:
 Also, feedback from sales reps: sometimes they receive promotional materials that don't align with current messaging or CPD (continuing professional development) literature. Doctors ask, "When did you last update your data?" So outdated slides are hurting more than delaying.
[15:00] Ms. Priyanka Rao:
 Let's zoom out: what about channel mix? Are we spending right across channels?
[15:20] Mr. Arnav Verma:
 We have heavy investment in digital ads (social media, search), email campaigns, webinars, and WhatsApp. But we are under-invested in local offline promotion: medical journals, local conferences, small doctor offices, posters / visual aids in clinics. In rural or semi-urban areas, offline still matters a lot.
[16:30] Ms. Jyoti Menon:
 Yes, especially for specialized brands. Also KOL engagement is proving effective but takes time. Video/live webinars help build credibility, but reach is more limited.
[17:30] Mr. Kabir Singh:
 We should also think about micro-influencers or local physician champions in smaller regions who can speak our brand's story in local contexts.
[18:20] Mr. Mehul Joshi:
 Regarding content formats: short video snippets (30-60 seconds), demo clips, reels, animated explainers are doing well. Longer formats (webinar, white paper) get less traction unless there's strong incentive (CME credit, new data).
[19:30] Ms. Priyanka Rao:
 Good. On metrics: which KPIs are giving insight?
[19:45] Mr. Arnav Verma:
 We are tracking reach, engagement (clicks, video watch time), open rates, webinar attendance, downloads of content, physician feedback, and qualitative sentiment. But we struggle measuring impact on prescriptions / Rx behavior directly. ROI attribution is fuzzy — which campaign moves prescription needle?
[20:50] Ms. Jyoti Menon:
 Also, in several regions, our CRM data is incomplete: some doctor interactions via WhatsApp or phone aren't logged properly. So our measurement has blind spots.
[21:45] Mr. Kabir Singh:
 Compliance also makes rooted measurement hard: content often gets modified or delayed, so the timing of exposure vs prescription effects mismatches.
[22:30] Mr. Mehul Joshi:
 Another metric: cost per engagement is increasing — we see rising ad spend but not linear increase in meaningful engagement (qualified doctor interest or replies).
[23:20] Ms. Priyanka Rao:
 Let's talk future campaign ideas: what should we test next?
[23:40] Mr. Arnav Verma:
 One idea: regional video series with local doctor stories – how they manage hypertension or respiratory conditions; stories humanize the data.
[24:30] Ms. Jyoti Menon:
 Maybe patient-education content that doctors can share with their patients (leaflets, short videos) to help adherence. Improves trust.
[25:20] Mr. Kabir Singh:
 Also perhaps virtual roundtables with specialists + case discussion; make them more interactive.
[26:10] Mr. Mehul Joshi:
 Creative test: lighter tone visuals vs serious clinical visuals to see which engages more in non-metro areas.
[27:00] Ms. Priyanka Rao:
 One concern: budget constraints for video production and influencer partnerships. Need to ensure spend gives us demonstrable impact.
[28:00] Mr. Arnav Verma:
 Yes. Test smaller pilot versions first before scaling.
[28:45] Ms. Jyoti Menon:
 Also ensure content consistency: messaging, tone, branding across channels so doctors get coherent impression.
[29:30] Mr. Kabir Singh:
 Don't forget regulatory / UCPMP / compliance guidelines about prescription advertising and medical claims. We must be meticulous.
[30:10] Mr. Mehul Joshi:
 We could build a content calendar with built-in compliance review checkpoints to avoid last-minute changes.
[31:00] Ms. Priyanka Rao:
 Yes, that helps. Anything else?
[31:20] Mr. Arnav Verma:
 Maybe leverage new technologies: chatbots for physician FAQs, short interactive modules, maybe AI summarization of articles to send concise summaries to doctors.
[32:10] Ms. Jyoti Menon:
 Local language podcasts or audio content for doctors who may prefer listening while traveling or in clinic waiting time.
[33:00] Mr. Kabir Singh:
 We could also explore collaboration with health-tech platforms or e-health portals for content licensing.
[33:45] Mr. Mehul Joshi:
 Design team wants earlier briefs. If we receive campaign brief earlier, we can prototype visuals and test concepts before full rollout.
[34:30] Ms. Priyanka Rao:
 Great suggestions. Let's monitor performance of ongoing campaigns, prepare a few pilot content/test formats, and reconvene after two weeks to see what's working. Thanks, team. Meeting ends.
    """
    
    # Check API key
    if not os.getenv("OPENAI_API_KEY"):
        print("❌ Error: OPENAI_API_KEY environment variable is not set!")
        print("Please set it using: set OPENAI_API_KEY=your_actual_api_key_here")
        exit(1)
    
    print(f"{Fore.CYAN}{'='*80}{Style.RESET_ALL}")
    print(f"{Fore.YELLOW}🚀 ACMEHEALTH LABS PHARMA MEETING ANALYZER - PARALLEL LANGGRAPH ORCHESTRATION{Style.RESET_ALL}")
    print(f"{Fore.CYAN}{'='*80}{Style.RESET_ALL}")
    print("Running comprehensive analysis using parallel LangGraph workflows for maximum speed...")
    print(f"{Fore.CYAN}{'='*80}{Style.RESET_ALL}")
    
    # Track overall timing
    overall_start_time = time.time()
    
    # Create and run the master analysis graph
    master_graph = create_master_analysis_graph()
    
    # Initial state
    initial_state = {
        "messages": [],
        "transcript": transcript,
        "summary": "",
        "action_plan": {},
        "meeting_minutes": {},
        "themes": {},
        "results": {}
    }
    
    # Run the master graph
    print("🔄 Starting Parallel LangGraph orchestrated analysis...")
    print("⚡ All analyses (Summary, Action Plan, Meeting Minutes, Themes) will run simultaneously...")
    final_result = master_graph.invoke(initial_state)
    
    overall_end_time = time.time()
    total_duration = overall_end_time - overall_start_time
    
    # Display execution summary
    print(f"\n{Fore.CYAN}{'='*80}{Style.RESET_ALL}")
    print(f"{Fore.YELLOW}📈 PARALLEL LANGGRAPH EXECUTION SUMMARY{Style.RESET_ALL}")
    print(f"{Fore.CYAN}{'='*80}{Style.RESET_ALL}")
    print(f"⏱️  Total execution time: {total_duration:.2f} seconds")
    print(f"🚀 Parallel LangGraph orchestration completed successfully!")
    print(f"⚡ Speed improvement: All analyses ran simultaneously instead of sequentially!")
    
    # Display detailed results
    print(f"\n{Fore.CYAN}{'='*80}{Style.RESET_ALL}")
    print(f"{Fore.YELLOW}📋 COMPREHENSIVE ANALYSIS RESULTS{Style.RESET_ALL}")
    print(f"{Fore.CYAN}{'='*80}{Style.RESET_ALL}")
    
    # Display each result with proper formatting
    results = final_result["results"]
    
    # Executive Summary
    if "summary" in results and results["summary"]:
        formatted_output = format_executive_summary(results["summary"])
        print(formatted_output)
        print(f"\n{Fore.CYAN}{'-'*80}{Style.RESET_ALL}\n")
    
    # Action Plan
    if "action_plan" in results and results["action_plan"]:
        formatted_output = format_action_plan(results["action_plan"])
        print(formatted_output)
        print(f"\n{Fore.CYAN}{'-'*80}{Style.RESET_ALL}\n")
    
    # Meeting Minutes
    if "meeting_minutes" in results and results["meeting_minutes"]:
        formatted_output = format_meeting_minutes(results["meeting_minutes"])
        print(formatted_output)
        print(f"\n{Fore.CYAN}{'-'*80}{Style.RESET_ALL}\n")
    
    # Theme Analysis
    if "themes" in results and results["themes"]:
        formatted_output = format_theme_analysis(results["themes"])
        print(formatted_output)
        print(f"\n{Fore.CYAN}{'-'*80}{Style.RESET_ALL}\n")
    
    # Final message
    print(f"{Fore.GREEN}{'='*80}{Style.RESET_ALL}")
    print(f"{Fore.GREEN}🎉 PARALLEL LANGGRAPH ANALYSIS COMPLETED SUCCESSFULLY!{Style.RESET_ALL}")
    print(f"{Fore.GREEN}{'='*80}{Style.RESET_ALL}")
    print(f"All meeting insights have been generated using parallel LangGraph workflows and are ready for review.")
    print(f"⏱️  Total processing time: {total_duration:.2f} seconds")
    print(f"⚡ Performance optimized with parallel execution!")

if __name__ == "__main__":
    main()
