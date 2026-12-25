# 🎨 Acmehealth Labs System Architecture Diagrams

## Visual System Overview

```
┌─────────────────────────────────────────────────────────────────────────────────┐
│                           ACMEHEALTH LABS SYSTEM ARCHITECTURE                       │
├─────────────────────────────────────────────────────────────────────────────────┤
│                                                                                 │
│  ┌─────────────────┐                                                           │
│  │   INPUT LAYER   │                                                           │
│  │                 │                                                           │
│  │ 📄 Transcripts  │                                                           │
│  │ 🎵 Audio Files  │                                                           │
│  │ 📝 Text Data    │                                                           │
│  │ 📊 Meeting Data │                                                           │
│  └─────────────────┘                                                           │
│           │                                                                     │
│           ▼                                                                     │
│  ┌─────────────────────────────────────────────────────────────────────────┐   │
│  │                        CORE PROCESSING LAYER                           │   │
│  │                                                                         │   │
│  │  ┌─────────────────┐  ┌─────────────────┐  ┌─────────────────┐        │   │
│  │  │  SUMMARY        │  │  ACTION PLAN    │  │  MEETING        │        │   │
│  │  │  WORKFLOW       │  │  WORKFLOW       │  │  MINUTES        │        │   │
│  │  │                 │  │                 │  │  WORKFLOW       │        │   │
│  │  │ • Executive     │  │ • Immediate     │  │ • Header        │        │   │
│  │  │   Summary       │  │   Actions       │  │ • Discussion    │        │   │
│  │  │ • Performance   │  │ • Strategic     │  │ • Decisions     │        │   │
│  │  │   Metrics       │  │   Initiatives   │  │ • Compilation   │        │   │
│  │  │ • Challenges    │  │ • Departmental  │  │                 │        │   │
│  │  │   & Opportunities│  │   Actions      │  │                 │        │   │
│  │  └─────────────────┘  └─────────────────┘  └─────────────────┘        │   │
│  │                                                                         │   │
│  │  ┌─────────────────┐  ┌─────────────────┐  ┌─────────────────┐        │   │
│  │  │  THEME          │  │  AI PROCESSING  │  │  DATA MODELS    │        │   │
│  │  │  ANALYSIS       │  │                 │  │                 │        │   │
│  │  │  WORKFLOW       │  │ • OpenAI GPT-4  │  │ • Pydantic      │        │   │
│  │  │                 │  │ • LangChain     │  │   Models        │        │   │
│  │  │ • Strategic     │  │ • LangGraph     │  │ • Business      │        │   │
│  │  │   Themes        │  │ • Workflows     │  │   Impact        │        │   │
│  │  │ • Sales         │  │                 │  │ • Priority      │        │   │
│  │  │   Perspectives  │  │                 │  │   Levels        │        │   │
│  │  │ • Marketing     │  │                 │  │ • Department    │        │   │
│  │  │   Perspectives  │  │                 │  │   Types         │        │   │
│  │  │ • Business      │  │                 │  │                 │        │   │
│  │  │   Head Insights │  │                 │  │                 │        │   │
│  │  └─────────────────┘  └─────────────────┘  └─────────────────┘        │   │
│  └─────────────────────────────────────────────────────────────────────────┘   │
│           │                                                                     │
│           ▼                                                                     │
│  ┌─────────────────────────────────────────────────────────────────────────┐   │
│  │                           OUTPUT LAYER                                 │   │
│  │                                                                         │   │
│  │  ┌─────────────┐ ┌─────────────┐ ┌─────────────┐ ┌─────────────┐     │   │
│  │  │ Executive   │ │ Action      │ │ Meeting     │ │ Theme       │     │   │
│  │  │ Summary     │ │ Plan        │ │ Minutes     │ │ Analysis    │     │   │
│  │  │             │ │             │ │             │ │             │     │   │
│  │  │ • Business  │ │ • Immediate │ │ • Header    │ │ • Strategic │     │   │
│  │  │   Overview  │ │   Actions   │ │ • Discussion│ │   Themes    │     │   │
│  │  │ • Key       │ │ • Strategic │ │ • Decisions │ │ • Sales     │     │   │
│  │  │   Metrics   │ │   Actions   │ │ • Follow-up │ │   Insights  │     │   │
│  │  │ • Strategic │ │ • Ownership │ │ • Timeline  │ │ • Marketing │     │   │
│  │  │   Insights  │ │ • Timeline  │ │             │ │   Insights  │     │   │
│  │  └─────────────┘ └─────────────┘ └─────────────┘ └─────────────┘     │   │
│  │                                                                         │   │
│  │  ┌─────────────┐ ┌─────────────┐ ┌─────────────┐ ┌─────────────┐     │   │
│  │  │ Performance │ │ Strategic   │ │ Business    │ │ Risk        │     │   │
│  │  │ Metrics     │ │ Insights    │ │ Impact      │ │ Assessment  │     │   │
│  │  │             │ │             │ │ Analysis    │ │             │     │   │
│  │  │ • ROI       │ │ • Market    │ │ • Revenue   │ │ • Compliance│     │   │
│  │  │ • Engagement│ │   Share     │ │ • Cost      │ │ • Market    │     │   │
│  │  │ • Conversion│ │ • Competitive│ │ • Investment│ │ • Operational│     │   │
│  │  │ • Regional  │ │   Position  │ │ • Timeline  │ │ • Financial │     │   │
│  │  └─────────────┘ └─────────────┘ └─────────────┘ └─────────────┘     │   │
│  └─────────────────────────────────────────────────────────────────────────┘   │
└─────────────────────────────────────────────────────────────────────────────────┘
```

