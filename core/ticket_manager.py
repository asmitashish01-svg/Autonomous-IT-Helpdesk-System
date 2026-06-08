"""Ticket Manager for managing ticket lifecycle"""

import uuid
from typing import Dict, List, Optional
from datetime import datetime
from .models import Ticket, TicketStatus, TicketCategory, TicketPriority
from .logger import setup_logger

logger = setup_logger(__name__)

class TicketManager:
    """Manages ticket creation, retrieval, and updates"""
    
    def __init__(self):
        """Initialize ticket manager with in-memory storage"""
        self.tickets: Dict[str, Ticket] = {}
        self.tickets_by_employee: Dict[str, List[str]] = {}
        self.tickets_by_status: Dict[TicketStatus, List[str]] = {
            status: [] for status in TicketStatus
        }
        logger.info("TicketManager initialized")
    
    def create_ticket(
        self,
        employee_id: str,
        title: str,
        description: str,
        category: TicketCategory,
        priority: TicketPriority = TicketPriority.MEDIUM
    ) -> Ticket:
        """
        Create a new ticket
        
        Args:
            employee_id: Employee ID
            title: Ticket title
            description: Ticket description
            category: Ticket category
            priority: Ticket priority
        
        Returns:
            Created Ticket object
        """
        ticket_id = f"TKT-{uuid.uuid4().hex[:8].upper()}"
        
        ticket = Ticket(
            ticket_id=ticket_id,
            employee_id=employee_id,
            title=title,
            description=description,
            category=category,
            priority=priority,
        )
        
        self.tickets[ticket_id] = ticket
        
        # Index by employee
        if employee_id not in self.tickets_by_employee:
            self.tickets_by_employee[employee_id] = []
        self.tickets_by_employee[employee_id].append(ticket_id)
        
        # Index by status
        self.tickets_by_status[TicketStatus.OPEN].append(ticket_id)
        
        logger.info(f"Ticket created: {ticket_id} for employee {employee_id}")
        return ticket
    
    def get_ticket(self, ticket_id: str) -> Optional[Ticket]:
        """Get ticket by ID"""
        return self.tickets.get(ticket_id)
    
    def update_ticket(self, ticket_id: str, **kwargs) -> Optional[Ticket]:
        """
        Update ticket properties
        
        Args:
            ticket_id: Ticket ID
            **kwargs: Properties to update
        
        Returns:
            Updated ticket or None if not found
        """
        ticket = self.tickets.get(ticket_id)
        if not ticket:
            logger.warning(f"Ticket not found: {ticket_id}")
            return None
        
        old_status = ticket.status
        
        for key, value in kwargs.items():
            if hasattr(ticket, key):
                setattr(ticket, key, value)
        
        ticket.updated_at = datetime.now()
        
        # Update status index if status changed
        if old_status != ticket.status:
            self.tickets_by_status[old_status].remove(ticket_id)
            self.tickets_by_status[ticket.status].append(ticket_id)
            logger.info(f"Ticket {ticket_id} status changed: {old_status} → {ticket.status}")
        
        logger.debug(f"Ticket updated: {ticket_id}")
        return ticket
    
    def get_tickets_by_employee(self, employee_id: str) -> List[Ticket]:
        """Get all tickets for an employee"""
        ticket_ids = self.tickets_by_employee.get(employee_id, [])
        return [self.tickets[tid] for tid in ticket_ids if tid in self.tickets]
    
    def get_tickets_by_status(self, status: TicketStatus) -> List[Ticket]:
        """Get all tickets with a specific status"""
        ticket_ids = self.tickets_by_status.get(status, [])
        return [self.tickets[tid] for tid in ticket_ids if tid in self.tickets]
    
    def get_open_tickets(self) -> List[Ticket]:
        """Get all open tickets"""
        return self.get_tickets_by_status(TicketStatus.OPEN)
    
    def get_escalated_tickets(self) -> List[Ticket]:
        """Get all escalated tickets"""
        return self.get_tickets_by_status(TicketStatus.ESCALATED)
    
    def resolve_ticket(self, ticket_id: str, resolution: str) -> Optional[Ticket]:
        """
        Mark ticket as resolved
        
        Args:
            ticket_id: Ticket ID
            resolution: Resolution description
        
        Returns:
            Updated ticket or None
        """
        return self.update_ticket(
            ticket_id,
            status=TicketStatus.RESOLVED,
            resolution=resolution,
            resolution_date=datetime.now()
        )
    
    def escalate_ticket(self, ticket_id: str, reason: str) -> Optional[Ticket]:
        """
        Mark ticket for escalation
        
        Args:
            ticket_id: Ticket ID
            reason: Escalation reason
        
        Returns:
            Updated ticket or None
        """
        ticket = self.update_ticket(
            ticket_id,
            status=TicketStatus.ESCALATED,
            metadata={**self.tickets[ticket_id].metadata, 'escalation_reason': reason}
        )
        logger.warning(f"Ticket escalated: {ticket_id} - Reason: {reason}")
        return ticket
    
    def get_statistics(self) -> Dict:
        """Get ticket statistics"""
        total_tickets = len(self.tickets)
        stats = {
            'total': total_tickets,
            'by_status': {
                status.value: len(tickets)
                for status, tickets in self.tickets_by_status.items()
            },
            'by_category': {},
            'by_priority': {},
        }
        
        for ticket in self.tickets.values():
            # Count by category
            cat = ticket.category.value
            stats['by_category'][cat] = stats['by_category'].get(cat, 0) + 1
            
            # Count by priority
            pri = ticket.priority.value
            stats['by_priority'][pri] = stats['by_priority'].get(pri, 0) + 1
        
        return stats
