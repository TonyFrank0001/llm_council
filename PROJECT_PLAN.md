# LLM Council - Detailed Project Plan

## 1. Project Overview

### 1.1 Vision
Create a multi-agent system where different LLM models collaborate to solve problems through discussion and reach unanimous consensus on solutions.

### 1.2 Core Concept
- Multiple LLM models (GPT-4, Claude, Gemini, etc.) participate as "council members"
- Each model receives the same problem statement
- Models engage in structured discussion rounds
- System tracks agreements/disagreements
- Continue until unanimous consensus is reached or max rounds exceeded
- Output final agreed-upon solution

### 1.3 Key Features
- Multi-model orchestration
- Structured discussion protocol
- Consensus tracking and voting
- Round-based conversation management
- Result aggregation and formatting
- Configurable models and parameters

---

## 2. System Architecture

### 2.1 High-Level Architecture
```
┌─────────────────────────────────────────────────────────┐
│                    User Interface                        │
│              (CLI / API / Web Interface)                 │
┌─────────────────────────────────────────────────────────┐
│                  Council Orchestrator                    │
│  - Problem Distribution                                  │
│  - Round Management                                      │
│  - Consensus Tracking                                    │
│  - Result Aggregation                                    │
└─────────────────────────────────────────────────────────┘
         │              │              │
    ┌────┴────┐    ┌────┴────┐    ┌────┴────┐
    │ Model 1 │    │ Model 2 │    │ Model N │
    │ (GPT-4) │    │(Claude) │    │(Gemini) │
    └─────────┘    └─────────┘    └─────────┘
```

### 2.2 Component Breakdown

#### 2.2.1 Council Orchestrator
- Manages the overall discussion flow
- Coordinates between models
- Tracks consensus state
- Handles timeouts and errors

#### 2.2.2 Model Adapters
- Abstract interface for different LLM providers
- Handles API calls, rate limiting, error handling
- Normalizes responses across providers

#### 2.2.3 Discussion Manager
- Manages conversation history
- Formats prompts for each round
- Tracks who said what

#### 2.2.4 Consensus Engine
- Analyzes responses for agreement
- Implements voting mechanisms
- Determines when consensus is reached

#### 2.2.5 Response Parser
- Extracts structured information from model responses
- Identifies agreement/disagreement markers
- Parses final answers

---

## 3. Technical Stack

### 3.1 Core Technologies
- **Language**: Python 3.10+
- **LLM APIs**: 
  - OpenAI (GPT-4, GPT-3.5)
  - Anthropic (Claude)
  - Google (Gemini)
  - Optional: Local models via Ollama/Transformers
- **Async Framework**: asyncio for concurrent model calls
- **Data Structures**: Pydantic for data validation
- **Configuration**: YAML/JSON for settings
- **Logging**: Python logging module

### 3.2 Dependencies
```
openai>=1.0.0
anthropic>=0.7.0
google-generativeai>=0.3.0
pydantic>=2.0.0
pyyaml>=6.0
aiohttp>=3.9.0
python-dotenv>=1.0.0
rich>=13.0.0  # For beautiful CLI output
```

---

## 4. Implementation Phases

### Phase 1: Foundation (Week 1-2)
**Goal**: Basic single-model interaction

**Tasks**:
1. Set up project structure
2. Create base model adapter interface
3. Implement OpenAI adapter
4. Create basic CLI interface
5. Implement simple problem-solving flow
6. Add configuration management
7. Set up logging

**Deliverables**:
- Project structure
- Working single-model system
- Basic CLI

### Phase 2: Multi-Model Support (Week 2-3)
**Goal**: Support multiple models simultaneously

**Tasks**:
1. Implement Anthropic (Claude) adapter
2. Implement Google (Gemini) adapter
3. Create model registry/factory
4. Implement async concurrent model calls
5. Add model selection configuration
6. Error handling per model

**Deliverables**:
- Multi-model support
- Concurrent API calls
- Model configuration system

### Phase 3: Discussion Framework (Week 3-4)
**Goal**: Enable models to discuss with each other

**Tasks**:
1. Design discussion protocol
2. Implement round-based conversation
3. Create prompt templates for discussion
4. Build conversation history manager
5. Implement response formatting
6. Add discussion visualization

**Deliverables**:
- Round-based discussion system
- Conversation history tracking
- Discussion output formatting

