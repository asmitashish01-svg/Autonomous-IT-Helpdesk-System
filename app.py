"""Main Flask Application for Autonomous IT Helpdesk System"""

from flask import Flask, request, jsonify
from flask_cors import CORS
from typing import Dict, Any
import os
from datetime import datetime

# Import core components
from core.config import config
from core.logger import setup_logger
from core.ticket_manager import TicketManager
from core.agent_coordinator import AgentCoordinator, AgentType

# Import agents
from agents.classification_agent import TicketClassificationAgent
from agents.troubleshooting_agent import TroubleshootingAgent
from agents.knowledge_base_agent import KnowledgeBaseAgent
from agents.escalation_agent import EscalationAgent

# Import MCP servers
from mcp_servers.jira_mcp import JiraMCP
from mcp_servers.confluence_mcp import ConfluenceMCP
from mcp_servers.active_directory_mcp import ActiveDirectoryMCP

# Import UI components
from ui_components.support_portal import EmployeeSupportPortal
from ui_components.chatbot_interface import ChatbotInterface
from ui_components.ticket_dashboard import TicketDashboard
from ui_components.knowledge_search_portal import KnowledgeSearchPortal

# Setup logging
logger = setup_logger(__name__)

# Initialize Flask app
app = Flask(__name__)
app.config['JSON_SORT_KEYS'] = False
CORS(app)

# Initialize components
ticket_manager = TicketManager()
agent_coordinator = AgentCoordinator()

# Initialize agents
classification_agent = TicketClassificationAgent()
troubleshooting_agent = TroubleshootingAgent()
knowledge_base_agent = KnowledgeBaseAgent()
escalation_agent = EscalationAgent()

# Register agents with coordinator
agent_coordinator.register_agent(AgentType.CLASSIFICATION, classification_agent)
agent_coordinator.register_agent(AgentType.TROUBLESHOOTING, troubleshooting_agent)
agent_coordinator.register_agent(AgentType.KNOWLEDGE_BASE, knowledge_base_agent)
agent_coordinator.register_agent(AgentType.ESCALATION, escalation_agent)

# Initialize MCP servers
jira_mcp = JiraMCP()
confluence_mcp = ConfluenceMCP()
ad_mcp = ActiveDirectoryMCP()

# Initialize UI components
support_portal = EmployeeSupportPortal()
chatbot = ChatbotInterface()
dashboard = TicketDashboard()
knowledge_portal = KnowledgeSearchPortal()

# ===== Health Check Endpoints =====

@app.route('/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'timestamp': datetime.now().isoformat(),
        'application': config.app_name,
        'version': config.app_version,
    }), 200

@app.route('/status', methods=['GET'])
def system_status():
    """Get system status"""
    return jsonify({
        'status': 'operational',
        'agents': {
            'classification': 'active',
            'troubleshooting': 'active',
            'knowledge_base': 'active',
            'escalation': 'active',
        },
        'mcp_servers': {
            'jira': 'connected',
            'confluence': 'connected',
            'active_directory': 'connected',
        },
        'timestamp': datetime.now().isoformat(),
    }), 200

# ===== Ticket Management Endpoints =====

@app.route('/api/tickets', methods=['POST'])
def create_ticket():
    """Create a new support ticket"""
    try:
        data = request.json
        
        # Create ticket
        ticket = ticket_manager.create_ticket(
            employee_id=data.get('employee_id'),
            title=data.get('title'),
            description=data.get('description'),
            category=data.get('category'),
            priority=data.get('priority', 'medium')
        )
        
        # Classify ticket using AI agent
        classification = classification_agent.classify_ticket(
            title=ticket.title,
            description=ticket.description
        )
        
        # Update ticket with classification
        ticket_manager.update_ticket(
            ticket.ticket_id,
            category=classification.category,
            priority=classification.priority,
            metadata={
                **ticket.metadata,
                'classification_confidence': classification.confidence,
                'suggested_action': classification.suggested_action,
            }
        )
        
        logger.info(f"Ticket created: {ticket.ticket_id}")
        
        return jsonify(ticket.to_dict()), 201
    except Exception as e:
        logger.error(f"Error creating ticket: {str(e)}")
        return jsonify({'error': str(e)}), 400

