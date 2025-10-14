


"""
AstroScript Parser Module
Parses AstroScript DSL into AST format.
"""

import json
from typing import Dict, Any, Union, List

def parse_value(tok: str) -> Union[str, int, float, bool]:
    """Parse a value token."""
    tok = tok.strip()
    if len(tok) >= 2 and tok[0] in ('"', "'") and tok[-1] == tok[0]:
        return tok[1:-1]
    if tok.lower() == "true":
        return True
    if tok.lower() == "false":
        return False
    try:
        if "." in tok:
            return float(tok)
        else:
            return int(tok)
    except:
        return tok

def split_top_level_commas(text: str) -> List[str]:
    """Split by commas not inside quotes."""
    res = []
    cur = []
    in_quote = False
    quote_char = None

    for ch in text:
        if ch in ('"', "'"):
            if not in_quote:
                in_quote = True
                quote_char = ch
            elif quote_char == ch:
                in_quote = False
        if ch == "," and not in_quote:
            res.append("".join(cur))
            cur = []
        else:
            cur.append(ch)

    if cur:
        res.append("".join(cur))

    return [r.strip() for r in res]

def simple_parse(script: str) -> Dict[str, Any]:
    """Simple parser for AstroScript."""
    statements = [s.strip() for s in script.split(";") if s.strip()]
    ast = {"type": "Program", "body": []}

    for st in statements:
        s = st.strip()
        if s.startswith("chart"):
            inner = s[s.find("(")+1:s.rfind(")")]
            parts = [p.strip() for p in split_top_level_commas(inner) if p.strip()]
            chart_type = parts[0].strip().strip('"').strip("'")
            params = {}

            for p in parts[1:]:
                if "=" in p:
                    k, v = p.split("=", 1)
                    params[k.strip()] = parse_value(v.strip())

            node = {
                "type": "ChartDeclaration",
                "chartType": chart_type,
                "params": params
            }
            ast["body"].append(node)

        elif s.startswith("aspects"):
            inner = s[s.find("(")+1:s.rfind(")")]
            parts = [p.strip() for p in split_top_level_commas(inner) if p.strip()]
            aspects = []
            params = {}

            for p in parts:
                if "=" in p:
                    k, v = p.split("=", 1)
                    params[k.strip()] = parse_value(v.strip())
                else:
                    cleaned = p.strip().strip('"').strip("'")
                    if cleaned:
                        for item in cleaned.split(","):
                            it = item.strip().strip('"').strip("'")
                            if it:
                                aspects.append(it)

            node = {
                "type": "AspectsDeclaration",
                "aspects": aspects,
                "filters": params
            }
            ast["body"].append(node)

        elif s.startswith("filter"):
            inner = s[s.find("(")+1:s.rfind(")")]
            node = {
                "type": "FilterDeclaration",
                "expr": inner
            }
            ast["body"].append(node)

        elif s.startswith("export"):
            inner = s[s.find("(")+1:s.rfind(")")]
            parts = [p.strip() for p in split_top_level_commas(inner) if p.strip()]
            fmt = parts[0].strip().strip('"').strip("'")
            path = parts[1].strip().strip('"').strip("'") if len(parts) > 1 else None

            node = {
                "type": "ExportDeclaration",
                "format": fmt,
                "path": path
            }
            ast["body"].append(node)

        elif s.startswith("progression"):
            inner = s[s.find("(")+1:s.rfind(")")]
            parts = [p.strip() for p in split_top_level_commas(inner) if p.strip()]
            progression_type = parts[0].strip().strip('"').strip("'")
            params = {}

            for p in parts[1:]:
                if "=" in p:
                    k, v = p.split("=", 1)
                    params[k.strip()] = parse_value(v.strip())

            node = {
                "type": "ProgressionDeclaration",
                "progressionType": progression_type,
                "params": params
            }
            ast["body"].append(node)

        elif s.startswith("solar_return"):
            inner = s[s.find("(")+1:s.rfind(")")]
            parts = [p.strip() for p in split_top_level_commas(inner) if p.strip()]
            params = {}

            for p in parts:
                if "=" in p:
                    k, v = p.split("=", 1)
                    params[k.strip()] = parse_value(v.strip())

            node = {
                "type": "SolarReturnDeclaration",
                "params": params
            }
            ast["body"].append(node)

        elif s.startswith("lunar_return"):
            inner = s[s.find("(")+1:s.rfind(")")]
            parts = [p.strip() for p in split_top_level_commas(inner) if p.strip()]
            params = {}

            for p in parts:
                if "=" in p:
                    k, v = p.split("=", 1)
                    params[k.strip()] = parse_value(v.strip())

            node = {
                "type": "LunarReturnDeclaration",
                "params": params
            }
            ast["body"].append(node)

        else:
            ast["body"].append({"type": "RawStatement", "raw": s})

    return ast

