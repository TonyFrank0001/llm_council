# LLM Council

A multi-agent system where different LLM models collaborate to solve problems through structured discussion and reach unanimous consensus.

## Overview

The LLM Council orchestrates multiple AI models (GPT-4, Claude, Gemini, etc.) to discuss and solve problems together. Each model participates as a "council member," engaging in round-based discussions until they reach unanimous agreement on a solution.

## Features

- 🤖 **Multi-Model Support**: Integrate multiple LLM providers (OpenAI, Anthropic, Google)
- 💬 **Structured Discussions**: Round-based conversation protocol
- ✅ **Consensus Detection**: Automatic agreement tracking and voting
- 🔄 **Async Processing**: Concurrent API calls for efficiency
- 📊 **Detailed Reporting**: Track rounds, agreements, and final results
- ⚙️ **Configurable**: Customize models, rounds, and consensus thresholds

## Quick Start

### Prerequisites

- Python 3.10+
- API keys for LLM providers (OpenAI, Anthropic, Google)

### Installation

```bash
# Clone the repository
git clone <repository-url>
cd llm_council

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Set up environment variables
cp .env.example .env
# Edit .env with your API keys
```

### Basic Usage

```python
from council import CouncilOrchestrator
from models.registry import ModelRegistry

# Initialize models
registry = ModelRegistry()
orchestrator = CouncilOrchestrator(
    models=[
        registry.get_model("openai:gpt-4"),
        registry.get_model("anthropic:claude-3-opus"),
    ],
    max_rounds=5
)

# Run council
problem = "What is the best approach to reduce carbon emissions?"
result = orchestrator.run_council(problem)

print(f"Consensus reached: {result.final_consensus}")
print(f"Final answer: {result.final_answer}")
print(f"Rounds: {result.total_rounds}")
```

### CLI Usage

```bash
python -m cli.main --problem "Your problem here" --models gpt-4 claude-3-opus
```

## Project Structure

```
llm_council/
├── council/          # Core council logic
├── models/           # Model adapters
├── config/           # Configuration
├── cli/              # Command-line interface
├── tests/            # Test suite
└── examples/         # Example problems
```

## Configuration

See `config/defaults.yaml` for configuration options. Key settings:

- `max_rounds`: Maximum discussion rounds (default: 5)
- `consensus_threshold`: Agreement threshold 0.0-1.0 (default: 0.85)
- `models.enabled`: List of models to use

## How It Works

1. **Problem Distribution**: All models receive the same problem
2. **Initial Round**: Each model provides an independent answer
3. **Discussion Rounds**: Models review each other's responses and refine answers
4. **Consensus Check**: System detects agreement after each round
5. **Result**: Final agreed-upon solution or majority vote

## Development Status

🚧 **In Development** - See [PROJECT_PLAN.md](PROJECT_PLAN.md) for detailed roadmap

Current Phase: Foundation (Phase 1)

## Contributing

Contributions welcome! Please see the project plan for implementation phases.

## License

[Your License Here]

## Support

For questions or issues, please open an issue on GitHub.

