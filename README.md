# 🏥 Acmehealth Labs - Pharmaceutical Meeting Analysis System

> **Sanitised reference implementation.** This is a public copy of a private client project. Client, product and people names, hosts, keys and all data are replaced with made-up values; no client data, screenshots or source files are included. Git history starts fresh.


## 📋 Table of Contents
- [Overview](#overview)
- [Features](#features)
- [System Architecture](#system-architecture)
- [Installation](#installation)
- [Configuration](#configuration)
- [Usage](#usage)
- [API Documentation](#api-documentation)
- [Project Structure](#project-structure)
- [Dependencies](#dependencies)
- [Contributing](#contributing)
- [License](#license)

## 🎯 Overview

**Acmehealth Labs** is an advanced AI-powered pharmaceutical meeting analysis system designed to extract strategic insights from pharmaceutical company meetings. The system uses LangGraph workflows and OpenAI's GPT-4 to provide comprehensive analysis including executive summaries, action plans, meeting minutes, and theme-based analysis.

### 🎯 Key Objectives
- **Strategic Analysis**: Extract business-critical insights from pharma meetings
- **Action Planning**: Generate structured action items with clear ownership and timelines
- **Meeting Documentation**: Create professional meeting minutes and summaries
- **Theme Analysis**: Identify strategic themes across different organizational perspectives
- **Business Intelligence**: Provide actionable insights for C-suite executives

## ✨ Features

### 🔍 **Multi-Dimensional Analysis**
- **Executive Summary**: Strategic business overview with key achievements and challenges
- **Action Plan Generation**: Immediate and strategic actions with clear ownership
- **Meeting Minutes**: Professional documentation with structured discussion points
- **Theme Analysis**: Cross-functional perspective analysis (Sales, Marketing, Business Head)

### 🏗️ **Advanced Architecture**
- **LangGraph Workflows**: Multi-step AI processing pipelines
- **Pydantic Models**: Structured data validation and serialization
- **Modular Design**: Separate modules for different analysis types
- **Error Handling**: Robust error management and fallback mechanisms

### 📊 **Business Intelligence**
- **Performance Metrics**: ROI, engagement rates, conversion metrics
- **Strategic Insights**: Competitive positioning and market opportunities
- **Risk Assessment**: Business impact analysis and mitigation strategies
- **Resource Planning**: Budget allocation and investment recommendations

## 🏗️ System Architecture

The system follows a modular architecture with specialized workflows for different analysis types:

```
┌─────────────────────────────────────────────────────────────────┐
│                    ACMEHEALTH LABS SYSTEM ARCHITECTURE              │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│  ┌─────────────────┐    ┌─────────────────────────────────────┐ │
│  │   INPUT LAYER   │    │           CORE PROCESSING           │ │
│  │                 │    │                                     │ │
│  │ • Meeting       │───▶│  ┌─────────────────────────────────┐│ │
│  │   Transcripts   │    │  │        LangGraph Workflows      ││ │
│  │ • Audio Files   │    │  │                                 ││ │
│  │ • Text Data     │    │  │  ┌─────────┐ ┌─────────┐       ││ │
│  └─────────────────┘    │  │  │Summary  │ │Action   │       ││ │
│                         │  │  │Workflow │ │Workflow │       ││ │
│  ┌─────────────────┐    │  │  └─────────┘ └─────────┘       ││ │
│  │  CONFIGURATION  │    │  │                                 ││ │
│  │                 │    │  │  ┌─────────┐ ┌─────────┐       ││ │
│  │ • API Keys      │───▶│  │  │Meeting  │ │Theme    │       ││ │
│  │ • Model Settings│    │  │  │Minutes  │ │Analysis │       ││ │
│  │ • Parameters    │    │  │  │Workflow │ │Workflow │       ││ │
│  └─────────────────┘    │  │  └─────────┘ └─────────┘       ││ │
│                         │  └─────────────────────────────────┘│ │
│                         └─────────────────────────────────────┘ │
│                                                                 │
│  ┌─────────────────────────────────────────────────────────────┐ │
│  │                    OUTPUT LAYER                             │ │
│  │                                                             │ │
│  │  ┌─────────────┐ ┌─────────────┐ ┌─────────────┐          │ │
│  │  │ Executive   │ │ Action      │ │ Meeting     │          │ │
│  │  │ Summary     │ │ Plan        │ │ Minutes     │          │ │
│  │  └─────────────┘ └─────────────┘ └─────────────┘          │ │
│  │                                                             │ │
│  │  ┌─────────────┐ ┌─────────────┐ ┌─────────────┐          │ │
│  │  │ Theme       │ │ Performance │ │ Strategic   │          │ │
│  │  │ Analysis    │ │ Metrics     │ │ Insights    │          │ │
│  │  └─────────────┘ └─────────────┘ └─────────────┘          │ │
│  └─────────────────────────────────────────────────────────────┘ │
│                                                                 │
│  ┌─────────────────────────────────────────────────────────────┐ │
│  │                   DATA MODELS                               │ │
│  │                                                             │ │
│  │  • Pydantic Models for structured data validation          │ │
│  │  • Business Impact Categories (Revenue, Market Share, etc) │ │
│  │  • Priority Levels (High, Medium, Low)                     │ │
│  │  • Department Types (Sales, Marketing, Operations, etc)    │ │
│  └─────────────────────────────────────────────────────────────┘ │
└─────────────────────────────────────────────────────────────────┘
```

## 🚀 Installation

### Prerequisites
- Python 3.8 or higher
- OpenAI API key
- Git (for cloning the repository)

### Step 1: Clone the Repository
```bash
git clone https://github.com/your-username/acmehealth-labs.git
cd acmehealth-labs
```

### Step 2: Create Virtual Environment
```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate
```

### Step 3: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 4: Environment Configuration
Create a `.env` file in the project root:
```bash
# .env file
OPENAI_API_KEY=your_openai_api_key_here
```

Or set the environment variable directly:
```bash
# Windows
set OPENAI_API_KEY=your_openai_api_key_here

# macOS/Linux
export OPENAI_API_KEY=your_openai_api_key_here
```

## ⚙️ Configuration

### API Configuration
The system requires an OpenAI API key for GPT-4 access. Configure it using one of these methods:

1. **Environment Variable** (Recommended):
   ```bash
   export OPENAI_API_KEY="your-api-key-here"
   ```

2. **Direct Configuration**:
   Modify the API key in the code files (not recommended for production)

### Model Settings
Default model configuration:
- **Model**: `gpt-4.1`
- **Temperature**: Default (varies by use case)
- **Max Tokens**: Auto-determined by OpenAI

## 📖 Usage

### Basic Usage

#### 1. Run the Main Analysis
```bash
python main.py
```

This will process the sample transcript and generate all analysis types.

#### 2. Individual Module Usage

**Executive Summary Generation:**
```python
from summary import generate_pharma_summary

transcript = "Your meeting transcript here..."
summary = generate_pharma_summary(transcript)
print(summary)
```

**Action Plan Generation:**
```python
from action import generate_action_plan

action_plan = generate_action_plan(transcript)
print(action_plan)
```

**Meeting Minutes Generation:**
```python
from mom import generate_meeting_minutes

minutes = generate_meeting_minutes(transcript)
print(minutes)
```

**Theme Analysis:**
```python
from theme import generate_theme_analysis

theme_analysis = generate_theme_analysis(transcript)
print(theme_analysis)
```

### Advanced Usage

#### Custom Transcript Processing
```python
import os
from main import display_structured_data

# Your custom transcript
custom_transcript = """
[00:00] Dr. John Smith (CEO):
Welcome to our quarterly review meeting...

[00:05] Ms. Jane Doe (CMO):
Our marketing campaigns have shown...
"""

# Generate analysis
summary = generate_pharma_summary(custom_transcript)
action_plan = generate_action_plan(custom_transcript)

# Display structured data
if hasattr(summary, 'executive_summary_model'):
    display_structured_data(summary.executive_summary_model, "EXECUTIVE SUMMARY")
```

## 📚 API Documentation

### Core Functions

#### `generate_pharma_summary(transcript: str) -> str`
Generates a comprehensive executive summary with business insights.

**Parameters:**
- `transcript` (str): Meeting transcript text

**Returns:**
- `str`: Executive summary with performance metrics and strategic insights

**Example:**
```python
summary = generate_pharma_summary(transcript)
```

#### `generate_action_plan(transcript: str) -> str`
Creates structured action plans with ownership and timelines.

**Parameters:**
- `transcript` (str): Meeting transcript text

**Returns:**
- `str`: Action plan with immediate and strategic actions

#### `generate_meeting_minutes(transcript: str) -> str`
Generates professional meeting minutes with structured discussion points.

**Parameters:**
- `transcript` (str): Meeting transcript text

**Returns:**
- `str`: Formatted meeting minutes

#### `generate_theme_analysis(transcript: str) -> str`
Performs cross-functional theme analysis from different perspectives.

**Parameters:**
- `transcript` (str): Meeting transcript text

**Returns:**
- `str`: Theme analysis with strategic insights

### Data Models

#### Business Impact Categories
```python
class BusinessImpact(str, Enum):
    REVENUE = "Revenue"
    MARKET_SHARE = "Market Share"
    BRAND = "Brand"
    COMPETITIVE = "Competitive"
    OPERATIONAL = "Operational"
    REGULATORY = "Regulatory"
```

#### Priority Levels
```python
class PriorityLevel(str, Enum):
    HIGH = "High"
    MEDIUM = "Medium"
    LOW = "Low"
```

#### Department Types
```python
class DepartmentType(str, Enum):
    SALES = "Sales"
    MARKETING = "Marketing"
    CREATIVE = "Creative"
    MEDICAL = "Medical"
    OPERATIONS = "Operations"
    REGULATORY = "Regulatory"
    QA = "QA"
    LEADERSHIP = "Leadership"
```

## 📁 Project Structure

```
acmehealth-labs/
├── main.py                 # Main application entry point
├── summary.py             # Executive summary generation
├── action.py              # Action plan generation
├── mom.py                 # Meeting minutes generation
├── theme.py               # Theme analysis generation
├── test.py                # Test file with sample transcript
├── requirements.txt       # Python dependencies
├── README.md             # This documentation file
├── .env                  # Environment variables (create this)
└── venv/                 # Virtual environment directory
```

### File Descriptions

- **`main.py`**: Orchestrates all analysis workflows and displays results
- **`summary.py`**: Handles executive summary generation with performance metrics
- **`action.py`**: Creates structured action plans with ownership and timelines
- **`mom.py`**: Generates professional meeting minutes and documentation
- **`theme.py`**: Performs cross-functional theme analysis
- **`test.py`**: Contains sample transcript for testing
- **`requirements.txt`**: Lists all Python package dependencies

## 📦 Dependencies

### Core Dependencies
- **langgraph**: Multi-step AI workflow orchestration
- **langchain**: LLM application framework
- **langchain_openai**: OpenAI integration for LangChain
- **pydantic**: Data validation and serialization
- **openai**: Direct OpenAI API access

### Development Dependencies
- **fastapi**: Web framework for API development
- **uvicorn**: ASGI server for FastAPI applications

### Installation Commands
```bash
# Core dependencies
pip install langgraph langchain langchain_openai pydantic

# Development dependencies
pip install fastapi[all] uvicorn

# Or install all at once
pip install -r requirements.txt
```

## 🔧 Development

### Setting Up Development Environment
```bash
# Clone repository
git clone https://github.com/your-username/acmehealth-labs.git
cd acmehealth-labs

# Create virtual environment
python -m venv venv
source venv/bin/activate  # or venv\Scripts\activate on Windows

# Install dependencies
pip install -r requirements.txt

# Set up environment variables
cp .env.example .env
# Edit .env with your API keys
```

### Running Tests
```bash
# Run the test file
python test.py

# Run main application
python main.py
```

### Code Structure Guidelines
- Each analysis type has its own module
- Use Pydantic models for data validation
- Implement error handling for API calls
- Follow PEP 8 style guidelines
- Add type hints for all functions

## 🚀 Deployment

### Local Deployment
```bash
# Run the application
python main.py
```

### Production Deployment
For production deployment, consider:
- Using environment variables for configuration
- Implementing proper logging
- Adding rate limiting for API calls
- Setting up monitoring and alerting
- Using a proper web server (FastAPI + Uvicorn)


### Common Issues

**1. API Key Not Found**
```
Error: OPENAI_API_KEY environment variable is not set!
```
**Solution**: Set your OpenAI API key as an environment variable or in a `.env` file.

**2. Import Errors**
```
ModuleNotFoundError: No module named 'langchain'
```
**Solution**: Install dependencies using `pip install -r requirements.txt`

**3. Rate Limiting**
```
Rate limit exceeded
```
**Solution**: Wait before making additional API calls or upgrade your OpenAI plan.


## 🔮 Future Enhancements

### Planned Features
- **Web Interface**: User-friendly web application
- **Audio Processing**: Direct audio file transcription
- **Multi-language Support**: Analysis in multiple languages
- **Custom Templates**: Configurable analysis templates
- **Integration APIs**: Connect with CRM and project management tools
- **Real-time Analysis**: Live meeting analysis capabilities
- **Advanced Analytics**: Dashboard with visualizations
- **Export Options**: PDF, Word, and Excel export formats

### Technical Improvements
- **Caching**: Implement response caching for better performance
- **Batch Processing**: Handle multiple transcripts simultaneously
- **Error Recovery**: Enhanced error handling and retry mechanisms
- **Monitoring**: Application performance monitoring
- **Security**: Enhanced API security and authentication


