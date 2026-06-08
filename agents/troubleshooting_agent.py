"""Troubleshooting Agent"""

from typing import Dict, Any, Optional, List
from ..core.models import TroubleshootingResult, TicketCategory
from ..core.logger import setup_logger

logger = setup_logger(__name__)

class TroubleshootingAgent:
    """Agent for troubleshooting support tickets"""
    
    def __init__(self):
        """Initialize troubleshooting agent"""
        self.name = "TroubleshootingAgent"
        self.model = "gemini-2.0-pro"
        self.issues_resolved = 0
        self.issues_escalated = 0
        self.troubleshooting_database = self._initialize_database()
        logger.info(f"Agent initialized: {self.name}")
    
    def _initialize_database(self) -> Dict[str, List[Dict[str, str]]]:
        """Initialize troubleshooting solutions database"""
        return {
            'software': [
                {
                    'issue': 'Application crashes on startup',
                    'steps': [
                        'Clear application cache',
                        'Uninstall and reinstall application',
                        'Check system requirements',
                        'Update operating system',
                    ]
                },
                {
                    'issue': 'License error',
                    'steps': [
                        'Verify license key validity',
                        'Check license expiration date',
                        'Reactivate license',
                        'Contact vendor for license renewal',
                    ]
                },
            ],
            'hardware': [
                {
                    'issue': 'Printer not responding',
                    'steps': [
                        'Check printer power and connections',
                        'Clear print queue',
                        'Reinstall printer drivers',
                        'Restart printer',
                    ]
                },
                {
                    'issue': 'Monitor not displaying',
                    'steps': [
                        'Check video cable connections',
                        'Try different power outlet',
                        'Test with different monitor',
                        'Update graphics drivers',
                    ]
                },
            ],
            'access': [
                {
                    'issue': 'Cannot login',
                    'steps': [
                        'Verify username and password',
                        'Check Caps Lock',
                        'Reset password',
                        'Contact IT for account unlock',
                    ]
                },
            ],
            'network': [
                {
                    'issue': 'No internet connection',
                    'steps': [
                        'Check network cable',
                        'Restart router',
                        'Restart computer',
                        'Check WiFi connection',
                    ]
                },
            ],
        }
    
    def troubleshoot(
        self,
        title: str,
        description: str,
        category: str,
        employee_info: Optional[Dict[str, Any]] = None
    ) -> TroubleshootingResult:
        """
        Troubleshoot a support issue
        
        Args:
            title: Issue title
            description: Issue description
            category: Issue category
            employee_info: Optional employee information
        
        Returns:
            Troubleshooting result
        """
        logger.info(f"Troubleshooting issue in category '{category}': {title}")
        
        # Search for matching solutions
        solutions = self._search_solutions(title, description, category)
        
        if solutions:
            logger.debug(f"Found {len(solutions)} potential solutions")
            solution = solutions[0]  # Use best match
            
            result = TroubleshootingResult(
                resolved=True,
                solution=solution['solution'],
                steps=solution['steps'],
                escalation_needed=False
            )
            
            self.issues_resolved += 1
        else:
            logger.debug("No matching solutions found - escalation required")
            
            result = TroubleshootingResult(
                resolved=False,
                solution="No automated solution available",
                steps=self._get_initial_troubleshooting_steps(category),
                escalation_needed=True,
                escalation_reason="Issue requires specialist intervention"
            )
            
            self.issues_escalated += 1
        
        return result
    
    def _search_solutions(
        self,
        title: str,
        description: str,
        category: str
    ) -> List[Dict[str, Any]]:
        """Search for matching solutions"""
        content = f"{title} {description}".lower()
        solutions = []
        
        # Get solutions for category
        category_solutions = self.troubleshooting_database.get(category, [])
        
        for solution_entry in category_solutions:
            issue_keywords = solution_entry['issue'].lower()
            
            # Simple keyword matching
            match_score = 0
            for keyword in issue_keywords.split():
                if keyword in content:
                    match_score += 1
            
            if match_score > 0:
                solutions.append({
                    'solution': f"Solution for: {solution_entry['issue']}",
                    'steps': solution_entry['steps'],
                    'confidence': min(1.0, match_score / 5.0),  # Normalize score
                })
        
        # Sort by confidence
        solutions.sort(key=lambda x: x['confidence'], reverse=True)
        return solutions
    
    def _get_initial_troubleshooting_steps(self, category: str) -> List[str]:
        """Get initial troubleshooting steps for a category"""
        initial_steps = {
            'software': [
                'Restart the application',
                'Check for application updates',
                'Verify system has required space',
                'Check system event logs',
            ],
            'hardware': [
                'Check power connections',
                'Verify cable connections',
                'Restart the device',
                'Check for physical damage',
            ],
            'access': [
                'Verify you are using correct credentials',
                'Check account status',
                'Verify system date and time',
                'Contact IT Support',
            ],
            'network': [
                'Check physical connections',
                'Ping gateway',
                'Restart network adapter',
                'Check network settings',
            ],
            'email': [
                'Restart email client',
                'Check internet connection',
                'Verify credentials',
                'Clear cache',
            ],
        }
        
        return initial_steps.get(category, ['Restart affected system', 'Clear cache', 'Try again'])
    
    def provide_workaround(
        self,
        issue: str,
        category: str
    ) -> Optional[str]:
        """
        Provide temporary workaround while issue is being resolved
        
        Args:
            issue: Issue description
            category: Issue category
        
        Returns:
            Workaround description or None
        """
        workarounds = {
            'software': "Use alternative application or web-based version temporarily",
            'hardware': "Use shared device/resource in your department",
            'access': "Request temporary elevated access or use alternate account",
            'network': "Use mobile hotspot or visit office with better connectivity",
            'email': "Use web-based email client (Outlook Web Access)",
        }
        
        return workarounds.get(category)
    
    def get_statistics(self) -> Dict[str, Any]:
        """Get agent statistics"""
        total = self.issues_resolved + self.issues_escalated
        return {
            'agent_name': self.name,
            'model': self.model,
            'issues_resolved': self.issues_resolved,
            'issues_escalated': self.issues_escalated,
            'total_handled': total,
            'resolution_rate': (
                self.issues_resolved / total * 100 if total > 0 else 0
            ),
        }
