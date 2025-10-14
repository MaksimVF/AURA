
from lark import Lark, Transformer, v_args
import json

# Загрузка грамматики
with open("astro_grammar_v0_2.lark", "r", encoding="utf-8") as f:
    grammar = f.read()

parser = Lark(grammar, start="start", parser="lalr")

class AstroTransformer(Transformer):
    def start(self, items):
        return list(items)

    def command(self, items):
        name = str(items[0])
        args = items[1] if len(items) > 1 else {}
        return {"type": "command", "name": name, "args": args}

    def arg_list(self, items):
        return dict(items)

    def arg(self, items):
        return (str(items[0]), items[1])

    def nested_call(self, items):
        name = str(items[0])
        args = items[1] if len(items) > 1 else {}
        return {"type": "call", "name": name, "args": args}

    def compare_expr(self, items):
        if len(items) == 3:
            return {"type": "compare", "left": items[0], "op": str(items[1]), "right": items[2]}
        else:
            return items[0]

    def or_expr(self, items):
        return {"type": "or", "values": items}

    def and_expr(self, items):
        return {"type": "and", "values": items}

    def not_expr(self, items):
        return {"type": "not", "value": items[0]}

    def value(self, items):
        return items[0]

    # Handle terminal symbols
    def STRING(self, token):
        return str(token)[1:-1]  # Remove quotes

    def NUMBER(self, token):
        try:
            return float(str(token)) if '.' in str(token) else int(str(token))
        except ValueError:
            return str(token)

    def BOOLEAN(self, token):
        return str(token) == "true"

    def IDENTIFIER(self, token):
        return str(token)

def parse_script(script):
    """Parse an AstroScript and return the AST as JSON"""
    tree = parser.parse(script)
    ast = AstroTransformer().transform(tree)
    return json.dumps(ast, indent=2, ensure_ascii=False)

# Пример использования
if __name__ == "__main__":
    script = '''
    # Натальная карта
    chart(type="natal", date="1987-03-22", place="Moscow")

    // Фильтр аспектов
    filter(expr=(planet="Mars" or planet="Saturn") and orb<=5)
    '''

    result = parse_script(script)
    print(result)
