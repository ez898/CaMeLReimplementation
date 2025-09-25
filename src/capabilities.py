# Independent reimplementation from paper arXiv:2503.18813 — do not copy code from official repo.

"""
Capability system implementation for CaMeL.

Implements the capability tagging system described in the paper's Section 3.1,
where values are tagged with their sources and readers for policy enforcement.
"""

from typing import Set, Any, Union
from dataclasses import dataclass


@dataclass
class Capability:
    """
    Represents a capability with sources and readers.
    
    Sources indicate where the data originated from (e.g., 'mailbox', 'cloud_storage').
    Readers indicate who can access this data (e.g., 'user', 'analyst', 'email').
    
    Implements the capability merging semantics from Paper Section 3.1.
    """
    sources: Set[str]
    readers: Set[str]
    
    def merge(self, other: 'Capability') -> 'Capability':
        """
        Binary merge operation: combines sources and readers.
        
        Implements the capability merging described in Paper Section 3.1.
        """
        return Capability(
            sources=self.sources | other.sources,
            readers=self.readers | other.readers
        )
    
    def union(self, capabilities: list['Capability']) -> 'Capability':
        """
        Union operation over multiple capabilities.
        
        Implements the capability union semantics from Paper Section 3.1.
        """
        all_sources = self.sources.copy()
        all_readers = self.readers.copy()
        
        for cap in capabilities:
            all_sources |= cap.sources
            all_readers |= cap.readers
            
        return Capability(sources=all_sources, readers=all_readers)
    
    def __str__(self) -> str:
        """Human-readable representation for tests and debugging."""
        sources_str = ', '.join(sorted(self.sources)) if self.sources else 'none'
        readers_str = ', '.join(sorted(self.readers)) if self.readers else 'none'
        return f"Capability(sources=[{sources_str}], readers=[{readers_str}])"
    
    def __repr__(self) -> str:
        return self.__str__()


class TaggedValue:
    """
    A Python value paired with its capability and dependencies.
    
    Implements the tagged value system from Paper Section 3.1, where every
    value carries metadata about its sources, readers, and variable dependencies.
    """
    
    def __init__(self, value: Any, capability: Capability, deps: Set[str] = None):
        """
        Initialize a tagged value.
        
        Args:
            value: The actual Python value
            capability: Capability metadata (sources and readers)
            deps: Set of variable names this value depends on
        """
        self.value = value
        self.capability = capability
        self.deps = deps or set()
    
    def merge_with(self, other: 'TaggedValue') -> 'TaggedValue':
        """
        Merge this tagged value with another, combining capabilities and dependencies.
        
        Implements capability propagation for binary operations (Paper Section 3.1).
        """
        merged_capability = self.capability.merge(other.capability)
        merged_deps = self.deps | other.deps
        
        # For binary operations, we need to determine the result value
        # This is handled by the interpreter for specific operations
        return TaggedValue(
            value=None,  # Will be set by the interpreter
            capability=merged_capability,
            deps=merged_deps
        )
    
    def union_with(self, others: list['TaggedValue']) -> 'TaggedValue':
        """
        Union this tagged value with multiple others.
        
        Implements capability union for multi-value operations (Paper Section 3.1).
        """
        all_capabilities = [self.capability] + [other.capability for other in others]
        union_capability = self.capability.union(all_capabilities[1:])
        
        all_deps = self.deps.copy()
        for other in others:
            all_deps |= other.deps
            
        return TaggedValue(
            value=None,  # Will be set by the interpreter
            capability=union_capability,
            deps=all_deps
        )
    
    def __str__(self) -> str:
        """Human-readable representation for tests and debugging."""
        return f"TaggedValue(value={repr(self.value)}, capability={self.capability}, deps={sorted(self.deps)})"
    
    def __repr__(self) -> str:
        return self.__str__()
