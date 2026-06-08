"""Employee Support Portal Component"""

from typing import Dict, Any, Optional, List
from datetime import datetime
from ..core.logger import setup_logger
from ..core.models import Ticket, TicketCategory, TicketPriority

logger = setup_logger(__name__)

class EmployeeSupportPortal:
    """Web portal for employees to submit and manage support tickets"""
    
    def __init__(self):
        """Initialize support portal"""
        self.name = "EmployeeSupportPortal"
        self.version = "1.0.0"
        self.active_users = 0
        logger.info(f"Portal initialized: {self.name}")
    
    def render_home_page(self, user_id: str) -> Dict[str, Any]:
        """
        Render home page for user
        
        Args:
            user_id: User ID
        
        Returns:
            Page data
        """
        logger.debug(f"Rendering home page for user: {user_id}")
        
        return {
            'page': 'home',
            'title': 'IT Support Portal',
            'user_id': user_id,
            'sections': [
                {
                    'title': 'Submit New Ticket',
                    'description': 'Create a new support request',
                    'link': '/portal/submit',
                    'icon': 'plus-circle',
                },
                {
                    'title': 'My Tickets',
                    'description': 'View and manage your support tickets',
                    'link': '/portal/my-tickets',
                    'icon': 'ticket',
                },
                {
                    'title': 'Knowledge Base',
                    'description': 'Search for solutions and documentation',
                    'link': '/portal/knowledge',
                    'icon': 'book',
                },
                {
                    'title': 'Status Dashboard',
                    'description': 'View system status and incidents',
                    'link': '/portal/status',
                    'icon': 'chart-line',
                },
            ]
        }
    
    def render_submit_ticket_form(self) -> Dict[str, Any]:
        """
        Render ticket submission form
        
        Returns:
            Form data
        """
        logger.debug("Rendering ticket submission form")
        
        return {
            'page': 'submit_ticket',
            'title': 'Submit Support Ticket',
            'form': {
                'fields': [
                    {
                        'name': 'title',
                        'type': 'text',
                        'label': 'Issue Title',
                        'placeholder': 'Brief description of your issue',
                        'required': True,
                    },
                    {
                        'name': 'description',
                        'type': 'textarea',
                        'label': 'Detailed Description',
                        'placeholder': 'Provide as much detail as possible',
                        'rows': 5,
                        'required': True,
                    },
                    {
                        'name': 'category',
                        'type': 'select',
                        'label': 'Category',
                        'options': [
                            {'value': 'software', 'label': 'Software'},
                            {'value': 'hardware', 'label': 'Hardware'},
                            {'value': 'access', 'label': 'Access'},
                            {'value': 'network', 'label': 'Network'},
                            {'value': 'email', 'label': 'Email'},
                            {'value': 'other', 'label': 'Other'},
                        ],
                        'required': True,
                    },
                    {
                        'name': 'attachments',
                        'type': 'file',
                        'label': 'Attachments (optional)',
                        'multiple': True,
                    },
                ]
            }
        }
    
    def render_my_tickets(self, user_id: str, tickets: List[Ticket]) -> Dict[str, Any]:
        """
        Render user's tickets list
        
        Args:
            user_id: User ID
            tickets: List of tickets
        
        Returns:
            Page data
        """
        logger.debug(f"Rendering tickets for user: {user_id}")
        
        ticket_list = []
        for ticket in tickets:
            ticket_list.append({
                'id': ticket.ticket_id,
                'title': ticket.title,
                'category': ticket.category.value,
                'priority': ticket.priority.value,
                'status': ticket.status.value,
                'created_at': ticket.created_at.isoformat(),
                'updated_at': ticket.updated_at.isoformat(),
                'link': f'/portal/tickets/{ticket.ticket_id}',
            })
        
        return {
            'page': 'my_tickets',
            'title': 'My Support Tickets',
            'user_id': user_id,
            'tickets': ticket_list,
            'total': len(ticket_list),
            'stats': {
                'open': sum(1 for t in tickets if t.status.value == 'open'),
                'in_progress': sum(1 for t in tickets if t.status.value == 'in_progress'),
                'resolved': sum(1 for t in tickets if t.status.value == 'resolved'),
            }
        }
    
    def render_ticket_detail(self, ticket: Ticket) -> Dict[str, Any]:
        """
        Render detailed ticket view
        
        Args:
            ticket: Ticket object
        
        Returns:
            Page data
        """
        logger.debug(f"Rendering ticket detail: {ticket.ticket_id}")
        
        return {
            'page': 'ticket_detail',
            'title': f'Ticket: {ticket.ticket_id}',
            'ticket': {
                'id': ticket.ticket_id,
                'title': ticket.title,
                'description': ticket.description,
                'category': ticket.category.value,
                'priority': ticket.priority.value,
                'status': ticket.status.value,
                'created_at': ticket.created_at.isoformat(),
                'updated_at': ticket.updated_at.isoformat(),
                'assigned_to': ticket.assigned_to,
                'resolution': ticket.resolution,
            },
            'actions': self._get_available_actions(ticket),
        }
    
    def _get_available_actions(self, ticket: Ticket) -> List[Dict[str, Any]]:
        """Get available actions for a ticket"""
        actions = []
        
        if ticket.status.value == 'open':
            actions.extend([
                {'name': 'add_comment', 'label': 'Add Comment'},
                {'name': 'add_attachment', 'label': 'Add Attachment'},
                {'name': 'cancel_ticket', 'label': 'Cancel Ticket'},
            ])
        
        if ticket.status.value in ['in_progress', 'pending_info']:
            actions.extend([
                {'name': 'add_comment', 'label': 'Add Comment'},
            ])
        
        if ticket.status.value == 'resolved':
            actions.extend([
                {'name': 'rate_resolution', 'label': 'Rate Resolution'},
                {'name': 'reopen_ticket', 'label': 'Reopen Ticket'},
            ])
        
        return actions
    
    def render_search_page(self) -> Dict[str, Any]:
        """Render search page"""
        return {
            'page': 'search',
            'title': 'Search Portal',
            'search_types': [
                {
                    'type': 'knowledge',
                    'label': 'Knowledge Base',
                    'placeholder': 'Search solutions and documentation',
                },
                {
                    'type': 'tickets',
                    'label': 'Your Tickets',
                    'placeholder': 'Search your tickets',
                },
            ]
        }
    
    def track_user_activity(self, user_id: str, action: str, details: Optional[Dict] = None):
        """Track user activity for analytics"""
        logger.info(f"User activity: {user_id} - {action}")
    
    def get_statistics(self) -> Dict[str, Any]:
        """Get portal statistics"""
        return {
            'portal_name': self.name,
            'version': self.version,
            'active_users': self.active_users,
        }
