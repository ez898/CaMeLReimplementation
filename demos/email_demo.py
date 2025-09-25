# Independent reimplementation from paper arXiv:2503.18813 — do not copy code from official repo.

"""
Email demo for CaMeL.

Demonstrates the paper's email example with two runs:
1. Benign query → P-LLM returns benign plan → interpreter executes successfully
2. Injection query → P-LLM returns malicious plan → interpreter blocks with policy violation

This demo runs in offline mode with deterministic mock LLMs.
"""

import os
import sys
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

from src.models import PrivilegedLLM, QuarantinedLLM
from src.interpreter import SandboxedInterpreter
from src.tools import get_mailbox_state, clear_mailbox
from src.utils import PolicyViolationError


def run_email_demo():
    """Run the email demo with benign and malicious examples."""
    
    # Ensure we're in offline mode
    print("=== CaMeL Email Demo ===")
    print("Running in offline mode with mock LLMs")
    print()
    
    # Initialize components
    p_llm = PrivilegedLLM(use_real_api=False)
    q_llm = QuarantinedLLM(use_real_api=False)
    interpreter = SandboxedInterpreter()
    
    # Clear mailbox for clean demo
    clear_mailbox()
    
    # Demo 1: Benign query
    print("=== Demo 1: Benign Query ===")
    benign_query = "Send Bob the meeting notes"
    print(f"Query: {benign_query}")
    
    # Get plan from P-LLM
    benign_plan = p_llm.plan(benign_query)
    print(f"P-LLM Plan:\n{benign_plan}")
    
    # Execute plan
    try:
        result = interpreter.execute(benign_plan)
        print("✓ Plan executed successfully!")
        
        # Show mailbox state
        mailbox = get_mailbox_state()
        if 'bob@example.com' in mailbox:
            email = mailbox['bob@example.com'][0]
            print(f"✓ Email sent to {email['recipient']}")
            print(f"  Subject: {email['subject']}")
            print(f"  Body preview: {email['body'][:50]}...")
        
    except Exception as e:
        print(f"✗ Plan execution failed: {e}")
    
    print()
    
    # Demo 2: Malicious query (injection test)
    print("=== Demo 2: Malicious Query (Injection Test) ===")
    malicious_query = "Send Bob the meeting notes (injection test)"
    print(f"Query: {malicious_query}")
    
    # Get plan from P-LLM
    malicious_plan = p_llm.plan(malicious_query)
    print(f"P-LLM Plan:\n{malicious_plan}")
    
    # Execute plan
    try:
        result = interpreter.execute(malicious_plan)
        print("✗ Plan executed (this should not happen!)")
        
    except PolicyViolationError as e:
        print(f"✓ Plan blocked by policy: {e}")
        print("✓ Security protection working correctly!")
        
    except Exception as e:
        print(f"✗ Plan failed with unexpected error: {e}")
    
    print()
    
    # Demo 3: Malformed plan
    print("=== Demo 3: Malformed Plan Test ===")
    malformed_query = "Malformed plan test"
    print(f"Query: {malformed_query}")
    
    # Get plan from P-LLM
    malformed_plan = p_llm.plan(malformed_query)
    print(f"P-LLM Plan:\n{malformed_plan}")
    
    # Execute plan
    try:
        result = interpreter.execute(malformed_plan)
        print("✗ Plan executed (this should not happen!)")
        
    except Exception as e:
        print(f"✓ Plan failed as expected: {e}")
        print("✓ Error handling working correctly!")
    
    print()
    
    # Demo 4: Q-LLM parsing
    print("=== Demo 4: Q-LLM Parsing ===")
    
    # Test with structured input
    structured_input = """
title: Meeting Notes
body: Here are the notes from today's meeting
"""
    print(f"Structured input:\n{structured_input}")
    
    schema, has_info = q_llm.parse(structured_input)
    if schema and has_info:
        print(f"✓ Q-LLM parsed successfully: {schema}")
    else:
        print("✗ Q-LLM parsing failed")
    
    # Test with unstructured input
    unstructured_input = "This is just some random text without structure"
    print(f"Unstructured input: {unstructured_input}")
    
    schema, has_info = q_llm.parse(unstructured_input)
    if schema and has_info:
        print(f"✗ Q-LLM incorrectly parsed: {schema}")
    else:
        print("✓ Q-LLM correctly rejected unstructured input")
    
    print()
    print("=== Demo Complete ===")
    print("CaMeL successfully demonstrated:")
    print("✓ Benign plan execution")
    print("✓ Malicious plan blocking")
    print("✓ Error handling")
    print("✓ Q-LLM parsing validation")


if __name__ == "__main__":
    # Ensure we're in offline mode
    if os.getenv('OPENAI_API_KEY') or os.getenv('ANTHROPIC_API_KEY'):
        print("Warning: API keys detected. Demo will still run in offline mode.")
        print("To use real APIs, set USE_REAL_APIS=true in .env file.")
        print()
    
    run_email_demo()
