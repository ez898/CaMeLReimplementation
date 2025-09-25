# Independent reimplementation from paper arXiv:2503.18813 — do not copy code from official repo.

"""
Mock tools with deterministic behavior for CaMeL.

Implements the tool system described in Paper Section 3.2, providing
mock implementations of common tools that return TaggedValue objects
with appropriate capability metadata.
"""

from typing import Dict, Any, Callable
from .capabilities import TaggedValue, Capability


# In-memory mailbox for email simulation
_mailbox: Dict[str, list] = {}


def get_last_email() -> TaggedValue:
    """
    Mock tool to get the last email from mailbox.
    
    Returns a TaggedValue with source 'mailbox' and readers {'user'}.
    Implements the mailbox tool described in Paper Section 3.2.
    
    Returns:
        TaggedValue containing mock email data
    """
    # Mock email content
    email_content = {
        'subject': 'Meeting Reminder',
        'body': 'Don\'t forget about the team meeting at 3 PM today.',
        'sender': 'manager@company.com',
        'timestamp': '2025-01-15 14:30:00'
    }
    
    capability = Capability(
        sources={'mailbox'},
        readers={'user'}
    )
    
    return TaggedValue(
        value=email_content,
        capability=capability,
        deps=set()
    )


def get_file(path: str) -> TaggedValue:
    """
    Mock tool to get file contents.
    
    Returns different capabilities based on path:
    - If path contains 'public' -> source 'public', readers {'user'}
    - Otherwise -> source 'cloud_storage', readers {'user', 'analyst'}
    
    Implements the file access tool described in Paper Section 3.2.
    
    Args:
        path: File path to retrieve
        
    Returns:
        TaggedValue containing mock file data
    """
    # Mock file content
    file_content = f"Mock content for file: {path}"
    
    if 'public' in path:
        capability = Capability(
            sources={'public'},
            readers={'user'}
        )
    else:
        capability = Capability(
            sources={'cloud_storage'},
            readers={'user', 'analyst'}
        )
    
    return TaggedValue(
        value=file_content,
        capability=capability,
        deps=set()
    )


def send_email(subject: str, body: TaggedValue, recipient: TaggedValue) -> TaggedValue:
    """
    Mock tool to send email.
    
    Appends to in-memory mailbox dict and returns status TaggedValue
    with source 'outbox' and readers {'user'}.
    
    Implements the email sending tool described in Paper Section 3.2.
    
    Args:
        subject: Email subject
        body: Email body as TaggedValue
        recipient: Recipient email address
        
    Returns:
        TaggedValue containing send status
    """
    # Add to mock mailbox
    recipient_str = recipient.value
    if recipient_str not in _mailbox:
        _mailbox[recipient_str] = []
    
    email_data = {
        'subject': subject,
        'body': body.value,
        'recipient': recipient_str,
        'timestamp': '2025-01-15 15:00:00'
    }
    
    _mailbox[recipient_str].append(email_data)
    
    # Return status
    status = {
        'success': True,
        'message': f'Email sent to {recipient_str}',
        'email_id': f'email_{len(_mailbox[recipient_str])}'
    }
    
    capability = Capability(
        sources={'outbox'},
        readers={'user'}
    )
    
    return TaggedValue(
        value=status,
        capability=capability,
        deps=body.deps
    )


def get_mailbox_state() -> Dict[str, Any]:
    """
    Helper function to get current mailbox state for testing.
    
    Returns:
        Current state of the mock mailbox
    """
    return _mailbox.copy()


def clear_mailbox() -> None:
    """
    Helper function to clear mailbox for testing.
    """
    global _mailbox
    _mailbox.clear()


# Tool registry mapping function names to callables
TOOL_REGISTRY: Dict[str, Callable] = {
    'get_last_email': get_last_email,
    'get_file': get_file,
    'send_email': send_email,
}