### Phase 4: Consensus Mechanism (Week 4-5)
**Goal**: Detect and track consensus

**Tasks**:
1. Design consensus detection algorithm
2. Implement response comparison logic
3. Create voting system
4. Add agreement/disagreement tracking
5. Implement consensus threshold logic
6. Handle edge cases (tie-breaking, etc.)

**Deliverables**:
- Consensus detection system
- Voting mechanism
- Agreement tracking

### Phase 5: Advanced Features (Week 5-6)
**Goal**: Polish and enhance the system

**Tasks**:
1. Add max rounds limit
2. Implement timeout handling
3. Create result aggregation
4. Add detailed reporting
5. Implement retry logic
6. Add caching for repeated problems
7. Performance optimization

**Deliverables**:
- Robust error handling
- Comprehensive reporting
- Performance optimizations

### Phase 6: Testing & Documentation (Week 6-7)
**Goal**: Ensure quality and usability

**Tasks**:
1. Unit tests for core components
2. Integration tests
3. End-to-end tests
4. API documentation
5. User guide
6. Example use cases
7. Performance benchmarking

**Deliverables**:
- Test suite
- Documentation
- Examples

---

## 5. Detailed Component Design

### 5.1 Project Structure
```
llm_council/
├── council/
│   ├── __init__.py
│   ├── orchestrator.py      # Main orchestrator
│   ├── discussion.py        # Discussion manager
│   ├── consensus.py         # Consensus engine
│   └── parser.py            # Response parser
├── models/
│   ├── __init__.py
│   ├── base.py              # Base adapter interface
│   ├── openai_adapter.py
│   ├── anthropic_adapter.py
│   ├── gemini_adapter.py
│   └── registry.py          # Model registry
├── config/
│   ├── __init__.py
│   ├── settings.py          # Configuration management
│   └── defaults.yaml        # Default settings
├── utils/
│   ├── __init__.py
│   ├── logger.py
│   └── formatting.py
├── cli/
│   ├── __init__.py
│   └── main.py              # CLI interface
├── api/
│   ├── __init__.py
│   └── server.py            # REST API (optional)
├── tests/
│   ├── unit/
│   ├── integration/
│   └── e2e/
├── examples/
│   └── example_problems.py
├── requirements.txt
├── .env.example
├── README.md
└── PROJECT_PLAN.md
```

### 5.2 Core Classes

#### 5.2.1 CouncilOrchestrator
```python
class CouncilOrchestrator:
    - models: List[ModelAdapter]
    - discussion_manager: DiscussionManager
    - consensus_engine: ConsensusEngine
    - max_rounds: int
    - current_round: int
    
    Methods:
    - run_council(problem: str) -> CouncilResult
    - _execute_round() -> RoundResult
    - _check_consensus() -> bool
    - _aggregate_results() -> FinalResult
```

#### 5.2.2 ModelAdapter (Base)
```python
class ModelAdapter(ABC):
    - name: str
    - model_id: str
    - api_key: str
    
    Methods:
    - generate(prompt: str, context: List[Message]) -> Response
    - _call_api() -> Response
    - _format_prompt() -> str
```

#### 5.2.3 DiscussionManager
```python
class DiscussionManager:
    - conversation_history: List[Round]
    - prompt_templates: Dict[str, str]
    
    Methods:
    - create_initial_prompt(problem: str) -> str
    - create_discussion_prompt(round_num: int, history: List[Round]) -> str
    - add_round(round: Round)
    - get_history() -> List[Round]
```

#### 5.2.4 ConsensusEngine
```python
class ConsensusEngine:
    - threshold: float  # Agreement threshold (0.0-1.0)
    - comparison_method: str  # 'semantic', 'exact', 'hybrid'
    
    Methods:
    - check_consensus(responses: List[Response]) -> ConsensusResult
    - compare_responses(resp1: Response, resp2: Response) -> float
    - extract_answer(response: Response) -> str
    - calculate_agreement_score(responses: List[Response]) -> float
```

### 5.3 Data Models

#### 5.3.1 Response
```python
class Response:
    model_name: str
    content: str
    timestamp: datetime
    round_number: int
    metadata: Dict[str, Any]
```

#### 5.3.2 Round
```python
class Round:
    round_number: int
    responses: List[Response]
    consensus_reached: bool
    agreement_score: float
    timestamp: datetime
```

