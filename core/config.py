"""Configuration management for Autonomous IT Helpdesk System"""

import os
import yaml
from pathlib import Path
from typing import Dict, Any, Optional
from dotenv import load_dotenv

class Config:
    """Configuration manager for the application"""
    
    _instance = None
    _config: Dict[str, Any] = {}
    
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(Config, cls).__new__(cls)
            cls._instance._load_config()
        return cls._instance
    
    def _load_config(self):
        """Load configuration from YAML file and environment variables"""
        # Load environment variables
        load_dotenv()
        
        # Load YAML configuration
        config_path = Path(__file__).parent.parent / "config.yaml"
        if config_path.exists():
            with open(config_path, 'r') as f:
                self._config = yaml.safe_load(f) or {}
        
        # Override with environment variables
        self._override_with_env()
    
    def _override_with_env(self):
        """Override YAML config with environment variables"""
        env_overrides = {
            'GOOGLE_API_KEY': ['agents', 'api_key'],
            'GOOGLE_PROJECT_ID': ['agents', 'project_id'],
            'FLASK_ENV': ['app', 'env'],
            'DATABASE_URL': ['database', 'url'],
            'LOG_LEVEL': ['logging', 'level'],
        }
        
        for env_var, config_path in env_overrides.items():
            if value := os.getenv(env_var):
                self._set_nested(config_path, value)
    
    def _set_nested(self, keys: list, value: Any):
        """Set a nested value in the config dictionary"""
        current = self._config
        for key in keys[:-1]:
            if key not in current:
                current[key] = {}
            current = current[key]
        current[keys[-1]] = value
    
    def get(self, key: str, default: Any = None) -> Any:
        """
        Get configuration value with dot notation support
        
        Args:
            key: Configuration key (supports dot notation: 'agents.model')
            default: Default value if key not found
        
        Returns:
            Configuration value or default
        """
        keys = key.split('.')
        current = self._config
        
        for k in keys:
            if isinstance(current, dict):
                current = current.get(k)
                if current is None:
                    return default
            else:
                return default
        
        return current if current is not None else default
    
    def get_all(self) -> Dict[str, Any]:
        """Get all configuration"""
        return self._config
    
    @property
    def app_name(self) -> str:
        return self.get('app.name', 'Autonomous IT Helpdesk')
    
    @property
    def app_version(self) -> str:
        return self.get('app.version', '1.0.0')
    
    @property
    def app_env(self) -> str:
        return self.get('app.env', 'development')
    
    @property
    def debug(self) -> bool:
        return self.get('app.debug', False)
    
    @property
    def ui_port(self) -> int:
        return self.get('ui.port', 5000)
    
    @property
    def ui_host(self) -> str:
        return self.get('ui.host', '0.0.0.0')
    
    @property
    def database_url(self) -> str:
        return self.get('database.sqlite_path', 'sqlite:///./data/helpdesk.db')


# Global config instance
config = Config()
