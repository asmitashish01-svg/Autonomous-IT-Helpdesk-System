"""Sample/Demo data and usage examples"""

from core.models import Ticket, TicketCategory, TicketPriority
from core.ticket_manager import TicketManager
from agents.classification_agent import TicketClassificationAgent
from agents.troubleshooting_agent import TroubleshootingAgent
from agents.knowledge_base_agent import KnowledgeBaseAgent
from agents.escalation_agent import EscalationAgent

def create_sample_tickets():
    """Create sample tickets for demo"""
    manager = TicketManager()
    
    sample_issues = [
        {
            'employee_id': 'EMP001',
            'title': 'Cannot connect to VPN',
            'description': 'VPN connection fails with authentication error',
            'category': TicketCategory.NETWORK,
        },
        {
            'employee_id': 'EMP002',
            'title': 'Printer offline',
            'description': 'Network printer not responding to print requests',
            'category': TicketCategory.HARDWARE,
        },
        {
            'employee_id': 'EMP003',
            'title': 'MS Office license error',
            'description': 'Getting license activation error when opening Word',
            'category': TicketCategory.SOFTWARE,
        },
        {
            'employee_id': 'EMP004',
            'title': 'Need access to shared drive',
            'description': 'Cannot access the Marketing shared folder',
            'category': TicketCategory.ACCESS,
        },
        {
            'employee_id': 'EMP005',
            'title': 'Email sync not working',
            'description': 'Outlook not syncing emails on mobile device',
            'category': TicketCategory.EMAIL,
        },
    ]
    
    tickets = []
    for issue in sample_issues:
        ticket = manager.create_ticket(**issue)
        tickets.append(ticket)
    
    return tickets

def demo_classification():
    """Demo ticket classification"""
    print("\n" + "="*60)
    print("TICKET CLASSIFICATION DEMO")
    print("="*60)
    
    agent = TicketClassificationAgent()
    
    test_issues = [
        {
            'title': 'Application crashes repeatedly',
            'description': 'Excel crashes when opening large spreadsheets'
        },
        {
            'title': 'URGENT: Cannot login',
            'description': 'System blocked after too many login attempts'
        },
        {
            'title': 'Printer not printing',
            'description': 'Queue stuck, printer showing offline'
        },
    ]
    
    for issue in test_issues:
        result = agent.classify_ticket(**issue)
        print(f"\nTitle: {issue['title']}")
        print(f"Category: {result.category.value}")
        print(f"Priority: {result.priority.value}")
        print(f"Confidence: {result.confidence:.2%}")
        print(f"Action: {result.suggested_action}")

def demo_troubleshooting():
    """Demo troubleshooting"""
    print("\n" + "="*60)
    print("TROUBLESHOOTING DEMO")
    print("="*60)
    
    agent = TroubleshootingAgent()
    
    result = agent.troubleshoot(
        title='Cannot connect to VPN',
        description='VPN shows connection error after authentication',
        category='network'
    )
    
    print(f"\nIssue: Cannot connect to VPN")
    print(f"Resolved: {result.resolved}")
    print(f"Solution: {result.solution}")
    print(f"Steps:")
    for i, step in enumerate(result.steps, 1):
        print(f"  {i}. {step}")
    print(f"Escalation Needed: {result.escalation_needed}")

def demo_knowledge_base():
    """Demo knowledge base search"""
    print("\n" + "="*60)
    print("KNOWLEDGE BASE SEARCH DEMO")
    print("="*60)
    
    agent = KnowledgeBaseAgent()
    
    results = agent.search_knowledge_base('printer troubleshooting', limit=3)
    
    print(f"\nSearch Results for 'printer troubleshooting':")
    for article in results:
        print(f"\n  ID: {article['article_id']}")
        print(f"  Title: {article['title']}")
        print(f"  Category: {article['category']}")
        print(f"  Relevance: {article['relevance_score']:.2%}")

def demo_escalation():
    """Demo ticket escalation"""
    print("\n" + "="*60)
    print("TICKET ESCALATION DEMO")
    print("="*60)
    
    manager = TicketManager()
    escalation_agent = EscalationAgent()
    
    # Create a sample ticket
    ticket = manager.create_ticket(
        employee_id='EMP006',
        title='Critical System Issue',
        description='Production database connection lost',
        category=TicketCategory.SOFTWARE,
        priority=TicketPriority.CRITICAL
    )
    
    # Escalate it
    escalation = escalation_agent.escalate_ticket(
        ticket=ticket,
        reason='Critical production issue requiring immediate attention'
    )
    
    print(f"\nTicket: {ticket.ticket_id}")
    print(f"Escalated to: {escalation.escalated_to}")
    print(f"Reason: {escalation.reason}")
    print(f"Priority: {escalation.priority.value}")

def main():
    """Run all demos"""
    print("\n" + "="*60)
    print("AUTONOMOUS IT HELPDESK SYSTEM - DEMO")
    print("="*60)
    
    # Demo ticket creation
    print("\nCreating sample tickets...")
    tickets = create_sample_tickets()
    print(f"✓ Created {len(tickets)} sample tickets")
    
    # Run demos
    demo_classification()
    demo_troubleshooting()
    demo_knowledge_base()
    demo_escalation()
    
    print("\n" + "="*60)
    print("DEMO COMPLETE")
    print("="*60 + "\n")

if __name__ == '__main__':
    main()