def parse(script: str) -> Dict[str, Any]:
    """
    Parse AstroScript into AST.

    Args:
        script: AstroScript code to parse

    Returns:
        AST dictionary

    Raises:
        ValueError: If script is invalid or empty
        SyntaxError: If script has syntax errors
    """
    # Validate input
    if not script or not isinstance(script, str):
        raise ValueError("Script cannot be empty or None")

    script = script.strip()
    if not script:
        raise ValueError("Script cannot be empty")

    try:
        # Try to use Lark parser if available
        from lark import Lark, Transformer, UnexpectedInput

        grammar = r"""
            start: statement (";" statement)*

            statement: chart_decl
                     | aspects_decl
                     | filter_decl
                     | export_decl
                     | progression_decl
                     | solar_return_decl
                     | lunar_return_decl

            chart_decl: "chart" "(" chart_type ("," param_list)? ")"
            chart_type: CNAME
            param_list: param ("," param)*
            param: CNAME "=" value
            value: STRING -> string
                 | SIGNED_NUMBER -> number
                 | "true"  -> true
                 | "false" -> false

            aspects_decl: "aspects" "(" aspect_list? ("," param_list)? ")"
            aspect_list: aspect_type ("," aspect_type)*
            aspect_type: "major" | "minor" | "conjunction" | "opposition" | "trine" | "square" | "sextile" | "quincunx" | "sesquiquadrate"

            filter_decl: "filter" "(" filter_expr ")"
            filter_expr: condition (("and"|"or") condition)*
            condition: CNAME comp_op value
            comp_op: "=" | "!=" | ">" | "<" | ">=" | "<="

            export_decl: "export" "(" export_format ("," STRING)? ")"

            export_format: "pdf" | "json" | "svg" | "html" | "png" | "csv"

            progression_decl: "progression" "(" progression_type ("," param_list)? ")"
            progression_type: "secondary" | "tertiary" | "solar_arc" | "lunar_arc"

            solar_return_decl: "solar_return" "(" (param_list)? ")"
            lunar_return_decl: "lunar_return" "(" (param_list)? ")"

            %import common.CNAME
            %import common.SIGNED_NUMBER
            %import common.ESCAPED_STRING -> STRING
            %import common.WS
            %ignore WS
        """

        parser = Lark(grammar, start='start', parser='lalr', maybe_placeholders=False)

        try:
            tree = parser.parse(script)

            class ToAST(Transformer):
                def start(self, items):
                    return {"type": "Program", "body": items}

                def chart_decl(self, items):
                    chart_type = items[0].value if hasattr(items[0], 'value') else str(items[0])
                    params = {}
                    if len(items) > 1 and items[1] is not None:
                        for p in items[1]:
                            params[p[0]] = p[1]
                    return {"type": "ChartDeclaration", "chartType": chart_type, "params": params}

                def param(self, items):
                    key = str(items[0])
                    val = items[1]
                    return (key, val)

                def string(self, s):
                    v = s[0].value
                    return v[1:-1]

                def number(self, n):
                    x = n[0].value
                    return float(x) if '.' in x else int(x)

                def true(self, _):
                    return True

                def false(self, _):
                    return False

                def aspects_decl(self, items):
                    aspects = []
                    params = {}
                    for it in items:
                        if isinstance(it, list):
                            aspects = [str(x) for x in it]
                        elif isinstance(it, tuple):
                            params[it[0]] = it[1]
                    return {"type": "AspectsDeclaration", "aspects": aspects, "filters": params}

                def aspect_list(self, items):
                    return [str(i) for i in items]

                def export_decl(self, items):
                    fmt = items[0].value if hasattr(items[0], 'value') else str(items[0])
                    path = None
                    if len(items) > 1:
                        path = items[1][1:-1] if hasattr(items[1], 'value') else str(items[1])
                    return {"type": "ExportDeclaration", "format": fmt, "path": path}

                def progression_decl(self, items):
                    progression_type = items[0].value if hasattr(items[0], 'value') else str(items[0])
                    params = {}
                    if len(items) > 1 and items[1] is not None:
                        for p in items[1]:
                            params[p[0]] = p[1]
                    return {"type": "ProgressionDeclaration", "progressionType": progression_type, "params": params}

                def progression_type(self, items):
                    return items[0]

                def solar_return_decl(self, items):
                    params = {}
                    if len(items) > 0 and items[0] is not None:
                        for p in items[0]:
                            params[p[0]] = p[1]
                    return {"type": "SolarReturnDeclaration", "params": params}

                def lunar_return_decl(self, items):
                    params = {}
                    if len(items) > 0 and items[0] is not None:
                        for p in items[0]:
                            params[p[0]] = p[1]
                    return {"type": "LunarReturnDeclaration", "params": params}

            ast = ToAST().transform(tree)
            return ast

        except UnexpectedInput as e:
            raise SyntaxError(f"Syntax error in script: {str(e)}")

    except ImportError:
        # Fallback to simple parser if Lark is not available
        return simple_parse(script)
    except Exception as e:
        # Re-raise with more context
        raise RuntimeError(f"Failed to parse script: {str(e)}")

def validate_ast(ast: Dict[str, Any]) -> bool:
    """
    Validate AST structure.

    Args:
        ast: AST dictionary to validate

    Returns:
        bool: True if AST is valid, False otherwise
    """
    if not ast or "type" not in ast:
        return False

    if ast["type"] != "Program":
        return False

    if "body" not in ast or not isinstance(ast["body"], list):
        return False

    for node in ast["body"]:
        if not isinstance(node, dict) or "type" not in node:
            return False

        node_type = node["type"]
        if node_type == "ChartDeclaration":
            if "chartType" not in node or "params" not in node:
                return False
        elif node_type == "AspectsDeclaration":
            if "aspects" not in node or "filters" not in node:
                return False
        elif node_type == "ExportDeclaration":
            if "format" not in node:
                return False
        elif node_type == "ProgressionDeclaration":
            if "progressionType" not in node or "params" not in node:
                return False
        elif node_type == "SolarReturnDeclaration":
            if "params" not in node:
                return False
        elif node_type == "LunarReturnDeclaration":
            if "params" not in node:
                return False
        elif node_type == "FilterDeclaration":
            if "expr" not in node:
                return False

    return True