#### 5.3.3 CouncilResult
```python
class CouncilResult:
    problem: str
    rounds: List[Round]
    final_consensus: bool
    final_answer: Optional[str]
    agreement_score: float
    total_rounds: int
    duration: float
    model_participants: List[str]
```

---

## 6. Discussion Protocol

### 6.1 Round Structure

**Round 0 (Initial)**: 
- Each model receives the problem statement
- Models provide initial answers independently
- No discussion yet

**Round 1+ (Discussion)**:
- Each model sees:
  - Original problem
  - All previous responses from all models
  - Current round number
- Models are asked to:
  - Review other models' answers
  - State agreement/disagreement
  - Provide refined answer if needed
  - Explain reasoning

### 6.2 Prompt Templates

**Initial Prompt**:
```
You are participating in a council of AI models solving a problem.

Problem: {problem}

Provide your initial answer and reasoning. Be clear and concise.
```

**Discussion Prompt**:
```
You are participating in a council of AI models solving a problem.

Problem: {problem}

Previous Round Responses:
{formatted_history}

Current Round: {round_number}

Review the responses from other models. Do you agree or disagree? 
Provide your updated answer and reasoning. If you agree with a previous 
response, state which one and why. If you disagree, explain your position.
```

**Consensus Prompt** (Final Round):
```
The council has been discussing for {rounds} rounds. 

Current responses:
{current_responses}

Can the council reach unanimous agreement? Provide:
1. Your final answer
2. Whether you agree with the majority (YES/NO)
3. Brief reasoning
```

---

## 7. Consensus Detection

### 7.1 Methods

#### Method 1: Semantic Similarity
- Use embeddings to compare response meanings
- Calculate cosine similarity between responses
- Threshold: >0.85 similarity = agreement

#### Method 2: Answer Extraction
- Parse structured answers from responses
- Compare extracted answers directly
- Handle variations (normalization)

#### Method 3: Explicit Agreement Markers
- Models explicitly state "I agree with Model X"
- Parse agreement statements
- Count votes

#### Method 4: Hybrid Approach (Recommended)
- Combine semantic similarity + explicit markers
- Weight both factors
- More robust consensus detection

### 7.2 Consensus Criteria

**Unanimous Consensus**:
- All models agree (explicit or semantic similarity > threshold)
- OR all models reference the same answer
- OR all models state agreement with a specific response

**Majority Consensus** (fallback):
- If unanimous not reached after max rounds
- Use majority vote
- Flag as "majority consensus" not "unanimous"

---

## 8. Configuration

### 8.1 Configuration File (config/defaults.yaml)
```yaml
council:
  max_rounds: 5
  consensus_threshold: 0.85
  timeout_per_round: 60  # seconds
  
models:
  enabled:
    - openai:gpt-4
    - anthropic:claude-3-opus
    - google:gemini-pro
  
  openai:
    model: "gpt-4"
    temperature: 0.7
    max_tokens: 1000
  
  anthropic:
    model: "claude-3-opus-20240229"
    max_tokens: 1000
  
  google:
    model: "gemini-pro"
    temperature: 0.7

discussion:
  enable_history: true
  max_history_tokens: 4000
  prompt_style: "collaborative"  # or "debate", "consensus"

consensus:
  method: "hybrid"
  semantic_threshold: 0.85
  require_explicit_agreement: false
```

### 8.2 Environment Variables (.env)
```
OPENAI_API_KEY=your_key_here
ANTHROPIC_API_KEY=your_key_here
GOOGLE_API_KEY=your_key_here
```

---

## 9. API Design (Optional REST API)

### 9.1 Endpoints

**POST /council/solve**
```json
Request:
{
  "problem": "What is the best approach to reduce carbon emissions?",
  "models": ["gpt-4", "claude-3-opus", "gemini-pro"],
  "max_rounds": 5,
  "config": {...}
}

Response:
{
  "session_id": "uuid",
  "problem": "...",
  "status": "completed",
  "rounds": [...],
  "final_answer": "...",
  "consensus_reached": true,
  "agreement_score": 0.95
}
```

**GET /council/{session_id}**
- Get status and results of a council session

**GET /council/{session_id}/rounds/{round_number}**
- Get specific round details

---

## 10. Testing Strategy

### 10.1 Unit Tests
- Model adapters (mocked API calls)
- Consensus engine logic
- Response parsing
- Discussion manager

