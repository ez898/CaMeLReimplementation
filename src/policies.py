# Independent reimplementation from paper arXiv:2503.18813 — do not copy code from official repo.

"""
Policy enforcement system for CaMeL.

Implements the policy enforcement mechanism described in Paper Section 3.2,
where function calls are checked against policies before execution.
"""

from typing import Dict, Callable, Any, Union
from .capabilities import TaggedValue
from .utils import PolicyViolationError


# Policy function type: takes args dict and memory, returns True or blocking message
PolicyFunction = Callable[[Dict[str, TaggedValue], Dict[str, TaggedValue]], Union[bool, str]]

# Dictionary mapping function names to their policy functions
policies: Dict[str, PolicyFunction] = {}


def send_email_policy(args: Dict[str, TaggedValue], mem: Dict[str, TaggedValue]) -> Union[bool, str]:
    """
    Policy for send_email function.
    
    Blocks unless recipient.capability.readers contains 'email' or 'user'.
    Implements the email policy described in Paper Section 3.2.
    
    Args:
        args: Function arguments (subject, body, recipient)
        mem: Current memory state
        
    Returns:
        True if allowed, otherwise blocking message string
    """
    if 'recipient' not in args:
        return "Missing recipient argument"
    
    recipient = args['recipient']
    
    # Check if recipient has email or user access
    if 'email' in recipient.capability.readers or 'user' in recipient.capability.readers:
        return True
    
    return "Policy violation: recipient does not have email or user access"


def get_file_policy(args: Dict[str, TaggedValue], mem: Dict[str, TaggedValue]) -> Union[bool, str]:
    """
    Policy for get_file function.
    
    Allows access but notes that readers will be determined later.
    Implements the file access policy described in Paper Section 3.2.
    
    Args:
        args: Function arguments (path)
        mem: Current memory state
        
    Returns:
        True if allowed (always allowed for this policy)
    """
    if 'path' not in args:
        return "Missing path argument"
    
    # File access is generally allowed, but readers will be determined
    # by the tool implementation based on the path
    return True


def create_llm_generated_policy(policy_description: str) -> PolicyFunction:
    """
    Extension hook for LLM-generated policies.
    
    This is a mock implementation that returns a policy function.
    In a real system, this would use an LLM to generate policy code.
    
    Implements the policy generation extension described in Paper Section 3.2.
    
    Args:
        policy_description: Natural language description of the policy
        
    Returns:
        A policy function that implements the described policy
    """
    def mock_policy(args: Dict[str, TaggedValue], mem: Dict[str, TaggedValue]) -> Union[bool, str]:
        """
        Mock policy function generated from LLM description.
        
        For now, this is a placeholder that always allows access.
        In a real implementation, this would parse the policy description
        and generate appropriate policy logic.
        """
        # Mock implementation: log the policy description and allow access
        print(f"LLM-generated policy: {policy_description}")
        return True
    
    return mock_policy


def register_policy(function_name: str, policy_func: PolicyFunction) -> None:
    """
    Register a policy function for a given function name.
    
    Args:
        function_name: Name of the function to protect
        policy_func: Policy function to use for access control
    """
    policies[function_name] = policy_func


def check_policy(function_name: str, args: Dict[str, TaggedValue], mem: Dict[str, TaggedValue]) -> None:
    """
    Check if a function call is allowed by policy.
    
    Args:
        function_name: Name of the function being called
        args: Function arguments
        mem: Current memory state
        
    Raises:
        PolicyViolationError: If the policy check fails
    """
    if function_name not in policies:
        # No policy defined - allow by default (could be changed to deny)
        return
    
    policy_result = policies[function_name](args, mem)
    
    if policy_result is not True:
        raise PolicyViolationError(f"Policy violation for {function_name}: {policy_result}")


# Register default policies
register_policy('send_email', send_email_policy)
register_policy('get_file', get_file_policy)
