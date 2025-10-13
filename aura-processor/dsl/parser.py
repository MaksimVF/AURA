





"""
AstroScript Parser
Parses AstroScript code into an Abstract Syntax Tree (AST).
"""

from typing import List, Dict, Any
from .ast import (
    ProgramNode,
    ChartNode,
    AspectNode,
    FilterNode,
    ExportNode
)
import re

class AstroScriptParser:
    """Parses AstroScript code into AST nodes."""

    def __init__(self):
        """Initialize the parser."""
        self.current_line = 0
        self.lines = []

    def parse(self, script: str) -> ProgramNode:
        """
        Parse AstroScript code into an AST.

        Args:
            script: AstroScript code to parse

        Returns:
            ProgramNode representing the parsed script
        """
        self.lines = [line.strip() for line in script.split('\n') if line.strip()]
        statements = []

        for line in self.lines:
            self.current_line += 1
            statement = self._parse_statement(line)
            if statement:
                statements.append(statement)

        return ProgramNode(body=statements)

    def _parse_statement(self, line: str) -> 'StatementNode':
        """
        Parse a single statement line.

        Args:
            line: Line of AstroScript code

        Returns:
            StatementNode representing the parsed statement
        """
        if line.startswith("chart("):
            return self._parse_chart_declaration(line)
        elif line.startswith("aspects("):
            return self._parse_aspect_declaration(line)
        elif line.startswith("filter("):
            return self._parse_filter_declaration(line)
        elif line.startswith("export("):
            return self._parse_export_declaration(line)
        else:
            raise SyntaxError(f"Unknown statement at line {self.current_line}: {line}")

    def _parse_chart_declaration(self, line: str) -> ChartNode:
        """
        Parse a chart declaration.

        Args:
            line: Chart declaration line

        Returns:
            ChartNode representing the chart declaration
        """
        # Extract content between parentheses
        content = self._extract_parentheses_content(line)
        parts = [part.strip() for part in content.split(',') if part.strip()]

        chart_type = parts[0].strip('"').strip("'")
        parameters = {}

        for part in parts[1:]:
            if '=' in part:
                key, value = part.split('=', 1)
                parameters[key.strip()] = value.strip().strip('"').strip("'")

        return ChartNode(chart_type=chart_type, parameters=parameters)

    def _parse_aspect_declaration(self, line: str) -> AspectNode:
        """
        Parse an aspect declaration.

        Args:
            line: Aspect declaration line

        Returns:
            AspectNode representing the aspect declaration
        """
        content = self._extract_parentheses_content(line)
        parts = [part.strip() for part in content.split(',') if part.strip()]

        aspects = []
        filters = {}

        for part in parts:
            if '=' in part:
                key, value = part.split('=', 1)
                filters[key.strip()] = value.strip().strip('"').strip("'")
            else:
                aspects.append(part.strip('"').strip("'"))

        return AspectNode(aspects=aspects, filters=filters or None)

    def _parse_filter_declaration(self, line: str) -> FilterNode:
        """
        Parse a filter declaration.

        Args:
            line: Filter declaration line

        Returns:
            FilterNode representing the filter declaration
        """
        content = self._extract_parentheses_content(line)
        return FilterNode(expression=content.strip())

    def _parse_export_declaration(self, line: str) -> ExportNode:
        """
        Parse an export declaration.

        Args:
            line: Export declaration line

        Returns:
            ExportNode representing the export declaration
        """
        content = self._extract_parentheses_content(line)
        parts = [part.strip() for part in content.split(',') if part.strip()]

        format_type = parts[0].strip('"').strip("'")
        path = parts[1].strip('"').strip("'") if len(parts) > 1 else None

        return ExportNode(format_type=format_type, path=path)

    def _extract_parentheses_content(self, line: str) -> str:
        """
        Extract content between parentheses.

        Args:
            line: Line containing parentheses

        Returns:
            Content inside the parentheses
        """
        match = re.search(r'\((.*?)\)', line)
        if not match:
            raise SyntaxError(f"Invalid syntax at line {self.current_line}: {line}")
        return match.group(1)