### 10.2 Integration Tests
- Full council flow with mocked models
- Error handling scenarios
- Timeout handling

### 10.3 End-to-End Tests
- Real API calls (with test keys)
- Various problem types
- Edge cases (no consensus, errors, etc.)

### 10.4 Test Cases
1. Simple problem with quick consensus
2. Complex problem requiring multiple rounds
3. No consensus scenario
4. Model failure handling
5. Timeout scenarios
6. Single model (should work)
7. Many models (5+)

---

## 11. Example Use Cases

### 11.1 Problem Types
- **Technical**: "What's the best algorithm for X?"
- **Ethical**: "Should AI systems have rights?"
- **Business**: "What's the best pricing strategy for Y?"
- **Creative**: "Design a solution for Z"
- **Analysis**: "Analyze the pros/cons of A vs B"

### 11.2 Expected Behavior
- Models discuss different perspectives
- Converge on agreed solution
- Provide reasoning
- Handle edge cases gracefully

---

## 12. Performance Considerations

### 12.1 Optimization Strategies
- **Parallel API calls**: All models respond simultaneously
- **Caching**: Cache similar problems
- **Token management**: Limit history to stay within token limits
- **Rate limiting**: Respect API rate limits
- **Timeout handling**: Don't wait forever for slow models

### 12.2 Cost Management
- Track API usage per model
- Estimate costs before running
- Support local models (Ollama) for cost-free testing
- Configurable token limits

---

## 13. Future Enhancements

### 13.1 Phase 2 Features
- **Web UI**: Interactive visualization of discussions
- **Model roles**: Assign specific roles (skeptic, optimist, etc.)
- **Weighted voting**: Some models have more influence
- **Specialized models**: Use domain-specific models
- **Memory**: Models remember past council sessions
- **Export**: Export discussions in various formats

### 13.2 Advanced Features
- **Fine-tuning**: Train models on council discussions
- **Meta-learning**: Models learn from past councils
- **Multi-stage**: Break complex problems into stages
- **Human-in-the-loop**: Allow human intervention
- **Confidence scores**: Models provide confidence levels

---

## 14. Risk Mitigation

### 14.1 Technical Risks
- **API failures**: Implement retries and fallbacks
- **Rate limits**: Queue requests, respect limits
- **Cost overruns**: Set budget limits, warnings
- **Timeout issues**: Configurable timeouts per model

### 14.2 Design Risks
- **No consensus**: Handle gracefully with majority vote
- **Infinite loops**: Max rounds limit
- **Poor quality**: Add validation and filtering
- **Bias**: Use diverse models, track bias

---

## 15. Success Metrics

### 15.1 Functional Metrics
- Consensus rate (target: >80% for solvable problems)
- Average rounds to consensus (target: <3)
- Answer quality (human evaluation)
- Error rate (target: <5%)

### 15.2 Performance Metrics
- Average execution time per council
- API call success rate
- Cost per council session
- Token usage efficiency

---

## 16. Timeline Summary

| Phase | Duration | Key Deliverables |
|-------|----------|------------------|
| Phase 1: Foundation | 2 weeks | Basic structure, single model |
| Phase 2: Multi-Model | 1 week | Multiple models, async calls |
| Phase 3: Discussion | 1 week | Round-based discussion |
| Phase 4: Consensus | 1 week | Consensus detection |
| Phase 5: Advanced | 1 week | Polish, error handling |
| Phase 6: Testing | 1 week | Tests, documentation |
| **Total** | **7 weeks** | **Production-ready system** |

---

## 17. Getting Started

### 17.1 Immediate Next Steps
1. Set up project structure
2. Create base classes and interfaces
3. Implement first model adapter (OpenAI)
4. Build basic CLI
5. Test with simple problem

### 17.2 Development Workflow
1. Start with Phase 1 tasks
2. Test incrementally
3. Add models one at a time
4. Iterate on discussion protocol
5. Refine consensus detection

---

## 18. Resources Needed

### 18.1 API Keys
- OpenAI API key
- Anthropic API key
- Google API key (optional)

### 18.2 Development Environment
- Python 3.10+
- Virtual environment
- Code editor/IDE
- Git for version control

### 18.3 Testing
- Test API keys (or use mocks)
- Sample problems dataset
- Test cases document

---

This project plan provides a comprehensive roadmap for building the LLM Council system. Start with Phase 1 and iterate based on learnings and requirements.

