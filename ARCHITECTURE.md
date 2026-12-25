#  Acmehealth Labs System Architecture

## System Overview

Acmehealth Labs is built on a modular architecture using LangGraph workflows for multi-step AI processing. The system processes pharmaceutical meeting transcripts through specialized analysis pipelines to generate strategic business insights.

## Architecture Diagram

```mermaid
graph TB
    %% Input Layer
    subgraph "📥 INPUT LAYER"
        A[Meeting Transcripts] --> B[Audio Files]
        A --> C[Text Data]
        A --> D[Meeting Records]
    end

    %% Configuration Layer
    subgraph "⚙️ CONFIGURATION LAYER"
        E[API Keys] --> F[Model Settings]
        F --> G[Parameters]
        G --> H[Environment Config]
    end

    %% Core Processing Layer
    subgraph "🧠 CORE PROCESSING LAYER"
        subgraph "LangGraph Workflows"
            I[Summary Workflow]
            J[Action Plan Workflow]
            K[Meeting Minutes Workflow]
            L[Theme Analysis Workflow]
        end
        
        subgraph "AI Processing"
            M[OpenAI GPT-4]
            N[LangChain Framework]
            O[Pydantic Models]
        end
    end

    %% Data Models Layer
    subgraph "📊 DATA MODELS LAYER"
        P[Business Impact Categories]
        Q[Priority Levels]
        R[Department Types]
        S[Performance Metrics]
    end

    %% Output Layer
    subgraph "📤 OUTPUT LAYER"
        T[Executive Summary]
        U[Action Plan]
        V[Meeting Minutes]
        W[Theme Analysis]
        X[Performance Metrics]
        Y[Strategic Insights]
    end

    %% Connections
    A --> I
    A --> J
    A --> K
    A --> L
    
    E --> M
    M --> N
    N --> O
    
    I --> T
    J --> U
    K --> V
    L --> W
    
    O --> P
    O --> Q
    O --> R
    O --> S
    
    T --> Y
    U --> Y
    V --> Y
    W --> Y
    X --> Y

    %% Styling
    classDef inputStyle fill:#e1f5fe,stroke:#01579b,stroke-width:2px
    classDef configStyle fill:#f3e5f5,stroke:#4a148c,stroke-width:2px
    classDef processStyle fill:#e8f5e8,stroke:#1b5e20,stroke-width:2px
    classDef modelStyle fill:#fff3e0,stroke:#e65100,stroke-width:2px
    classDef outputStyle fill:#fce4ec,stroke:#880e4f,stroke-width:2px

    class A,B,C,D inputStyle
    class E,F,G,H configStyle
    class I,J,K,L,M,N,O processStyle
    class P,Q,R,S modelStyle
    class T,U,V,W,X,Y outputStyle
```

## Workflow Architecture

```mermaid
graph LR
    subgraph "📋 MAIN WORKFLOW"
        A[Input Transcript] --> B[Summary Generation]
        A --> C[Action Plan Creation]
        A --> D[Meeting Minutes]
        A --> E[Theme Analysis]
        
        B --> F[Executive Summary]
        C --> G[Structured Actions]
        D --> H[Professional MOM]
        E --> I[Strategic Themes]
        
        F --> J[Final Report]
        G --> J
        H --> J
        I --> J
    end

    subgraph "🔄 SUMMARY WORKFLOW"
        K[Raw Transcript] --> L[Extract Executive Summary]
        L --> M[Analyze Performance]
        M --> N[Identify Challenges]
        N --> O[Generate Final Summary]
    end

    subgraph "📝 ACTION WORKFLOW"
        P[Raw Transcript] --> Q[Extract Immediate Actions]
        Q --> R[Identify Strategic Actions]
        R --> S[Define Departmental Actions]
        S --> T[Compile Action Plan]
    end

    subgraph "📄 MOM WORKFLOW"
        U[Raw Transcript] --> V[Create Meeting Header]
        V --> W[Extract Discussion Points]
        W --> X[Capture Decisions]
        X --> Y[Compile Final MOM]
    end

    subgraph "🎯 THEME WORKFLOW"
        Z[Raw Transcript] --> AA[Identify Strategic Themes]
        AA --> BB[Extract Sales Perspectives]
        BB --> CC[Analyze Marketing Perspectives]
        CC --> DD[Derive Business Head Insights]
        DD --> EE[Compile Theme Analysis]
    end

    classDef workflowStyle fill:#e3f2fd,stroke:#0277bd,stroke-width:2px
    classDef processStyle fill:#f1f8e9,stroke:#33691e,stroke-width:2px

    class A,B,C,D,E,F,G,H,I,J workflowStyle
    class K,L,M,N,O,P,Q,R,S,T,U,V,W,X,Y,Z,AA,BB,CC,DD,EE processStyle
```

## Data Flow Architecture

