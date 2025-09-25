# CaMeL Reimplementation

## Project Purpose

This project is a self-contained, independent reimplementation of CaMeL (CApabilities for MachinE Learning) from the paper "Defeating Prompt Injections by Design" (arXiv:2503.18813, June 2025).

**Important**: This is an independent reimplementation created from the paper text only. All logic is an attempt to implement from scratch based on the paper's architectural description.

## Paper Citation

**Defeating Prompt Injections by Design**  
arXiv:2503.18813, June 2025  
Original CaMeL result: 67% effectiveness

## Quickstart (Offline Mode)

The project runs in offline mode by default with deterministic mock LLMs and mock tools:

```bash
# Install dependencies
pip install -r requirements.txt

# Run tests (all offline)
pytest -q

# Run demo
python demos/email_demo.py

# Generate initial report
python scripts/generate_report_stub.py
```

## Real API Mode (Optional)

To use real LLMs instead of mocks, set environment variables:

```bash
# Copy example environment file
cp .env.example .env

# Edit .env and add your API keys
# OPENAI_API_KEY=your_key_here
# ANTHROPIC_API_KEY=your_key_here
# USE_REAL_APIS=true
```

## Architecture

The implementation includes:

- **Capability System**: TaggedValue with sources and readers (Paper Section 3.1)
- **Policy Enforcement**: Function-level access control (Paper Section 3.2)  
- **Sandboxed Interpreter**: AST-based execution with whitelisted operations (Paper Section 3.3)
- **Dual-LLM Pattern**: Privileged LLM (P-LLM) for planning, Quarantined LLM (Q-LLM) for parsing (Paper Section 3.4)
- **Data Flow Tracking**: NetworkX-based dependency graph (Paper Section 3.5)

## Expected Metrics

- **Utility**: ≥80% success rate on benign tasks (measured via mock test suite)
- **Security**: Provable blocking of PI-SEC adversarial conditions (measured via policy tests)
- **Original Paper**: 67% effectiveness reported in arXiv:2503.18813

## Test Instructions

```bash
# Run all tests offline
pytest -q

# Run specific test categories
pytest tests/test_capabilities.py -v
pytest tests/test_policies.py -v  
pytest tests/test_interpreter.py -v
```

## Benchmark Instructions

The `benchmarks/agentdojo_integration.py` provides a scaffold for integrating with AgentDojo locally. See the file for detailed instructions on:

1. Setting up AgentDojo locally
2. Wiring the CaMeL defense
3. Running adversarial evaluations

## Project Structure

```
camel-reimplementation/
├─ src/                    # Core implementation
│  ├─ capabilities.py     # Capability tagging system
│  ├─ utils.py            # Data flow graph and exceptions
│  ├─ policies.py         # Policy enforcement
│  ├─ tools.py            # Mock tools and registry
│  ├─ models.py           # LLM wrappers (P-LLM, Q-LLM)
│  └─ interpreter.py      # Sandboxed AST interpreter
├─ tests/                 # Comprehensive test suite
├─ demos/                 # Email demo with benign/malicious examples
├─ benchmarks/            # AgentDojo integration scaffold
└─ scripts/               # Report generation utilities
```

## Security Features

- No credentials stored in repository
- All API keys read from environment variables
- Offline-first design with deterministic mocks
- AST-based sandboxing prevents arbitrary code execution
- Policy enforcement blocks unauthorized tool access
- Data flow tracking for capability propagation
