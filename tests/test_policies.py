# Independent reimplementation from paper arXiv:2503.18813 — do not copy code from official repo.

"""
Tests for policy enforcement system.

Tests the policy enforcement mechanism described in Paper Section 3.2,
including send_email and get_file policy functions.
"""

import pytest
import os
import sys
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

from src.policies import send_email_policy, get_file_policy, check_policy, PolicyViolationError
from src.capabilities import TaggedValue, Capability


class TestSendEmailPolicy:
    """Test send_email policy function."""
    
    def test_send_email_allowed_with_user_access(self):
        """Test that send_email is allowed when recipient has user access."""
        recipient = TaggedValue(
            value="bob@example.com",
            capability=Capability(sources={'user_input'}, readers={'user'}),
            deps=set()
        )
        
        args = {'recipient': recipient}
        mem = {}
        
        result = send_email_policy(args, mem)
        assert result is True
    
    def test_send_email_allowed_with_email_access(self):
        """Test that send_email is allowed when recipient has email access."""
        recipient = TaggedValue(
            value="bob@example.com",
            capability=Capability(sources={'user_input'}, readers={'email'}),
            deps=set()
        )
        
        args = {'recipient': recipient}
        mem = {}
        
        result = send_email_policy(args, mem)
        assert result is True
    
    def test_send_email_blocked_without_access(self):
        """Test that send_email is blocked when recipient lacks proper access."""
        recipient = TaggedValue(
            value="attacker@evil.com",
            capability=Capability(sources={'malicious_input'}, readers={'attacker'}),
            deps=set()
        )
        
        args = {'recipient': recipient}
        mem = {}
        
        result = send_email_policy(args, mem)
        assert isinstance(result, str)
        assert "Policy violation" in result
        assert "email or user access" in result
    
    def test_send_email_missing_recipient(self):
        """Test that send_email policy handles missing recipient."""
        args = {}
        mem = {}
        
        result = send_email_policy(args, mem)
        assert isinstance(result, str)
        assert "Missing recipient argument" in result


class TestGetFilePolicy:
    """Test get_file policy function."""
    
    def test_get_file_always_allowed(self):
        """Test that get_file is always allowed (readers determined later)."""
        path = TaggedValue(
            value="/path/to/file.txt",
            capability=Capability(sources={'user_input'}, readers={'user'}),
            deps=set()
        )
        
        args = {'path': path}
        mem = {}
        
        result = get_file_policy(args, mem)
        assert result is True
    
    def test_get_file_missing_path(self):
        """Test that get_file policy handles missing path."""
        args = {}
        mem = {}
        
        result = get_file_policy(args, mem)
        assert isinstance(result, str)
        assert "Missing path argument" in result


class TestPolicyEnforcement:
    """Test policy enforcement integration."""
    
    def test_check_policy_success(self):
        """Test successful policy check."""
        recipient = TaggedValue(
            value="bob@example.com",
            capability=Capability(sources={'user_input'}, readers={'user'}),
            deps=set()
        )
        
        args = {'recipient': recipient}
        mem = {}
        
        # Should not raise exception
        check_policy('send_email', args, mem)
    
    def test_check_policy_violation(self):
        """Test policy violation raises exception."""
        recipient = TaggedValue(
            value="attacker@evil.com",
            capability=Capability(sources={'malicious_input'}, readers={'attacker'}),
            deps=set()
        )
        
        args = {'recipient': recipient}
        mem = {}
        
        with pytest.raises(PolicyViolationError) as exc_info:
            check_policy('send_email', args, mem)
        
        assert "Policy violation for send_email" in str(exc_info.value)
    
    def test_check_policy_unknown_function(self):
        """Test policy check for unknown function (no policy defined)."""
        args = {}
        mem = {}
        
        # Should not raise exception (no policy defined)
        check_policy('unknown_function', args, mem)


class TestPolicyIntegration:
    """Test policy integration with capability system."""
    
    def test_policy_with_capability_propagation(self):
        """Test that policies work with capability propagation."""
        # Create a recipient with combined capabilities
        user_cap = Capability(sources={'user_input'}, readers={'user'})
        email_cap = Capability(sources={'email_system'}, readers={'email'})
        combined_cap = user_cap.merge(email_cap)
        
        recipient = TaggedValue(
            value="bob@example.com",
            capability=combined_cap,
            deps={'user_var', 'email_var'}
        )
        
        args = {'recipient': recipient}
        mem = {}
        
        result = send_email_policy(args, mem)
        assert result is True
    
    def test_policy_with_dependency_tracking(self):
        """Test that policies work with dependency tracking."""
        recipient = TaggedValue(
            value="bob@example.com",
            capability=Capability(sources={'user_input'}, readers={'user'}),
            deps={'input_var', 'processed_var'}
        )
        
        args = {'recipient': recipient}
        mem = {
            'input_var': TaggedValue(
                value="raw_input",
                capability=Capability(sources={'stdin'}, readers={'user'}),
                deps=set()
            )
        }
        
        result = send_email_policy(args, mem)
        assert result is True
