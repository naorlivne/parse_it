import ast
from typing import Any
from contextlib import suppress


def estimate_type(node: Any, none_values=None) -> Any:
    """ Takes any type and return it's value in a type it estimates it to be based on ast.literal_eval & internal logic,
    if the result is a list or a dict will recurse to run all internal values as well, in case of problems parsing the
    string with ast.literal_eval it will fallback to sticking with the original type
     
            Arguments:
                node -- the string a type estimation is needed for
                none_values -- the values that should be converted to `None`
            Returns:
                node -- the value of the string in the estimated type

    """

    if none_values is None:
        none_values = {"", "null", "none"}

    # dicts & lists are kept as they are with only the values inside of them being estimated
    if isinstance(node, dict):
        return {
            key: estimate_type(value, none_values=none_values)
            for key, value in node.items()
        }
    if isinstance(node, list):
        return [
            estimate_type(item, none_values=none_values)
            for item in node
        ]

    if isinstance(node, str):
        if node.lower() in {"true", "false"}:
            node = node.title()
        elif node.lower() in none_values:
            node = "None"

        # TypeError is raised for strings that look like a set/dict of unhashable values, for example "{{0}}"
        with suppress(ValueError, SyntaxError, TypeError):
            node = ast.literal_eval(node)
            if isinstance(node, (dict, list)):
                node = estimate_type(node, none_values=none_values)

    return node
