





"""
AstroScript Interpreter
Interprets AST nodes and coordinates with agents.
"""

from typing import Dict, Any, List
from .ast import ProgramNode, ChartNode, AspectNode, FilterNode, ExportNode

from agents.orchestrator import OrchestratorAgent

class AstroScriptInterpreter:
    """Interprets AST nodes and coordinates with agents."""

    def __init__(self, orchestrator: OrchestratorAgent):
        """
        Initialize the interpreter.

        Args:
            orchestrator: Orchestrator agent to coordinate with
        """
        self.orchestrator = orchestrator

    def interpret(self, ast_node: ProgramNode) -> Dict[str, Any]:
        """
        Interpret an AST node.

        Args:
            ast_node: AST node to interpret

        Returns:
            Dictionary with interpretation results
        """
        workflow = self._ast_to_workflow(ast_node)
        return self.orchestrator.process({"workflow": workflow})

    def _ast_to_workflow(self, ast_node: ProgramNode) -> List[Dict[str, Any]]:
        """
        Convert AST to workflow steps.

        Args:
            ast_node: AST node to convert

        Returns:
            List of workflow steps
        """
        workflow = []

        for statement in ast_node.body:
            if isinstance(statement, ChartNode):
                workflow.append({
                    "type": "chart",
                    "chart_type": statement.chart_type,
                    "parameters": statement.parameters
                })
            elif isinstance(statement, AspectNode):
                workflow.append({
                    "type": "aspect_analysis",
                    "aspects": statement.aspects,
                    "filters": statement.filters or {}
                })
            elif isinstance(statement, FilterNode):
                workflow.append({
                    "type": "filter",
                    "expression": statement.expression
                })
            elif isinstance(statement, ExportNode):
                workflow.append({
                    "type": "export",
                    "format": statement.format_type,
                    "path": statement.path
                })

        return workflow

    def execute_script(self, script: str) -> Dict[str, Any]:
        """
        Execute AstroScript code.

        Args:
            script: AstroScript code to execute

        Returns:
            Dictionary with execution results
        """
        from .parser import AstroScriptParser

        parser = AstroScriptParser()
        ast = parser.parse(script)
        return self.interpret(ast)