@app.route('/api/tickets/<ticket_id>', methods=['GET'])
def get_ticket(ticket_id):
    """Get ticket details"""
    try:
        ticket = ticket_manager.get_ticket(ticket_id)
        if not ticket:
            return jsonify({'error': 'Ticket not found'}), 404
        
        return jsonify(ticket.to_dict()), 200
    except Exception as e:
        logger.error(f"Error retrieving ticket: {str(e)}")
        return jsonify({'error': str(e)}), 400

@app.route('/api/tickets/<ticket_id>', methods=['PUT'])
def update_ticket(ticket_id):
    """Update ticket"""
    try:
        data = request.json
        updated_ticket = ticket_manager.update_ticket(ticket_id, **data)
        
        if not updated_ticket:
            return jsonify({'error': 'Ticket not found'}), 404
        
        return jsonify(updated_ticket.to_dict()), 200
    except Exception as e:
        logger.error(f"Error updating ticket: {str(e)}")
        return jsonify({'error': str(e)}), 400

@app.route('/api/tickets/employee/<employee_id>', methods=['GET'])
def get_employee_tickets(employee_id):
    """Get all tickets for an employee"""
    try:
        tickets = ticket_manager.get_tickets_by_employee(employee_id)
        return jsonify({
            'employee_id': employee_id,
            'tickets': [t.to_dict() for t in tickets],
            'total': len(tickets),
        }), 200
    except Exception as e:
        logger.error(f"Error retrieving employee tickets: {str(e)}")
        return jsonify({'error': str(e)}), 400

@app.route('/api/tickets', methods=['GET'])
def list_tickets():
    """List all tickets"""
    try:
        status = request.args.get('status')
        
        if status:
            tickets = ticket_manager.get_tickets_by_status(status)
        else:
            tickets = list(ticket_manager.tickets.values())
        
        return jsonify({
            'total': len(tickets),
            'tickets': [t.to_dict() for t in tickets],
        }), 200
    except Exception as e:
        logger.error(f"Error listing tickets: {str(e)}")
        return jsonify({'error': str(e)}), 400

# ===== Agent Endpoints =====

@app.route('/api/agents/troubleshoot', methods=['POST'])
def troubleshoot():
    """Get troubleshooting solution"""
    try:
        data = request.json
        
        result = troubleshooting_agent.troubleshoot(
            title=data.get('title'),
            description=data.get('description'),
            category=data.get('category'),
        )
        
        return jsonify({
            'resolved': result.resolved,
            'solution': result.solution,
            'steps': result.steps,
            'escalation_needed': result.escalation_needed,
            'escalation_reason': result.escalation_reason,
        }), 200
    except Exception as e:
        logger.error(f"Error troubleshooting: {str(e)}")
        return jsonify({'error': str(e)}), 400

@app.route('/api/agents/classify', methods=['POST'])
def classify_ticket_endpoint():
    """Classify a ticket"""
    try:
        data = request.json
        
        result = classification_agent.classify_ticket(
            title=data.get('title'),
            description=data.get('description'),
        )
        
        return jsonify({
            'category': result.category.value,
            'priority': result.priority.value,
            'confidence': result.confidence,
            'suggested_action': result.suggested_action,
            'tags': result.tags,
        }), 200
    except Exception as e:
        logger.error(f"Error classifying: {str(e)}")
        return jsonify({'error': str(e)}), 400

