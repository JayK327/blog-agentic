# BlogAgentic

An intelligent blog generation agent powered by LangGraph and Groq LLMs. Generate high-quality blog posts with AI-driven content creation, supporting topic-based generation and multi-language translation.

##  Features

- **Topic-Based Blog Generation**: Generate blog posts from a given topic
- **Multi-Language Support**: Translate generated content to English and Hindi
- **LangGraph Workflow**: Orchestrated multi-step content creation pipeline
- **Groq LLM Integration**: Lightning-fast LLM inference using Groq API
- **Modular Architecture**: Clean separation of concerns with nodes, states, and graph builders

##  Architecture

This project uses **LangGraph**, a framework for building stateful, agentic applications:

### Workflow Modes

#### 1. Topic Generation (`topic` usecase)
```
START → Title Creation → Content Generation → END
```
Generates a blog title and content based on the provided topic.

#### 2. Language Support (`language` usecase)
```
START → Title Creation → Content Generation → Route → {English Translation / Hindi Translation} → END
```
Generates content and translates it to the requested language.

### Project Structure

```
BlogAgentic/
├── src/
│   ├── states/           # LangGraph state definitions
│   │   └── blogstate.py  # BlogState and Blog models
│   ├── graph/            # Graph orchestration
│   │   └── graph_builder.py  # GraphBuilder class
│   ├── nodes/            # Node implementations
│   │   └── blog_node.py  # BlogNode with title, content, translation logic
│   └── llms/             # LLM integrations
│       └── groqllm.py    # Groq LLM wrapper
├── main.py               # Main entry point
├── app.py                # FastAPI/Streamlit app
├── pyproject.toml        # Project metadata
├── requirements.txt      # Python dependencies
└── langgraph.json        # LangGraph configuration
```

##  Getting Started

### Prerequisites

- Python 3.13+
- Groq API Key (get one at [console.groq.com](https://console.groq.com))

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/JayK327/blog-agentic
   cd BlogAgentic
   ```

2. **Create a virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables**
   ```bash
   export GROQ_API_KEY="your-groq-api-key"
   ```

##  Usage

### Basic Usage

```python
from src.llms.groqllm import GroqLLM
from src.graph.graph_builder import GraphBuilder

# Initialize LLM
llm = GroqLLM({"GROQ_API_KEY": "your-key", "selected_groq_model": "mixtral-8x7b-32768"}).get_llm_model()

# Create graph builder
builder = GraphBuilder(llm)

# Setup and compile graph for topic-based generation
graph = builder.setup_graph(usecase="topic")

# Invoke the graph
input_state = {"topic": "Artificial Intelligence"}
result = graph.invoke(input_state)
print(result["blog"])

# Or use language support
graph = builder.setup_graph(usecase="language")
input_state = {"topic": "Machine Learning", "current_language": "hindi"}
result = graph.invoke(input_state)
```

### Using with Streamlit

Run the Streamlit app for an interactive interface:
```bash
streamlit run app.py
```


##  Components

### States (`src/states/blogstate.py`)

**BlogState**: TypedDict managing the workflow state
- `topic` (str): The blog topic
- `blog` (Blog): Generated blog content
- `current_language` (str): Target language for translation

**Blog**: Pydantic model for blog content
- `title` (str): SEO-friendly blog title
- `content` (str): Main blog content in Markdown format

### Nodes (`src/nodes/blog_node.py`)

**BlogNode**: Core processing nodes
- `title_creation()`: Generates creative, SEO-optimized titles
- `content_generation()`: Produces detailed blog content
- `translation()`: Translates content to target language
- `route()`: Routes to appropriate translation node

### Graph (`src/graph/graph_builder.py`)

**GraphBuilder**: Orchestrates the workflow
- `build_topic_graph()`: Simple generation workflow
- `build_language_graph()`: Generation + translation workflow
- `setup_graph(usecase)`: Builds and compiles the appropriate graph

### LLM (`src/llms/groqllm.py`)

**GroqLLM**: Interface to Groq's fast language models
- Supports multiple Groq models
- Requires API key configuration