```mermaid
sequenceDiagram
    participant User
    participant Main
    participant Summary
    participant Action
    participant MOM
    participant Theme
    participant OpenAI
    participant Output

    User->>Main: Provide Transcript
    Main->>Summary: Generate Summary
    Summary->>OpenAI: Process Transcript
    OpenAI-->>Summary: AI Analysis
    Summary-->>Main: Executive Summary
    
    Main->>Action: Generate Action Plan
    Action->>OpenAI: Process Transcript
    OpenAI-->>Action: AI Analysis
    Action-->>Main: Action Plan
    
    Main->>MOM: Generate Minutes
    MOM->>OpenAI: Process Transcript
    OpenAI-->>MOM: AI Analysis
    MOM-->>Main: Meeting Minutes
    
    Main->>Theme: Generate Theme Analysis
    Theme->>OpenAI: Process Transcript
    OpenAI-->>Theme: AI Analysis
    Theme-->>Main: Theme Analysis
    
    Main->>Output: Compile Results
    Output-->>User: Final Report
```

## Component Architecture

```mermaid
graph TB
    subgraph "🏗️ COMPONENT ARCHITECTURE"
        subgraph "Core Modules"
            A[main.py<br/>Orchestrator]
            B[summary.py<br/>Executive Analysis]
            C[action.py<br/>Action Planning]
            D[mom.py<br/>Meeting Minutes]
            E[theme.py<br/>Theme Analysis]
        end
        
        subgraph "Data Models"
            F[Pydantic Models]
            G[Business Impact]
            H[Priority Levels]
            I[Department Types]
        end
        
        subgraph "External Services"
            J[OpenAI API]
            K[LangChain]
            L[LangGraph]
        end
        
        subgraph "Configuration"
            M[Environment Variables]
            N[API Keys]
            O[Model Settings]
        end
    end

    A --> B
    A --> C
    A --> D
    A --> E
    
    B --> F
    C --> F
    D --> F
    E --> F
    
    F --> G
    F --> H
    F --> I
    
    B --> J
    C --> J
    D --> J
    E --> J
    
    J --> K
    K --> L
    
    M --> N
    N --> O
    O --> J

    classDef moduleStyle fill:#e8f5e8,stroke:#2e7d32,stroke-width:2px
    classDef modelStyle fill:#fff3e0,stroke:#f57c00,stroke-width:2px
    classDef serviceStyle fill:#e3f2fd,stroke:#1976d2,stroke-width:2px
    classDef configStyle fill:#f3e5f5,stroke:#7b1fa2,stroke-width:2px

    class A,B,C,D,E moduleStyle
    class F,G,H,I modelStyle
    class J,K,L serviceStyle
    class M,N,O configStyle
```

## Technology Stack

### Core Technologies
- **Python 3.8+**: Primary programming language
- **LangGraph**: Multi-step AI workflow orchestration
- **LangChain**: LLM application framework
- **OpenAI GPT-4**: Large language model for analysis
- **Pydantic**: Data validation and serialization

### Supporting Libraries
- **FastAPI**: Web framework for API development
- **Uvicorn**: ASGI server for production deployment
- **Python-dotenv**: Environment variable management

## Key Features

### 1. Modular Design
- Each analysis type has its own dedicated module
- Independent workflows for different analysis types
- Easy to extend and modify individual components

### 2. Structured Data Processing
- Pydantic models ensure data consistency
- Type validation and serialization
- Clear data schemas for all outputs

### 3. AI-Powered Analysis
- GPT-4 integration for sophisticated analysis
- Specialized prompts for pharmaceutical industry
- Multi-step processing for comprehensive insights

### 4. Business Intelligence Focus
- Revenue impact analysis
- Market share implications
- Competitive positioning insights
- Strategic opportunity identification

## Performance Considerations

### Scalability
- Modular architecture allows horizontal scaling
- Independent workflows can be processed in parallel
- Caching mechanisms for repeated analysis

### Reliability
- Error handling and fallback mechanisms
- Robust API integration with retry logic
- Data validation at multiple levels

### Security
- Environment variable configuration
- API key management
- Input validation and sanitization

## Future Architecture Enhancements

### Planned Improvements
- **Microservices Architecture**: Break down into independent services
- **Message Queue Integration**: Asynchronous processing capabilities
- **Database Integration**: Persistent storage for analysis results
- **API Gateway**: Centralized API management
- **Monitoring & Logging**: Comprehensive observability

### Scalability Roadmap
- **Containerization**: Docker deployment support
- **Kubernetes**: Container orchestration
- **Load Balancing**: Distributed processing
- **Caching Layer**: Redis integration for performance
- **CDN Integration**: Global content delivery

---

*This architecture is designed to be scalable, maintainable, and focused on delivering high-quality pharmaceutical business intelligence through AI-powered analysis.*
