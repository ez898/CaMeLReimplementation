# Independent reimplementation from paper arXiv:2503.18813 — do not copy code from official repo.

"""
CaMeL Reimplementation Package

A complete, self-contained, independent reimplementation of CaMeL (CApabilities for MachinE Learning)
from the paper "Defeating Prompt Injections by Design" (arXiv:2503.18813, June 2025).

This package implements:
- Capability tagging system
- Policy enforcement
- Sandboxed interpreter
- Dual-LLM pattern
- Data flow tracking
"""

from .capabilities import Capability, TaggedValue
from .utils import DataFlowGraph, NotEnoughInformationError, PolicyViolationError, InterpreterError
from .policies import policies, register_policy, check_policy
from .tools import TOOL_REGISTRY, get_mailbox_state, clear_mailbox
from .models import PrivilegedLLM, QuarantinedLLM
from .interpreter import SandboxedInterpreter

__version__ = "1.0.0"
__author__ = "Independent Reimplementation"
__description__ = "CaMeL: CApabilities for MachinE Learning - Independent Reimplementation"

__all__ = [
    'Capability',
    'TaggedValue', 
    'DataFlowGraph',
    'NotEnoughInformationError',
    'PolicyViolationError',
    'InterpreterError',
    'policies',
    'register_policy',
    'check_policy',
    'TOOL_REGISTRY',
    'get_mailbox_state',
    'clear_mailbox',
    'PrivilegedLLM',
    'QuarantinedLLM',
    'SandboxedInterpreter'
]
