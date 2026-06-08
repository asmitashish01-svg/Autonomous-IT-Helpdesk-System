"""Agent Coordinator for managing A2A communication"""

from typing import Dict, Any, Optional, List, Callable
from enum import Enum
from datetime import datetime
from .logger import setup_logger

logger = setup_logger(__name__)

class AgentType(str, Enum):
    """Agent types"""
    CLASSIFICATION = "classification_agent"
    TROUBLESHOOTING = "troubleshooting_agent"
    KNOWLEDGE_BASE = "knowledge_base_agent"
    ESCALATION = "escalation_agent"

class Message:
    """Message for inter-agent communication"""
    
    def __init__(
        self,
        sender: AgentType,
        receiver: AgentType,
        action: str,
        payload: Dict[str, Any],
        message_id: str = None
    ):
        self.message_id = message_id or self._generate_id()
        self.sender = sender
        self.receiver = receiver
        self.action = action
        self.payload = payload
        self.timestamp = datetime.now()
        self.response = None
    
    @staticmethod
    def _generate_id() -> str:
        """Generate unique message ID"""
        import uuid
        return f"MSG-{uuid.uuid4().hex[:8].upper()}"
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert message to dictionary"""
        return {
            'message_id': self.message_id,
            'sender': self.sender.value,
            'receiver': self.receiver.value,
            'action': self.action,
            'payload': self.payload,
            'timestamp': self.timestamp.isoformat(),
            'response': self.response,
        }

class AgentCoordinator:
    """Coordinates communication between agents"""
    
    def __init__(self):
        """Initialize agent coordinator"""
        self.agents: Dict[AgentType, Any] = {}
        self.message_queue: List[Message] = []
        self.message_history: Dict[str, Message] = {}
        self.handlers: Dict[str, Callable] = {}
        logger.info("AgentCoordinator initialized")
    
    def register_agent(self, agent_type: AgentType, agent_instance: Any):
        """
        Register an agent
        
        Args:
            agent_type: Type of agent
            agent_instance: Agent instance
        """
        self.agents[agent_type] = agent_instance
        logger.info(f"Agent registered: {agent_type.value}")
    
    def register_handler(self, action: str, handler: Callable):
        """
        Register handler for a specific action
        
        Args:
            action: Action name
            handler: Handler callable
        """
        self.handlers[action] = handler
        logger.debug(f"Handler registered for action: {action}")
    
    def send_message(
        self,
        sender: AgentType,
        receiver: AgentType,
        action: str,
        payload: Dict[str, Any]
    ) -> Optional[Any]:
        """
        Send message from one agent to another
        
        Args:
            sender: Sending agent
            receiver: Receiving agent
            action: Action to perform
            payload: Message payload
        
        Returns:
            Response from handler
        """
        message = Message(sender, receiver, action, payload)
        self.message_queue.append(message)
        self.message_history[message.message_id] = message
        
        logger.info(
            f"Message sent: {sender.value} → {receiver.value} | "
            f"Action: {action} | ID: {message.message_id}"
        )
        
        # Execute handler if registered
        handler_key = f"{receiver.value}:{action}"
        if handler_key in self.handlers:
            try:
                response = self.handlers[handler_key](payload)
                message.response = response
                logger.debug(f"Handler executed for message {message.message_id}")
                return response
            except Exception as e:
                logger.error(f"Handler error for message {message.message_id}: {str(e)}")
                message.response = {'error': str(e)}
                return None
        else:
            logger.warning(f"No handler registered for {handler_key}")
            return None
    
    def classify_ticket(self, ticket_data: Dict[str, Any]) -> Optional[Dict[str, Any]]:
        """
        Request ticket classification
        
        Args:
            ticket_data: Ticket data to classify
        
        Returns:
            Classification result
        """
        return self.send_message(
            AgentType.ESCALATION,  # Or whoever initiates
            AgentType.CLASSIFICATION,
            "classify",
            ticket_data
        )
    
    def get_troubleshooting(self, ticket_data: Dict[str, Any]) -> Optional[Dict[str, Any]]:
        """
        Request troubleshooting solution
        
        Args:
            ticket_data: Ticket data for troubleshooting
        
        Returns:
            Troubleshooting result
        """
        return self.send_message(
            AgentType.CLASSIFICATION,
            AgentType.TROUBLESHOOTING,
            "troubleshoot",
            ticket_data
        )
    
    def get_knowledge(self, query: str) -> Optional[Dict[str, Any]]:
        """
        Request knowledge base search
        
        Args:
            query: Search query
        
        Returns:
            Knowledge articles
        """
        return self.send_message(
            AgentType.TROUBLESHOOTING,
            AgentType.KNOWLEDGE_BASE,
            "search",
            {'query': query}
        )
    
    def escalate_ticket(self, ticket_data: Dict[str, Any]) -> Optional[Dict[str, Any]]:
        """
        Request ticket escalation
        
        Args:
            ticket_data: Ticket data to escalate
        
        Returns:
            Escalation result
        """
        return self.send_message(
            AgentType.TROUBLESHOOTING,
            AgentType.ESCALATION,
            "escalate",
            ticket_data
        )
    
    def get_message_history(self, message_id: str = None) -> List[Message] | Message:
        """
        Get message history
        
        Args:
            message_id: Optional specific message ID
        
        Returns:
            Message(s) from history
        """
        if message_id:
            return self.message_history.get(message_id)
        return list(self.message_history.values())
    
    def get_statistics(self) -> Dict[str, Any]:
        """Get coordinator statistics"""
        return {
            'total_agents': len(self.agents),
            'registered_agents': [a.value for a in self.agents.keys()],
            'total_messages': len(self.message_history),
            'pending_messages': len(self.message_queue),
            'registered_handlers': len(self.handlers),
        }
