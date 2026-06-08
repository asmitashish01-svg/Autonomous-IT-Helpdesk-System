"""Escalation Agent"""

from typing import Dict, Any, Optional, List
from datetime import datetime
from ..core.models import Ticket, TicketStatus, EscalationTicket, TicketPriority
from ..core.logger import setup_logger

logger = setup_logger(__name__)

class EscalationAgent:
    """Agent for handling ticket escalation"""
    
    def __init__(self):
        """Initialize escalation agent"""
        self.name = "EscalationAgent"
        self.model = "gemini-2.0-pro"
        self.escalations_handled = 0
        self.escalations = {}
        
        # Escalation routing rules
        self.escalation_routes = {
            'software': 'Software Support Department',
            'hardware': 'Hardware Support Department',
            'access': 'Access Management Team',
            'network': 'Network Operations Center',
            'email': 'Email Support Team',
            'other': 'General IT Support',
        }
        
        logger.info(f"Agent initialized: {self.name}")
    
    def evaluate_for_escalation(
        self,
        ticket: Ticket,
        troubleshooting_failed: bool = False,
        reason: Optional[str] = None
    ) -> bool:
        """
        Evaluate if a ticket should be escalated
        
        Args:
            ticket: Ticket to evaluate
            troubleshooting_failed: Whether troubleshooting failed
            reason: Escalation reason
        
        Returns:
            True if should escalate, False otherwise
        """
        logger.info(f"Evaluating ticket for escalation: {ticket.ticket_id}")
        
        # Check escalation criteria
        should_escalate = (
            ticket.priority == TicketPriority.CRITICAL or
            troubleshooting_failed or
            self._check_sla_breach(ticket) or
            self._check_business_impact(ticket)
        )
        
        if should_escalate:
            logger.info(f"Ticket {ticket.ticket_id} marked for escalation")
        
        return should_escalate
    
    def escalate_ticket(
        self,
        ticket: Ticket,
        reason: str,
        additional_notes: Optional[str] = None
    ) -> Optional[EscalationTicket]:
        """
        Escalate a ticket to appropriate department
        
        Args:
            ticket: Ticket to escalate
            reason: Escalation reason
            additional_notes: Additional notes for escalation
        
        Returns:
            Escalation ticket or None
        """
        logger.warning(f"Escalating ticket: {ticket.ticket_id} - Reason: {reason}")
        
        # Determine escalation destination
        escalate_to = self._determine_escalation_path(ticket)
        
        # Create escalation record
        escalation_id = f"ESC-{ticket.ticket_id[-6:]}"
        
        escalation = EscalationTicket(
            escalation_id=escalation_id,
            ticket_id=ticket.ticket_id,
            reason=reason,
            escalated_to=escalate_to,
            priority=ticket.priority,
            notes=additional_notes or f"Auto-escalation due to: {reason}",
        )
        
        self.escalations[escalation_id] = escalation
        self.escalations_handled += 1
        
        logger.info(f"Ticket escalated to: {escalate_to}")
        
        return escalation
    
    def _determine_escalation_path(self, ticket: Ticket) -> str:
        """Determine where ticket should be escalated"""
        category = ticket.category.value
        priority = ticket.priority
        
        # Route based on category and priority
        if priority == TicketPriority.CRITICAL:
            return f"{self.escalation_routes.get(category, 'General IT Support')} - CRITICAL QUEUE"
        elif priority == TicketPriority.HIGH:
            return f"{self.escalation_routes.get(category, 'General IT Support')} - HIGH PRIORITY"
        else:
            return self.escalation_routes.get(category, 'General IT Support')
    
    def _check_sla_breach(self, ticket: Ticket) -> bool:
        """Check if ticket has breached SLA"""
        # Define SLA times (in minutes)
        sla_times = {
            TicketPriority.CRITICAL: 30,
            TicketPriority.HIGH: 120,
            TicketPriority.MEDIUM: 480,
            TicketPriority.LOW: 1440,
        }
        
        sla_minutes = sla_times.get(ticket.priority, 1440)
        time_elapsed = (datetime.now() - ticket.created_at).total_seconds() / 60
        
        return time_elapsed > sla_minutes
    
    def _check_business_impact(self, ticket: Ticket) -> bool:
        """Check if ticket has significant business impact"""
        # Check metadata for business impact indicators
        impact = ticket.metadata.get('business_impact', 'low')
        
        return impact in ['high', 'critical', 'production_down']
    
    def assign_escalated_ticket(
        self,
        escalation_id: str,
        assigned_to: str
    ) -> bool:
        """
        Assign escalated ticket to team member
        
        Args:
            escalation_id: Escalation ID
            assigned_to: Team member name/ID
        
        Returns:
            True if successful, False otherwise
        """
        if escalation_id not in self.escalations:
            logger.warning(f"Escalation not found: {escalation_id}")
            return False
        
        escalation = self.escalations[escalation_id]
        escalation.notes = f"{escalation.notes}\nAssigned to: {assigned_to}"
        
        logger.info(f"Escalation {escalation_id} assigned to {assigned_to}")
        return True
    
    def update_escalation_status(
        self,
        escalation_id: str,
        status: str,
        notes: Optional[str] = None
    ) -> bool:
        """
        Update escalation status
        
        Args:
            escalation_id: Escalation ID
            status: New status
            notes: Status update notes
        
        Returns:
            True if successful, False otherwise
        """
        if escalation_id not in self.escalations:
            logger.warning(f"Escalation not found: {escalation_id}")
            return False
        
        escalation = self.escalations[escalation_id]
        if notes:
            escalation.notes = f"{escalation.notes}\n[{status}] {notes}"
        
        logger.info(f"Escalation {escalation_id} status updated to: {status}")
        return True
    
    def get_escalation(self, escalation_id: str) -> Optional[Dict[str, Any]]:
        """Get escalation by ID"""
        escalation = self.escalations.get(escalation_id)
        if escalation:
            return escalation.to_dict()
        return None
    
    def get_pending_escalations(self) -> List[Dict[str, Any]]:
        """Get all pending escalations"""
        return [e.to_dict() for e in self.escalations.values()]
    
    def close_escalation(
        self,
        escalation_id: str,
        resolution: str
    ) -> bool:
        """
        Close escalation
        
        Args:
            escalation_id: Escalation ID
            resolution: Resolution description
        
        Returns:
            True if successful, False otherwise
        """
        if escalation_id not in self.escalations:
            logger.warning(f"Escalation not found: {escalation_id}")
            return False
        
        escalation = self.escalations[escalation_id]
        escalation.notes = f"{escalation.notes}\n[RESOLVED] {resolution}"
        
        logger.info(f"Escalation {escalation_id} closed")
        return True
    
    def get_escalation_queue(self, escalate_to: Optional[str] = None) -> List[Dict[str, Any]]:
        """
        Get escalation queue filtered by department
        
        Args:
            escalate_to: Optional department filter
        
        Returns:
            List of escalations in queue
        """
        escalations = self.escalations.values()
        
        if escalate_to:
            escalations = [e for e in escalations if escalate_to in e.escalated_to]
        
        # Sort by priority and date
        escalations = sorted(
            escalations,
            key=lambda x: (
                {'critical': 0, 'high': 1, 'medium': 2, 'low': 3}.get(x.priority.value, 4),
                x.escalated_at
            )
        )
        
        return [e.to_dict() for e in escalations]
    
    def get_statistics(self) -> Dict[str, Any]:
        """Get agent statistics"""
        return {
            'agent_name': self.name,
            'model': self.model,
            'escalations_handled': self.escalations_handled,
            'pending_escalations': len(self.escalations),
            'average_priority': self._calculate_average_priority(),
        }
    
    def _calculate_average_priority(self) -> str:
        """Calculate average priority of escalations"""
        if not self.escalations:
            return 'none'
        
        priority_values = {
            'critical': 4,
            'high': 3,
            'medium': 2,
            'low': 1,
        }
        
        total = sum(
            priority_values.get(e.priority.value, 0)
            for e in self.escalations.values()
        )
        
        average = total / len(self.escalations)
        
        if average >= 3.5:
            return 'critical'
        elif average >= 2.5:
            return 'high'
        elif average >= 1.5:
            return 'medium'
        else:
            return 'low'