## Workflow Process Flow

```
┌─────────────────────────────────────────────────────────────────────────────────┐
│                            WORKFLOW PROCESS FLOW                               │
├─────────────────────────────────────────────────────────────────────────────────┤
│                                                                                 │
│  📥 INPUT TRANSCRIPT                                                           │
│           │                                                                     │
│           ▼                                                                     │
│  ┌─────────────────────────────────────────────────────────────────────────┐   │
│  │                        MAIN ORCHESTRATOR                               │   │
│  │                              main.py                                   │   │
│  └─────────────────────────────────────────────────────────────────────────┘   │
│           │                                                                     │
│           ├─────────────────────────────────────────────────────────────────┐   │
│           │                                                                 │   │
│           ▼                                                                 ▼   │
│  ┌─────────────────┐  ┌─────────────────┐  ┌─────────────────┐  ┌─────────────┐ │
│  │   SUMMARY       │  │   ACTION        │  │   MEETING       │  │   THEME     │ │
│  │   WORKFLOW      │  │   WORKFLOW      │  │   WORKFLOW      │  │   WORKFLOW  │ │
│  │                 │  │                 │  │                 │  │             │ │
│  │ 1. Extract      │  │ 1. Extract      │  │ 1. Create       │  │ 1. Identify │ │
│  │    Executive    │  │    Immediate    │  │    Meeting      │  │    Strategic│ │
│  │    Summary      │  │    Actions      │  │    Header       │  │    Themes   │ │
│  │                 │  │                 │  │                 │  │             │ │
│  │ 2. Analyze      │  │ 2. Identify     │  │ 2. Extract      │  │ 2. Extract  │ │
│  │    Performance  │  │    Strategic    │  │    Discussion   │  │    Sales    │ │
│  │    Highlights   │  │    Actions      │  │    Points       │  │    Perspectives│ │
│  │                 │  │                 │  │                 │  │             │ │
│  │ 3. Identify     │  │ 3. Define       │  │ 3. Capture      │  │ 3. Analyze  │ │
│  │    Challenges   │  │    Departmental │  │    Decisions    │  │    Marketing│ │
│  │    & Opportunities│  │    Actions     │  │    Made         │  │    Perspectives│ │
│  │                 │  │                 │  │                 │  │             │ │
│  │ 4. Generate     │  │ 4. Compile      │  │ 4. Compile      │  │ 4. Derive   │ │
│  │    Final        │  │    Action       │  │    Final        │  │    Business │ │
│  │    Summary      │  │    Plan         │  │    MOM          │  │    Head     │ │
│  │                 │  │                 │  │                 │  │    Insights │ │
│  └─────────────────┘  └─────────────────┘  └─────────────────┘  └─────────────┘ │
│           │                                                                     │
│           └─────────────────────────────────────────────────────────────────┘   │
│           │                                                                     │
│           ▼                                                                     │
│  ┌─────────────────────────────────────────────────────────────────────────┐   │
│  │                        FINAL OUTPUT COMPILATION                        │   │
│  │                                                                         │   │
│  │  • Executive Summary with Performance Metrics                          │   │
│  │  • Structured Action Plan with Ownership & Timeline                    │   │
│  │  • Professional Meeting Minutes with Discussion Points                 │   │
│  │  • Comprehensive Theme Analysis with Strategic Insights                │   │
│  │  • Business Impact Assessment & Risk Analysis                          │   │
│  └─────────────────────────────────────────────────────────────────────────┘   │
└─────────────────────────────────────────────────────────────────────────────────┘
```

## Data Model Architecture

