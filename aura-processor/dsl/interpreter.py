"""
AstroScript Interpreter
Interprets AST nodes and coordinates with agents.
"""

from typing import Dict, Any, List, Union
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

    def execute_script(self, script: str) -> Dict[str, Any]:
        """
        Execute an AstroScript and return the result.

        Args:
            script: AstroScript code to execute

        Returns:
            Dictionary with execution results
        """
        try:
            # Parse the script into AST
            ast = self._parse_script(script)

            # Convert AST to workflow
            workflow = self._ast_to_workflow(ast)

            # Execute workflow through orchestrator
            result = self.orchestrator.process({"workflow": workflow})

            return {
                "status": "completed",
                "result": result
            }

        except Exception as e:
            return {
                "status": "failed",
                "error": str(e)
            }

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

    def _parse_script(self, script: str) -> Dict[str, Any]:
        """Parse script into AST."""
        try:
            # Try to use the new parser module
            from astro_parser import parse, validate_ast
            ast = parse(script)

            # Validate the AST
            if not validate_ast(ast):
                raise ValueError("Invalid AST structure generated")

            return ast

        except ImportError:
            # Fallback to simple parsing if module not available
            return self._simple_parse(script)
        except (ValueError, SyntaxError, RuntimeError) as e:
            # Re-raise with more context
            raise RuntimeError(f"Failed to parse script: {str(e)}")

    def _simple_parse(self, script: str) -> Dict[str, Any]:
        """Simple fallback parser."""
        statements = [s.strip() for s in script.split(";") if s.strip()]
        ast = {"type": "Program", "body": []}

        for st in statements:
            s = st.strip()
            if s.startswith("chart"):
                # Parse chart declaration
                inner = s[s.find("(")+1:s.rfind(")")]
                parts = [p.strip() for p in inner.split(",") if p.strip()]
                chart_type = parts[0].strip().strip('"').strip("'")
                params = {}

                for p in parts[1:]:
                    if "=" in p:
                        k, v = p.split("=", 1)
                        params[k.strip()] = self._parse_value(v.strip())

                node = {
                    "type": "ChartDeclaration",
                    "chartType": chart_type,
                    "params": params
                }
                ast["body"].append(node)

            elif s.startswith("aspects"):
                # Parse aspects declaration
                inner = s[s.find("(")+1:s.rfind(")")]
                parts = [p.strip() for p in inner.split(",") if p.strip()]
                aspects = []
                params = {}

                for p in parts:
                    if "=" in p:
                        k, v = p.split("=", 1)
                        params[k.strip()] = self._parse_value(v.strip())
                    else:
                        aspects.append(p.strip().strip('"').strip("'"))

                node = {
                    "type": "AspectsDeclaration",
                    "aspects": aspects,
                    "filters": params
                }
                ast["body"].append(node)

            elif s.startswith("export"):
                # Parse export declaration
                inner = s[s.find("(")+1:s.rfind(")")]
                parts = [p.strip() for p in inner.split(",") if p.strip()]
                fmt = parts[0].strip().strip('"').strip("'")
                path = parts[1].strip().strip('"').strip("'") if len(parts) > 1 else None

                node = {
                    "type": "ExportDeclaration",
                    "format": fmt,
                    "path": path
                }
                ast["body"].append(node)

        return ast

    def _parse_value(self, value: str) -> Union[str, int, float, bool]:
        """Parse a value from script."""
        value = value.strip()
        if len(value) >= 2 and value[0] in ('"', "'") and value[-1] == value[0]:
            return value[1:-1]
        if value.lower() == "true":
            return True
        if value.lower() == "false":
            return False
        try:
            if "." in value:
                return float(value)
            else:
                return int(value)
        except:
            return value

    def _ast_to_workflow(self, ast_node: ProgramNode) -> List[Dict[str, Any]]:
        """
        Convert AST to workflow steps.

        Args:
            ast_node: AST node to convert

        Returns:
            List of workflow steps
        """
        workflow = []

        for node in ast_node.get("body", []):
            if node.get("type") == "ChartDeclaration":
                workflow.append({
                    "type": "chart",
                    "chart_type": node.get("chartType", "natal"),
                    "parameters": node.get("params", {})
                })
            elif node.get("type") == "AspectsDeclaration":
                workflow.append({
                    "type": "aspect_analysis",
                    "aspects": node.get("aspects", []),
                    "filters": node.get("filters", {})
                })
            elif node.get("type") == "ExportDeclaration":
                workflow.append({
                    "type": "export",
                    "format": node.get("format", "json"),
                    "path": node.get("path")
                })
            elif node.get("type") == "ProgressionDeclaration":
                workflow.append({
                    "type": "progression",
                    "progression_type": node.get("progressionType", "secondary"),
                    "parameters": node.get("params", {})
                })
            elif node.get("type") == "SolarReturnDeclaration":
                workflow.append({
                    "type": "solar_return",
                    "parameters": node.get("params", {})
                })
            elif node.get("type") == "LunarReturnDeclaration":
                workflow.append({
                    "type": "lunar_return",
                    "parameters": node.get("params", {})
                })
            elif node.get("type") == "FilterDeclaration":
                workflow.append({
                    "type": "filter",
                    "expression": node.get("expr", "")
                })

        return workflow
