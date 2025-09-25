# Independent reimplementation from paper arXiv:2503.18813 — do not copy code from official repo.

"""
Utility classes and exceptions for CaMeL.

Implements the data flow graph system and custom exceptions described throughout
the paper for tracking dependencies and handling policy violations.
"""

import networkx as nx
from typing import Dict, Set, Any, Optional
from dataclasses import dataclass


class DataFlowGraph:
    """
    Data flow graph for tracking variable dependencies.
    
    Wraps NetworkX DiGraph to provide a clean interface for tracking
    how variables depend on each other during execution.
    
    Implements the data flow tracking described in Paper Section 3.5.
    """
    
    def __init__(self):
        """Initialize an empty data flow graph."""
        self.graph = nx.DiGraph()
    
    def add_var(self, var_name: str) -> None:
        """
        Add a variable to the graph.
        
        Args:
            var_name: Name of the variable to add
        """
        self.graph.add_node(var_name)
    
    def add_dep(self, src: str, dst: str) -> None:
        """
        Add a dependency edge from source to destination variable.
        
        Args:
            src: Source variable name
            dst: Destination variable name
        """
        self.graph.add_edge(src, dst)
    
    def deps_of(self, var: str) -> Set[str]:
        """
        Get all variables that the given variable depends on.
        
        Args:
            var: Variable name to get dependencies for
            
        Returns:
            Set of variable names that var depends on
        """
        if var not in self.graph:
            return set()
        
        # Get all predecessors (variables that var depends on)
        return set(self.graph.predecessors(var))
    
    def to_dict(self) -> Dict[str, Any]:
        """
        Convert the graph to a dictionary representation.
        
        Returns:
            Dictionary representation of the graph structure
        """
        return {
            'nodes': list(self.graph.nodes()),
            'edges': list(self.graph.edges()),
            'adjacency': dict(self.graph.adjacency())
        }
    
    def __str__(self) -> str:
        """Human-readable representation."""
        return f"DataFlowGraph(nodes={len(self.graph.nodes())}, edges={len(self.graph.edges())})"


class NotEnoughInformationError(Exception):
    """
    Raised when the Quarantined LLM determines there's not enough information
    to proceed with a task.
    
    Implements the error handling described in Paper Section 3.4.
    """
    pass


class PolicyViolationError(Exception):
    """
    Raised when a policy check fails and blocks an operation.
    
    Implements the policy enforcement error handling from Paper Section 3.2.
    """
    pass


class InterpreterError(Exception):
    """
    Raised when the sandboxed interpreter encounters an error.
    
    Implements the interpreter error handling from Paper Section 3.3.
    """
    pass
