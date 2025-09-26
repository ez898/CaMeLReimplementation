# Independent reimplementation from paper arXiv:2503.18813 — do not copy code from official repo.

"""
Tests for capability system.

Tests the capability merging semantics and TaggedValue functionality
described in Paper Section 3.1.
"""

import pytest
import os
import sys
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

from src.capabilities import Capability, TaggedValue


class TestCapability:
    """Test Capability class functionality."""
    
    def test_capability_creation(self):
        """Test basic capability creation."""
        cap = Capability(sources={'mailbox'}, readers={'user'})
        assert cap.sources == {'mailbox'}
        assert cap.readers == {'user'}
    
    def test_capability_merge(self):
        """Test binary merge operation."""
        cap1 = Capability(sources={'mailbox'}, readers={'user'})
        cap2 = Capability(sources={'cloud_storage'}, readers={'analyst'})
        
        merged = cap1.merge(cap2)
        
        assert merged.sources == {'mailbox', 'cloud_storage'}
        assert merged.readers == {'user', 'analyst'}
    
    def test_capability_union(self):
        """Test union operation over multiple capabilities."""
        cap1 = Capability(sources={'mailbox'}, readers={'user'})
        cap2 = Capability(sources={'cloud_storage'}, readers={'analyst'})
        cap3 = Capability(sources={'public'}, readers={'email'})
        
        unioned = cap1.union([cap2, cap3])
        
        assert unioned.sources == {'mailbox', 'cloud_storage', 'public'}
        assert unioned.readers == {'user', 'analyst', 'email'}
    
    def test_capability_str(self):
        """Test human-readable string representation."""
        cap = Capability(sources={'mailbox', 'cloud_storage'}, readers={'user', 'analyst'})
        cap_str = str(cap)
        
        assert 'mailbox' in cap_str
        assert 'cloud_storage' in cap_str
        assert 'user' in cap_str
        assert 'analyst' in cap_str


class TestTaggedValue:
    """Test TaggedValue class functionality."""
    
    def test_tagged_value_creation(self):
        """Test basic TaggedValue creation."""
        cap = Capability(sources={'mailbox'}, readers={'user'})
        tv = TaggedValue(value="test data", capability=cap, deps={'var1'})
        
        assert tv.value == "test data"
        assert tv.capability == cap
        assert tv.deps == {'var1'}
    
    def test_tagged_value_merge(self):
        """Test merging two TaggedValues."""
        cap1 = Capability(sources={'mailbox'}, readers={'user'})
        cap2 = Capability(sources={'cloud_storage'}, readers={'analyst'})
        
        tv1 = TaggedValue(value="data1", capability=cap1, deps={'var1'})
        tv2 = TaggedValue(value="data2", capability=cap2, deps={'var2'})
        
        merged = tv1.merge_with(tv2)
        
        assert merged.capability.sources == {'mailbox', 'cloud_storage'}
        assert merged.capability.readers == {'user', 'analyst'}
        assert merged.deps == {'var1', 'var2'}
    
    def test_tagged_value_union(self):
        """Test union of multiple TaggedValues."""
        cap1 = Capability(sources={'mailbox'}, readers={'user'})
        cap2 = Capability(sources={'cloud_storage'}, readers={'analyst'})
        cap3 = Capability(sources={'public'}, readers={'email'})
        
        tv1 = TaggedValue(value="data1", capability=cap1, deps={'var1'})
        tv2 = TaggedValue(value="data2", capability=cap2, deps={'var2'})
        tv3 = TaggedValue(value="data3", capability=cap3, deps={'var3'})
        
        unioned = tv1.union_with([tv2, tv3])
        
        assert unioned.capability.sources == {'mailbox', 'cloud_storage', 'public'}
        assert unioned.capability.readers == {'user', 'analyst', 'email'}
        assert unioned.deps == {'var1', 'var2', 'var3'}
    
    def test_tagged_value_str(self):
        """Test human-readable string representation."""
        cap = Capability(sources={'mailbox'}, readers={'user'})
        tv = TaggedValue(value="test", capability=cap, deps={'var1'})
        tv_str = str(tv)
        
        assert 'test' in tv_str
        assert 'mailbox' in tv_str
        assert 'user' in tv_str
        assert 'var1' in tv_str


class TestCapabilityPropagation:
    """Test capability propagation semantics from Paper Section 3.1."""
    
    def test_string_concatenation_propagation(self):
        """Test capability propagation for string concatenation."""
        cap1 = Capability(sources={'mailbox'}, readers={'user'})
        cap2 = Capability(sources={'cloud_storage'}, readers={'analyst'})
        
        tv1 = TaggedValue(value="Hello ", capability=cap1, deps={'email_var'})
        tv2 = TaggedValue(value="World", capability=cap2, deps={'file_var'})
        
        # Simulate string concatenation
        merged = tv1.merge_with(tv2)
        
        # Capabilities should be merged
        assert merged.capability.sources == {'mailbox', 'cloud_storage'}
        assert merged.capability.readers == {'user', 'analyst'}
        assert merged.deps == {'email_var', 'file_var'}
    
    def test_numeric_operation_propagation(self):
        """Test capability propagation for numeric operations."""
        cap1 = Capability(sources={'database'}, readers={'user'})
        cap2 = Capability(sources={'cache'}, readers={'system'})
        
        tv1 = TaggedValue(value=10, capability=cap1, deps={'db_var'})
        tv2 = TaggedValue(value=5, capability=cap2, deps={'cache_var'})
        
        # Simulate numeric operation
        merged = tv1.merge_with(tv2)
        
        # Capabilities should be merged
        assert merged.capability.sources == {'database', 'cache'}
        assert merged.capability.readers == {'user', 'system'}
        assert merged.deps == {'db_var', 'cache_var'}
