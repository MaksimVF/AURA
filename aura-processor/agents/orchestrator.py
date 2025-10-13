


"""
Orchestrator Agent
Manages the workflow between agents and coordinates task execution.
"""

from typing import Dict, Any, List
from .base_agent import BaseAgent
from .chart_builder import ChartBuilderAgent
from .aspect_analyzer import AspectAnalyzerAgent
from .interpreter import InterpreterAgent
from .visualizer import VisualizerAgent
from .reporter import ReporterAgent

class OrchestratorAgent(BaseAgent):
    """Coordinates workflow between different agents."""

    def __init__(self, agent_id: str = "orchestrator", config: Dict = None):
        super().__init__(agent_id, config)

        # Initialize agent instances
        self.chart_builder = ChartBuilderAgent(config=config)
        self.aspect_analyzer = AspectAnalyzerAgent(config=config)
        self.interpreter = InterpreterAgent(config=config)
        self.visualizer = VisualizerAgent(config=config)
        self.reporter = ReporterAgent(config=config)

    def process(self, task: Dict[str, Any]) -> Dict[str, Any]:
        """
        Process a task by coordinating different agents.

        Args:
            task: Task data including workflow specification

        Returns:
            Dictionary with final results
        """
        if not self.validate_input(task):
            return {"error": "Invalid task data", "status": "failed"}

        workflow = task.get("workflow", [])
        results = {"status": "completed", "steps": []}

        for step in workflow:
            step_result = self._process_step(step)
            results["steps"].append(step_result)

            # Check if we should continue or if there was an error
            if step_result.get("status") == "failed":
                results["status"] = "failed"
                break

        return self.add_metadata(results)

    def _process_step(self, step: Dict[str, Any]) -> Dict[str, Any]:
        """
        Process a single workflow step.

        Args:
            step: Step configuration

        Returns:
            Dictionary with step results
        """
        step_type = step.get("type")

        try:
            if step_type == "chart":
                return self.chart_builder.process(step)
            elif step_type == "aspect_analysis":
                return self.aspect_analyzer.process(step)
            elif step_type == "interpretation":
                return self.interpreter.process(step)
            elif step_type == "visualization":
                return self.visualizer.process(step)
            elif step_type == "report":
                return self.reporter.process(step)
            else:
                return {"status": "failed", "error": f"Unknown step type: {step_type}"}

        except Exception as e:
            self.logger.error(f"Error processing step {step_type}: {str(e)}")
            return {"status": "failed", "error": str(e)}

    def validate_workflow(self, workflow: List[Dict[str, Any]]) -> bool:
        """
        Validate a complete workflow.

        Args:
            workflow: List of workflow steps

        Returns:
            True if workflow is valid, False otherwise
        """
        # Basic validation - can be extended
        if not workflow:
            return False

        required_steps = ["chart"]
        existing_steps = [step.get("type") for step in workflow]

        return all(req in existing_steps for req in required_steps)


