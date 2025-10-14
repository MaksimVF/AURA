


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

        Raises:
            ValueError: If task is invalid
            RuntimeError: If processing fails
        """
        try:
            # Validate task
            if not task or not isinstance(task, dict):
                raise ValueError("Task cannot be empty or None")

            # Get workflow from task
            workflow = task.get("workflow", [])

            if not workflow:
                raise ValueError("No workflow provided")

            # Validate workflow structure
            if not isinstance(workflow, list):
                raise ValueError("Workflow must be a list")

            for step in workflow:
                if not isinstance(step, dict) or "type" not in step:
                    raise ValueError("Each workflow step must be a dictionary with 'type'")

            # Initialize context
            context = {
                "status": "processing",
                "steps": [],
                "data": {}
            }

            # Process each step in workflow
            for step in workflow:
                try:
                    step_type = step.get("type")

                    if step_type == "chart":
                        result = self._process_chart_step(step)
                        context["steps"].append(result)
                        context["data"]["chart"] = result.get("data")

                    elif step_type == "aspect_analysis":
                        result = self._process_aspect_step(step, context)
                        context["steps"].append(result)
                        context["data"]["aspects"] = result.get("data")

                    elif step_type == "export":
                        result = self._process_export_step(step, context)
                        context["steps"].append(result)

                    else:
                        context["steps"].append({
                            "type": step_type,
                            "status": "skipped",
                            "message": f"Unknown step type: {step_type}"
                        })

                except Exception as e:
                    # Log step error but continue with next steps
                    error_msg = f"Error processing step {step_type}: {str(e)}"
                    self.logger.error(error_msg)
                    context["steps"].append({
                        "type": step_type,
                        "status": "failed",
                        "error": error_msg
                    })

            context["status"] = "completed"
            return context

        except ValueError as e:
            # Return structured error for validation issues
            return {
                "status": "failed",
                "error": str(e),
                "error_type": "validation_error"
            }
        except Exception as e:
            # Return structured error for processing issues
            return {
                "status": "failed",
                "error": str(e),
                "error_type": "processing_error",
                "traceback": importlib.import_module('traceback').format_exc()
            }

    def _process_chart_step(self, step: Dict[str, Any]) -> Dict[str, Any]:
        """Process chart calculation step."""
        try:
            chart_type = step.get("chart_type", "natal")
            parameters = step.get("parameters", {})

            if chart_type == "natal":
                result = self.chart_builder._build_natal_chart(parameters)
            elif chart_type == "transit":
                result = self.chart_builder._build_transit_chart(parameters)
            elif chart_type == "progression":
                result = self.chart_builder._build_progression_chart(parameters)
            else:
                return {
                    "type": "chart",
                    "status": "failed",
                    "error": f"Unknown chart type: {chart_type}"
                }

            return {
                "type": "chart",
                "status": "completed",
                "chart_type": chart_type,
                "data": result
            }

        except Exception as e:
            return {
                "type": "chart",
                "status": "failed",
                "error": str(e)
            }

    def _process_aspect_step(self, step: Dict[str, Any], context: Dict[str, Any]) -> Dict[str, Any]:
        """Process aspect analysis step."""
        try:
            # Get chart data from context
            chart_data = context.get("data", {}).get("chart")

            if not chart_data or "data" not in chart_data:
                return {
                    "type": "aspect_analysis",
                    "status": "failed",
                    "error": "No chart data available for aspect analysis"
                }

            # Get the actual chart data
            actual_chart_data = chart_data.get("data", {})

            aspects = step.get("aspects", [])
            filters = step.get("filters", {})

            result = self.aspect_analyzer.analyze_aspects(actual_chart_data, aspects, filters)

            return {
                "type": "aspect_analysis",
                "status": "completed",
                "aspects": aspects,
                "data": result
            }

        except Exception as e:
            return {
                "type": "aspect_analysis",
                "status": "failed",
                "error": str(e)
            }

    def _process_export_step(self, step: Dict[str, Any], context: Dict[str, Any]) -> Dict[str, Any]:
        """Process export step."""
        try:
            export_format = step.get("format", "json")
            export_path = step.get("path")

            # Get data from context
            chart_data = context.get("data", {}).get("chart")
            aspect_data = context.get("data", {}).get("aspects")

            if not chart_data:
                return {
                    "type": "export",
                    "status": "failed",
                    "error": "No chart data available for export"
                }

            if export_format == "json":
                result = self.reporter.generate_json_report(chart_data, aspect_data)
            elif export_format == "pdf":
                result = self.reporter.generate_pdf_report(chart_data, aspect_data, export_path)
            elif export_format == "svg":
                result = self.visualizer.generate_svg_chart(chart_data, export_path)
            else:
                return {
                    "type": "export",
                    "status": "failed",
                    "error": f"Unknown export format: {export_format}"
                }

            return {
                "type": "export",
                "status": "completed",
                "format": export_format,
                "path": export_path,
                "data": result
            }

        except Exception as e:
            return {
                "type": "export",
                "status": "failed",
                "error": str(e)
            }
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


