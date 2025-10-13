

"""
Base Agent Class
Defines the common interface and functionality for all agents.
"""

from abc import ABC, abstractmethod
from typing import Dict, Any, Optional
import json
import logging
from datetime import datetime

class BaseAgent(ABC):
    """Base class for all agents in the system."""

    def __init__(self, agent_id: str, config: Optional[Dict] = None):
        """
        Initialize the agent.

        Args:
            agent_id: Unique identifier for the agent
            config: Configuration parameters for the agent
        """
        self.agent_id = agent_id
        self.config = config or {}
        self.logger = logging.getLogger(f"Agent.{self.agent_id}")

        # Initialize with default configuration
        self.version = self.config.get("version", "1.0.0")
        self.timeout = self.config.get("timeout", 30)  # seconds

    @abstractmethod
    def process(self, task: Dict[str, Any]) -> Dict[str, Any]:
        """
        Process a task and return results.

        Args:
            task: Task data including input parameters

        Returns:
            Dictionary with processing results
        """
        pass

    def validate_input(self, task: Dict[str, Any]) -> bool:
        """
        Validate input task data.

        Args:
            task: Task data to validate

        Returns:
            True if valid, False otherwise
        """
        # Basic validation - can be overridden by specific agents
        required_fields = ["request_id", "timestamp"]
        return all(field in task for field in required_fields)

    def log_processing(self, task: Dict[str, Any], result: Dict[str, Any]) -> None:
        """
        Log processing information.

        Args:
            task: Original task data
            result: Processing result
        """
        self.logger.info(
            f"Processed task {task.get('request_id')} in {result.get('processing_time', 'N/A')}ms"
        )

    def add_metadata(self, result: Dict[str, Any]) -> Dict[str, Any]:
        """
        Add standard metadata to results.

        Args:
            result: Processing result to enhance

        Returns:
            Result with added metadata
        """
        metadata = {
            "agent_id": self.agent_id,
            "agent_version": self.version,
            "timestamp": datetime.utcnow().isoformat()
        }
        return {**metadata, **result}

