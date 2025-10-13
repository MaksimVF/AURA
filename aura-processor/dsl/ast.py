




"""
Abstract Syntax Tree (AST) for AstroScript
Defines the structure of parsed AstroScript programs.
"""

from typing import Dict, Any, List, Optional
from dataclasses import dataclass
import json

@dataclass
class ProgramNode:
    """Represents a complete AstroScript program."""
    body: List['StatementNode']

    def to_dict(self) -> Dict[str, Any]:
        return {
            "type": "Program",
            "body": [node.to_dict() for node in self.body]
        }

@dataclass
class StatementNode:
    """Base class for all statement nodes."""
    def to_dict(self) -> Dict[str, Any]:
        raise NotImplementedError("Subclasses must implement to_dict()")

@dataclass
class ChartNode(StatementNode):
    """Represents a chart declaration."""
    chart_type: str
    parameters: Dict[str, Any]

    def to_dict(self) -> Dict[str, Any]:
        return {
            "type": "ChartDeclaration",
            "chartType": self.chart_type,
            "parameters": self.parameters
        }

@dataclass
class AspectNode(StatementNode):
    """Represents an aspect declaration."""
    aspects: List[str]
    filters: Optional[Dict[str, Any]] = None

    def to_dict(self) -> Dict[str, Any]:
        return {
            "type": "AspectsDeclaration",
            "aspects": self.aspects,
            "filters": self.filters or {}
        }

@dataclass
class FilterNode(StatementNode):
    """Represents a filter declaration."""
    expression: str

    def to_dict(self) -> Dict[str, Any]:
        return {
            "type": "FilterDeclaration",
            "expression": self.expression
        }

@dataclass
class ExportNode(StatementNode):
    """Represents an export declaration."""
    format_type: str
    path: Optional[str] = None

    def to_dict(self) -> Dict[str, Any]:
        return {
            "type": "ExportDeclaration",
            "format": self.format_type,
            "path": self.path
        }

# Helper functions
def ast_to_json(ast_node: StatementNode) -> str:
    """Convert AST node to JSON string."""
    return json.dumps(ast_node.to_dict(), indent=2)

def json_to_ast(json_data: str) -> StatementNode:
    """Convert JSON string to AST node."""
    data = json.loads(json_data)
    node_type = data.get("type")

    if node_type == "Program":
        body = [json_to_ast(json.dumps(node)) for node in data.get("body", [])]
        return ProgramNode(body=body)
    elif node_type == "ChartDeclaration":
        return ChartNode(
            chart_type=data.get("chartType"),
            parameters=data.get("parameters", {})
        )
    elif node_type == "AspectsDeclaration":
        return AspectNode(
            aspects=data.get("aspects", []),
            filters=data.get("filters")
        )
    elif node_type == "FilterDeclaration":
        return FilterNode(
            expression=data.get("expression")
        )
    elif node_type == "ExportDeclaration":
        return ExportNode(
            format_type=data.get("format"),
            path=data.get("path")
        )
    else:
        raise ValueError(f"Unknown AST node type: {node_type}")