@app.route('/api/agents/escalate', methods=['POST'])
def escalate_ticket_endpoint():
    """Escalate a ticket"""
    try:
        data = request.json
        
        ticket = ticket_manager.get_ticket(data.get('ticket_id'))
        if not ticket:
            return jsonify({'error': 'Ticket not found'}), 404
        
        escalation = escalation_agent.escalate_ticket(
            ticket=ticket,
            reason=data.get('reason'),
        )
        
        # Update ticket status
        ticket_manager.escalate_ticket(ticket.ticket_id, data.get('reason'))
        
        return jsonify(escalation.to_dict()), 200
    except Exception as e:
        logger.error(f"Error escalating: {str(e)}")
        return jsonify({'error': str(e)}), 400

# ===== Knowledge Base Endpoints =====

@app.route('/api/knowledge/search', methods=['GET'])
def search_knowledge():
    """Search knowledge base"""
    try:
        query = request.args.get('q', '')
        category = request.args.get('category')
        limit = int(request.args.get('limit', 10))
        
        results = knowledge_base_agent.search_knowledge_base(
            query=query,
            category=category,
            limit=limit
        )
        
        return jsonify({
            'query': query,
            'results': results,
            'total': len(results),
        }), 200
    except Exception as e:
        logger.error(f"Error searching knowledge base: {str(e)}")
        return jsonify({'error': str(e)}), 400

@app.route('/api/knowledge/articles/<article_id>', methods=['GET'])
def get_knowledge_article(article_id):
    """Get knowledge article"""
    try:
        article = knowledge_base_agent.get_article(article_id)
        
        if not article:
            return jsonify({'error': 'Article not found'}), 404
        
        return jsonify(article), 200
    except Exception as e:
        logger.error(f"Error retrieving article: {str(e)}")
        return jsonify({'error': str(e)}), 400

# ===== Dashboard Endpoints =====

@app.route('/api/dashboard', methods=['GET'])
def get_dashboard():
    """Get dashboard data"""
    try:
        stats = ticket_manager.get_statistics()
        
        return jsonify({
            'tickets': stats,
            'agents': {
                'classification': classification_agent.get_statistics(),
                'troubleshooting': troubleshooting_agent.get_statistics(),
                'knowledge_base': knowledge_base_agent.get_statistics(),
                'escalation': escalation_agent.get_statistics(),
            }
        }), 200
    except Exception as e:
        logger.error(f"Error getting dashboard: {str(e)}")
        return jsonify({'error': str(e)}), 400

# ===== Chatbot Endpoints =====

@app.route('/api/chatbot/start', methods=['POST'])
def start_conversation():
    """Start chatbot conversation"""
    try:
        data = request.json
        
        response = chatbot.start_conversation(
            user_id=data.get('user_id'),
            session_id=data.get('session_id')
        )
        
        return jsonify(response), 200
    except Exception as e:
        logger.error(f"Error starting conversation: {str(e)}")
        return jsonify({'error': str(e)}), 400

@app.route('/api/chatbot/message', methods=['POST'])
def send_message():
    """Send message to chatbot"""
    try:
        data = request.json
        
        response = chatbot.process_message(
            session_id=data.get('session_id'),
            message=data.get('message'),
            user_id=data.get('user_id')
        )
        
        return jsonify(response), 200
    except Exception as e:
        logger.error(f"Error processing message: {str(e)}")
        return jsonify({'error': str(e)}), 400

# ===== Error Handlers =====

@app.errorhandler(404)
def not_found(error):
    """Handle 404 errors"""
    return jsonify({'error': 'Endpoint not found'}), 404

@app.errorhandler(500)
def internal_error(error):
    """Handle 500 errors"""
    logger.error(f"Internal server error: {str(error)}")
    return jsonify({'error': 'Internal server error'}), 500

# ===== Entry Point =====

if __name__ == '__main__':
    logger.info(f"Starting {config.app_name} v{config.app_version}")
    app.run(
        host=config.ui_host,
        port=config.ui_port,
        debug=config.debug
    )