```
┌─────────────────────────────────────────────────────────────────────────────────┐
│                            DATA MODEL ARCHITECTURE                             │
├─────────────────────────────────────────────────────────────────────────────────┤
│                                                                                 │
│  ┌─────────────────────────────────────────────────────────────────────────┐   │
│  │                           PYDANTIC MODELS                              │   │
│  │                                                                         │   │
│  │  ┌─────────────────┐  ┌─────────────────┐  ┌─────────────────┐        │   │
│  │  │ Executive       │  │ Action          │  │ Meeting         │        │   │
│  │  │ Summary         │  │ Item            │  │ Participant     │        │   │
│  │  │                 │  │                 │  │                 │        │   │
│  │  │ • overall_      │  │ • action        │  │ • name          │        │   │
│  │  │   performance   │  │ • owner         │  │ • role          │        │   │
│  │  │ • key_          │  │ • deadline      │  │ • department    │        │   │
│  │  │   achievements  │  │ • business_     │  │ • email         │        │   │
│  │  │ • critical_     │  │   impact        │  │                 │        │   │
│  │  │   challenges    │  │ • priority      │  │                 │        │   │
│  │  │ • strategic_    │  │ • success_      │  │                 │        │   │
│  │  │   opportunities │  │   metrics       │  │                 │        │   │
│  │  │ • financial_    │  │ • department    │  │                 │        │   │
│  │  │   impact        │  │ • investment_   │  │                 │        │   │
│  │  │ • recommendations│  │   required      │  │                 │        │   │
│  │  └─────────────────┘  └─────────────────┘  └─────────────────┘        │   │
│  │                                                                         │   │
│  │  ┌─────────────────┐  ┌─────────────────┐  ┌─────────────────┐        │   │
│  │  │ Performance     │  │ Strategic       │  │ Discussion      │        │   │
│  │  │ Metrics         │  │ Theme           │  │ Point           │        │   │
│  │  │                 │  │                 │  │                 │        │   │
│  │  │ • campaign_roi  │  │ • theme_name    │  │ • topic         │        │   │
│  │  │ • hcp_          │  │ • description   │  │ • discussed_by  │        │   │
│  │  │   engagement_   │  │ • significance  │  │ • key_points    │        │   │
│  │  │   rate          │  │ • examples      │  │ • concerns_     │        │   │
│  │  │ • conversion_   │  │ • business_     │  │   raised        │        │   │
│  │  │   rate          │  │   implications  │  │ • business_     │        │   │
│  │  │ • market_share  │  │ • action_       │  │   impact        │        │   │
│  │  │ • cost_per_     │  │   priority      │  │ • follow_up_    │        │   │
│  │  │   acquisition   │  │ • revenue_      │  │   required      │        │   │
│  │  │ • regional_     │  │   impact        │  │ • follow_up_    │        │   │
│  │  │   performance   │  │ • competitive_  │  │   actions       │        │   │
│  │  └─────────────────┘  │   advantage     │  └─────────────────┘        │   │
│  │                      └─────────────────┘                             │   │
│  └─────────────────────────────────────────────────────────────────────────┘   │
│                                                                                 │
│  ┌─────────────────────────────────────────────────────────────────────────┐   │
│  │                           ENUMERATION TYPES                            │   │
│  │                                                                         │   │
│  │  ┌─────────────────┐  ┌─────────────────┐  ┌─────────────────┐        │   │
│  │  │ Priority        │  │ Business        │  │ Department      │        │   │
│  │  │ Level           │  │ Impact          │  │ Type            │        │   │
│  │  │                 │  │                 │  │                 │        │   │
│  │  │ • HIGH          │  │ • REVENUE       │  │ • SALES         │        │   │
│  │  │ • MEDIUM        │  │ • MARKET_SHARE  │  │ • MARKETING     │        │   │
│  │  │ • LOW           │  │ • BRAND         │  │ • CREATIVE      │        │   │
│  │  │                 │  │ • COMPETITIVE   │  │ • MEDICAL       │        │   │
│  │  │                 │  │ • OPERATIONAL   │  │ • OPERATIONS    │        │   │
│  │  │                 │  │ • REGULATORY    │  │ • REGULATORY    │        │   │
│  │  │                 │  │                 │  │ • QA            │        │   │
│  │  │                 │  │                 │  │ • LEADERSHIP    │        │   │
│  │  └─────────────────┘  └─────────────────┘  └─────────────────┘        │   │
│  └─────────────────────────────────────────────────────────────────────────┘   │
└─────────────────────────────────────────────────────────────────────────────────┘
```

## Technology Integration Flow

