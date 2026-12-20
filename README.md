# Multi-Agent AI Research System

An AI-powered research assistant built with **LangChain, Ollama, and Tavily** that automates web research through a multi-agent workflow.

The system searches the web, extracts relevant information, generates structured research reports, and evaluates the generated reports using an AI critic.

## Overview

The project follows a four-stage research pipeline:

1. **Search Agent** – Searches the web using Tavily to find relevant information, sources, and URLs.
    
2. **Reader Agent** – Selects a relevant source and extracts webpage content using BeautifulSoup.
    
3. **Writer** – Combines the collected research into a structured report using an LLM.
    
4. **Critic** – Reviews the generated report, assigns a score, and identifies strengths and areas for improvement.
    

## Architecture

```
             User Input
                 |
                 v
          Search Agent
                 |
           Tavily Search
                 |
                 v
          Reader Agent
                 |
          Web Scraping
                 |
                 v
              Writer
                 |
          Research Report
                 |
                 v
              Critic
                 |
                 v
         Final Evaluation
```

## Tech Stack

- **Python** – Core programming language
    
- **LangChain** – Agent creation and LLM orchestration
    
- **Ollama** – Local LLM inference
    
- **Llama 3.2** – Language model
    
- **Tavily** – Web search
    
- **BeautifulSoup** – Webpage content extraction
    
- **Requests** – HTTP requests
    
- **Streamlit** – Interactive web interface
    

## Features

- Multi-agent research workflow
    
- Automated web search using Tavily
    
- Webpage content extraction
    
- AI-generated structured research reports
    
- AI-based report evaluation and feedback
    
- Interactive Streamlit interface
    
- Downloadable Markdown research reports
    
- Local LLM inference through Ollama
    

## Project Structure

```
multi-agent-ai-research-system/
│
├── agents.py          # Agent and LLM chain definitions
├── tools.py           # Web search and scraping tools
├── pipeline.py        # Research pipeline orchestration
├── ui.py              # Streamlit application
├── requirements.txt   # Python dependencies
├── .env.example       # Environment variable template
├── .gitignore
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```
git clone https://github.com/YOUR_USERNAME/multi-agent-ai-research-system.git

cd multi-agent-ai-research-system
```

### 2. Create a virtual environment

```
python -m venv .venv
```

Activate it:

**Linux/macOS:**

```
source .venv/bin/activate
```

**Windows:**

```
.venv\Scripts\activate
```

### 3. Install dependencies

```
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root:

```
TAVILY_API_KEY=your_tavily_api_key
```

Get your API key from [Tavily](https://tavily.com/).

### 5. Set up Ollama

Install [Ollama](https://ollama.com/) and download the model:

```
ollama pull llama3.2
```

Ensure Ollama is running before launching the application.

## Running the Application

### Streamlit Interface

```
streamlit run ui.py
```

Enter a research topic in the interface and start the research process.

### Terminal Interface

```
python pipeline.py
```

Enter your research topic when prompted.

## Output

The application generates:

- Search results containing relevant sources and URLs.
    
- Extracted webpage content.
    
- A structured research report.
    
- Critic feedback with a score, strengths, and suggested improvements.
    

The Streamlit interface also provides an option to download the generated research report as a Markdown file.

## Future Improvements

- Support multiple sources instead of relying on a single scraped webpage.
    
- Improve webpage extraction and content cleaning.
    
- Add source verification and citation validation.
    
- Introduce iterative report refinement based on critic feedback.
    
- Improve error handling and agent execution monitoring.
    

## License

This project is licensed under the MIT License.