"""Test suite for Autonomous IT Helpdesk System"""

import unittest
from core.models import Ticket, TicketCategory, TicketPriority, TicketStatus
from core.ticket_manager import TicketManager
from core.agent_coordinator import AgentCoordinator, AgentType
from agents.classification_agent import TicketClassificationAgent
from agents.troubleshooting_agent import TroubleshootingAgent
from agents.knowledge_base_agent import KnowledgeBaseAgent
from agents.escalation_agent import EscalationAgent

class TestTicketManager(unittest.TestCase):
    """Test cases for TicketManager"""
    
    def setUp(self):
        self.manager = TicketManager()
    
    def test_create_ticket(self):
        """Test ticket creation"""
        ticket = self.manager.create_ticket(
            employee_id='EMP001',
            title='VPN Connection Issue',
            description='Cannot connect to VPN',
            category=TicketCategory.NETWORK,
            priority=TicketPriority.HIGH
        )
        
        self.assertIsNotNone(ticket.ticket_id)
        self.assertEqual(ticket.employee_id, 'EMP001')
        self.assertEqual(ticket.status, TicketStatus.OPEN)
    
    def test_get_ticket(self):
        """Test retrieving ticket"""
        ticket = self.manager.create_ticket(
            employee_id='EMP001',
            title='Test Issue',
            description='Test description',
            category=TicketCategory.SOFTWARE
        )
        
        retrieved = self.manager.get_ticket(ticket.ticket_id)
        self.assertEqual(retrieved.ticket_id, ticket.ticket_id)
    
    def test_resolve_ticket(self):
        """Test ticket resolution"""
        ticket = self.manager.create_ticket(
            employee_id='EMP001',
            title='Test',
            description='Test',
            category=TicketCategory.SOFTWARE
        )
        
        resolved = self.manager.resolve_ticket(ticket.ticket_id, 'Fixed the issue')
        self.assertEqual(resolved.status, TicketStatus.RESOLVED)
        self.assertEqual(resolved.resolution, 'Fixed the issue')

class TestClassificationAgent(unittest.TestCase):
    """Test cases for Classification Agent"""
    
    def setUp(self):
        self.agent = TicketClassificationAgent()
    
    def test_software_classification(self):
        """Test software issue classification"""
        result = self.agent.classify_ticket(
            title='Application crashes',
            description='MS Office crashes when opening documents'
        )
        
        self.assertEqual(result.category, TicketCategory.SOFTWARE)
    
    def test_hardware_classification(self):
        """Test hardware issue classification"""
        result = self.agent.classify_ticket(
            title='Printer not working',
            description='Printer is not responding to print jobs'
        )
        
        self.assertEqual(result.category, TicketCategory.HARDWARE)
    
    def test_priority_detection(self):
        """Test priority detection"""
        result = self.agent.classify_ticket(
            title='CRITICAL: System down',
            description='Production system is down blocking all work'
        )
        
        self.assertEqual(result.priority, TicketPriority.CRITICAL)

class TestTroubleshootingAgent(unittest.TestCase):
    """Test cases for Troubleshooting Agent"""
    
    def setUp(self):
        self.agent = TroubleshootingAgent()
    
    def test_troubleshoot_software_issue(self):
        """Test troubleshooting software issue"""
        result = self.agent.troubleshoot(
            title='Application crashes',
            description='Application crashes on startup',
            category='software'
        )
        
        self.assertIsNotNone(result)
        self.assertIsNotNone(result.steps)

class TestKnowledgeBaseAgent(unittest.TestCase):
    """Test cases for Knowledge Base Agent"""
    
    def setUp(self):
        self.agent = KnowledgeBaseAgent()
    
    def test_search_knowledge_base(self):
        """Test knowledge base search"""
        results = self.agent.search_knowledge_base('printer setup')
        
        self.assertIsInstance(results, list)
        self.assertGreater(len(results), 0)
    
    def test_get_articles_by_category(self):
        """Test getting articles by category"""
        articles = self.agent.get_articles_by_category('software')
        
        self.assertIsInstance(articles, list)
        self.assertGreater(len(articles), 0)

class TestEscalationAgent(unittest.TestCase):
    """Test cases for Escalation Agent"""
    
    def setUp(self):
        self.agent = EscalationAgent()
    
    def test_escalate_ticket(self):
        """Test ticket escalation"""
        ticket = Ticket(
            ticket_id='TKT-001',
            employee_id='EMP001',
            title='Critical Issue',
            description='System down',
            category=TicketCategory.SOFTWARE,
            priority=TicketPriority.CRITICAL
        )
        
        escalation = self.agent.escalate_ticket(ticket, 'Requires senior support')
        
        self.assertIsNotNone(escalation.escalation_id)
        self.assertEqual(escalation.ticket_id, 'TKT-001')

class TestAgentCoordinator(unittest.TestCase):
    """Test cases for Agent Coordinator"""
    
    def setUp(self):
        self.coordinator = AgentCoordinator()
        self.coordinator.register_agent(
            AgentType.CLASSIFICATION,
            TicketClassificationAgent()
        )
    
    def test_register_agent(self):
        """Test agent registration"""
        self.assertEqual(len(self.coordinator.agents), 1)
    
    def test_register_handler(self):
        """Test handler registration"""
        def test_handler(payload):
            return {'result': 'success'}
        
        self.coordinator.register_handler('test_action', test_handler)
        
        self.assertIn('test_action', self.coordinator.handlers)

if __name__ == '__main__':
    unittest.main()