```
┌─────────────────────────────────────────────────────────────────────────────────┐
│                         TECHNOLOGY INTEGRATION FLOW                            │
├─────────────────────────────────────────────────────────────────────────────────┤
│                                                                                 │
│  ┌─────────────────┐                                                           │
│  │   USER INPUT    │                                                           │
│  │                 │                                                           │
│  │ 📄 Transcript   │                                                           │
│  └─────────────────┘                                                           │
│           │                                                                     │
│           ▼                                                                     │
│  ┌─────────────────────────────────────────────────────────────────────────┐   │
│  │                        PYTHON APPLICATION                              │   │
│  │                                                                         │   │
│  │  ┌─────────────────┐  ┌─────────────────┐  ┌─────────────────┐        │   │
│  │  │ LangGraph       │  │ LangChain       │  │ Pydantic        │        │   │
│  │  │                 │  │                 │  │                 │        │   │
│  │  │ • Workflow      │  │ • LLM           │  │ • Data          │        │   │
│  │  │   Orchestration │  │   Integration   │  │   Validation    │        │   │
│  │  │ • State         │  │ • Message       │  │ • Serialization │        │   │
│  │  │   Management    │  │   Handling      │  │ • Type Safety   │        │   │
│  │  │ • Multi-step    │  │ • Prompt        │  │ • Documentation │        │   │
│  │  │   Processing    │  │   Engineering   │  │                 │        │   │
│  │  └─────────────────┘  └─────────────────┘  └─────────────────┘        │   │
│  └─────────────────────────────────────────────────────────────────────────┘   │
│           │                                                                     │
│           ▼                                                                     │
│  ┌─────────────────────────────────────────────────────────────────────────┐   │
│  │                        EXTERNAL SERVICES                               │   │
│  │                                                                         │   │
│  │  ┌─────────────────┐  ┌─────────────────┐  ┌─────────────────┐        │   │
│  │  │ OpenAI API      │  │ Environment     │  │ Configuration   │        │   │
│  │  │                 │  │ Variables       │  │ Management      │        │   │
│  │  │ • GPT-4 Model   │  │                 │  │                 │        │   │
│  │  │ • Chat          │  │ • API Keys      │  │ • Model         │        │   │
│  │  │   Completion    │  │ • Settings      │  │   Parameters    │        │   │
│  │  │ • Function      │  │ • Secrets       │  │ • Environment   │        │   │
│  │  │   Calling       │  │ • Configuration │  │   Settings      │        │   │
│  │  │ • Rate          │  │                 │  │ • Deployment    │        │   │
│  │  │   Limiting      │  │                 │  │   Config        │        │   │
│  │  └─────────────────┘  └─────────────────┘  └─────────────────┘        │   │
│  └─────────────────────────────────────────────────────────────────────────┘   │
│           │                                                                     │
│           ▼                                                                     │
│  ┌─────────────────────────────────────────────────────────────────────────┐   │
│  │                        OUTPUT GENERATION                               │   │
│  │                                                                         │   │
│  │  ┌─────────────────┐  ┌─────────────────┐  ┌─────────────────┐        │   │
│  │  │ Structured      │  │ Business        │  │ Strategic       │        │   │
│  │  │ Data            │  │ Intelligence    │  │ Insights        │        │   │
│  │  │                 │  │                 │  │                 │        │   │
│  │  │ • JSON          │  │ • Performance   │  │ • Market        │        │   │
│  │  │   Format        │  │   Metrics       │  │   Analysis      │        │   │
│  │  │ • Type          │  │ • ROI           │  │ • Competitive   │        │   │
│  │  │   Safety        │  │   Analysis      │  │   Intelligence  │        │   │
│  │  │ • Validation    │  │ • Risk          │  │ • Growth        │        │   │
│  │  │ • Serialization │  │   Assessment    │  │   Opportunities │        │   │
│  │  │                 │  │ • Action        │  │ • Strategic     │        │   │
│  │  │                 │  │   Planning      │  │   Recommendations│        │   │
│  │  └─────────────────┘  └─────────────────┘  └─────────────────┘        │   │
│  └─────────────────────────────────────────────────────────────────────────┘   │
└─────────────────────────────────────────────────────────────────────────────────┘
```

## Key Architectural Principles

### 1. **Modularity**
- Each analysis type is self-contained
- Independent workflows for different purposes
- Easy to extend and modify

### 2. **Scalability**
- Horizontal scaling through modular design
- Parallel processing capabilities
- Efficient resource utilization

### 3. **Reliability**
- Error handling and fallback mechanisms
- Data validation at multiple levels
- Robust API integration

### 4. **Maintainability**
- Clear separation of concerns
- Well-documented code structure
- Type safety with Pydantic models

### 5. **Performance**
- Optimized AI processing workflows
- Efficient data structures
- Minimal redundancy

---

*This architecture provides a solid foundation for pharmaceutical meeting analysis with room for future enhancements and scaling.*
