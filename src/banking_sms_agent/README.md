# Banking SMS Reflection Agent

A LangGraph-based agent that generates and refines banking SMS content using reflection techniques. The agent iteratively improves SMS content through generation and reflection cycles, ensuring compliance with banking regulations and best practices.

## Features

- **Generation Node**: Creates initial and revised SMS content based on user input and feedback
- **Reflection Node**: Critiques SMS content on clarity, persuasiveness, compliance, and length
- **Iterative Improvement**: Runs up to 6 iterations to refine content
- **Banking-Specific**: Tailored for financial services with compliance considerations
- **Structured Output**: Uses Pydantic schemas for consistent data structures

## Architecture

The agent follows this flow:

1. **User Input**: Accepts banking SMS content requests (e.g., "Home loan interest rate have slashed to 6.7% apply now")
2. **Generation Node**: Creates initial SMS content with banking context
3. **Reflection Node**: Reviews content and provides detailed feedback
4. **Conditional Edge**: Continues for up to 6 iterations or until satisfactory
5. **Final Output**: Returns refined SMS content with comprehensive feedback

## Components

### Schemas (`schemas.py`)
- `SMSContent`: Structure for SMS content with banking context
- `ReflectionFeedback`: Detailed feedback with scoring and recommendations
- `IterationState`: Tracks iteration progress and state

### Chains (`chains.py`)
- `generate_chain`: Creates banking SMS content using OpenAI GPT-4
- `reflect_chain`: Provides expert critique and feedback

### Graph (`graph.py`)
- `generation_node`: Handles SMS content creation and revision
- `reflection_node`: Evaluates content and provides feedback
- `should_continue`: Conditional logic for iteration control

### Main (`main.py`)
- Entry point with example usage and interactive mode
- Formatted output display
- Error handling and user interface

## Usage

### Basic Usage

```python
from banking_sms_agent.graph import run_banking_sms_agent

# Run with your input
result = run_banking_sms_agent("Home loan interest rate have slashed to 6.7% apply now")

# Access results
final_sms = result["current_sms"]
feedback = result["reflection_feedback"]
```

### Command Line

```bash
# Run with example input
python test_banking_sms_agent.py

# Run in interactive mode
python -m banking_sms_agent.main --interactive
```

## Requirements

- Python 3.8+
- OpenAI API key
- Required packages: langchain, langgraph, pydantic, python-dotenv

## Environment Setup

```bash
export OPENAI_API_KEY="your-openai-api-key"
```

## Example Output

The agent will provide:
- Iterative SMS content improvements
- Detailed scoring (clarity, persuasiveness, compliance, length)
- Specific feedback and recommendations
- Compliance considerations
- Final optimized SMS content

## Banking Compliance Features

- Regulatory compliance checking
- Customer protection considerations
- Anti-fraud measures
- Privacy considerations
- Brand reputation and trust factors
- Character count optimization for SMS format
