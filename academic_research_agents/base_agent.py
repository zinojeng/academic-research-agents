"""
Base Agent class for all academic research sub-agents
"""

from abc import ABC, abstractmethod
from typing import Dict, Any, List, Optional, Union
from dataclasses import dataclass, field
import json
import logging
from datetime import datetime
import asyncio
from enum import Enum

class MessageType(Enum):
    INFO = "info"
    REQUEST = "request"
    RESPONSE = "response"
    ERROR = "error"
    WARNING = "warning"
    RESULT = "result"

@dataclass
class AgentMessage:
    """Message structure for inter-agent communication"""
    sender: str
    recipient: str
    content: Any
    message_type: MessageType
    timestamp: datetime = field(default_factory=datetime.now)
    metadata: Optional[Dict[str, Any]] = None
    correlation_id: Optional[str] = None

@dataclass
class AgentResult:
    """Standard result format for agent operations"""
    success: bool
    data: Any
    errors: List[str] = field(default_factory=list)
    warnings: List[str] = field(default_factory=list)
    metadata: Dict[str, Any] = field(default_factory=dict)
    duration_ms: Optional[float] = None

class BaseAgent(ABC):
    """Base class for all academic research sub-agents"""
    
    def __init__(self, agent_id: str, config: Optional[Dict[str, Any]] = None):
        self.agent_id = agent_id
        self.config = config or {}
        self.logger = logging.getLogger(f"{self.__class__.__name__}_{agent_id}")
        self.message_history: List[AgentMessage] = []
        self.state: Dict[str, Any] = {}
        self._message_handlers: Dict[MessageType, Any] = {}
        self._initialized = False
        
    @abstractmethod
    async def process(self, task: Dict[str, Any]) -> AgentResult:
        """Process a specific task - must be implemented by subclasses"""
        pass
    
    @abstractmethod
    def get_capabilities(self) -> List[str]:
        """Return list of agent capabilities"""
        pass
    
    async def initialize(self) -> None:
        """Initialize agent resources"""
        if self._initialized:
            return
        self.logger.info(f"Initializing {self.agent_id}")
        await self._setup_resources()
        self._initialized = True
        
    async def _setup_resources(self) -> None:
        """Setup agent-specific resources - override in subclasses"""
        pass
        
    async def cleanup(self) -> None:
        """Cleanup agent resources"""
        self.logger.info(f"Cleaning up {self.agent_id}")
        await self._cleanup_resources()
        self._initialized = False
        
    async def _cleanup_resources(self) -> None:
        """Cleanup agent-specific resources - override in subclasses"""
        pass
    
    def send_message(self, recipient: str, content: Any, 
                    message_type: MessageType = MessageType.INFO,
                    correlation_id: Optional[str] = None) -> AgentMessage:
        """Send message to another agent"""
        message = AgentMessage(
            sender=self.agent_id,
            recipient=recipient,
            content=content,
            message_type=message_type,
            correlation_id=correlation_id
        )
        self.message_history.append(message)
        self.logger.debug(f"Message sent to {recipient}: {message_type.value}")
        return message
    
    async def receive_message(self, message: AgentMessage) -> Optional[AgentMessage]:
        """Receive and process message from another agent"""
        self.message_history.append(message)
        self.logger.debug(f"Message received from {message.sender}: {message.message_type.value}")
        
        # Handle message based on type
        handler = self._message_handlers.get(message.message_type)
        if handler:
            response = await handler(message)
            if response:
                return self.send_message(
                    message.sender, 
                    response,
                    MessageType.RESPONSE,
                    message.correlation_id
                )
        return None
    
    def register_message_handler(self, message_type: MessageType, handler: Any) -> None:
        """Register a handler for specific message types"""
        self._message_handlers[message_type] = handler
    
    def update_state(self, key: str, value: Any) -> None:
        """Update agent's internal state"""
        self.state[key] = value
        self.logger.debug(f"State updated: {key}")
    
    def get_state(self, key: Optional[str] = None) -> Any:
        """Get agent's state or specific state value"""
        if key:
            return self.state.get(key)
        return self.state.copy()
    
    def validate_input(self, task: Dict[str, Any], required_fields: List[str]) -> List[str]:
        """Validate that required fields are present in task"""
        errors = []
        for field in required_fields:
            if field not in task:
                errors.append(f"Required field '{field}' is missing")
            elif task[field] is None:
                errors.append(f"Required field '{field}' cannot be None")
        return errors
    
    def create_result(self, success: bool, data: Any = None, 
                     errors: Optional[List[str]] = None, 
                     warnings: Optional[List[str]] = None,
                     metadata: Optional[Dict[str, Any]] = None,
                     start_time: Optional[datetime] = None) -> AgentResult:
        """Create standardized agent result"""
        duration_ms = None
        if start_time:
            duration_ms = (datetime.now() - start_time).total_seconds() * 1000
            
        return AgentResult(
            success=success,
            data=data or {},
            errors=errors or [],
            warnings=warnings or [],
            metadata=metadata or {},
            duration_ms=duration_ms
        )
    
    def log_operation(self, operation: str, details: Dict[str, Any]) -> None:
        """Log agent operations for audit trail"""
        log_entry = {
            "agent_id": self.agent_id,
            "operation": operation,
            "timestamp": datetime.now().isoformat(),
            "details": details
        }
        self.logger.info(json.dumps(log_entry))
    
    async def health_check(self) -> Dict[str, Any]:
        """Check agent health status"""
        return {
            "agent_id": self.agent_id,
            "status": "healthy" if self._initialized else "not_initialized",
            "timestamp": datetime.now().isoformat(),
            "message_history_count": len(self.message_history),
            "state_keys": list(self.state.keys())
        }
    
    def get_config(self, key: str, default: Any = None) -> Any:
        """Get configuration value"""
        return self.config.get(key, default)
    
    def set_config(self, key: str, value: Any) -> None:
        """Set configuration value"""
        self.config[key] = value
        
    def __repr__(self) -> str:
        return f"{self.__class__.__name__}(id={self.agent_id}, initialized={self._initialized})"