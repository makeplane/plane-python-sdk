"""Generate the typed v2 operations that have no hand-written SDK resource yet.

Run from the SDK root with python -m scripts.generate_v2_operations <openapi-dir>.
"""

from __future__ import annotations

import argparse
import importlib
import inspect
import json
import keyword
import pkgutil
import re
from pathlib import Path
from typing import Any

from plane.api import v2
from plane.api.v2._kernel.resource import V2Resource

from .generate_v2_constants import _format

ROOT = Path(__file__).resolve().parents[1]
VERBS = {"get", "post", "patch", "put", "delete", "head"}
PRIMITIVES = {
    "string": "str",
    "integer": "int",
    "number": "float",
    "boolean": "bool",
    "null": "None",
}
HEADER = "# Generated from v2 OpenAPI by scripts/generate_v2_operations.py.\n"


def quoted(value: str, *, wrap: bool = False) -> str:
    if not wrap:
        return repr(value)
    # Adjacent literals keep the exact type expression or route on readable lines.
    width = max(1, min(64, (len(value) + 1) // 2))
    chunks = (repr(value[start : start + width]) for start in range(0, len(value), width))
    return "(\n" + "\n".join(chunks) + "\n)"


def existing_operations() -> set[str]:
    operation_ids = set()
    for info in pkgutil.walk_packages(v2.__path__, f"{v2.__name__}."):
        parts = info.name.removeprefix(f"{v2.__name__}.").split(".")
        if parts[0] == "operations" or any(part.startswith("_") for part in parts):
            continue
        for _, member in inspect.getmembers(importlib.import_module(info.name), inspect.isclass):
            if (
                member.__module__ == info.name
                and issubclass(member, V2Resource)
                and member is not V2Resource
            ):
                operation_ids.update(member.operations.values())
    return operation_ids


class Types:
    def __init__(self, components: dict[str, Any]):
        self.components = components
        self.definitions: dict[str, str | None] = {}

    def annotation(self, schema: dict[str, Any], name: str) -> str:
        if ref := schema.get("$ref"):
            component = ref.rsplit("/", 1)[-1]
            component_name = "Schema" + re.sub(r"[^a-zA-Z0-9_]", "_", component)
            if component_name not in self.definitions:
                self.definitions[component_name] = None
                annotation = self.annotation(self.components[component], component_name)
                if self.definitions[component_name] is None:
                    prefix = f"{component_name}: TypeAlias = "
                    self.definitions[component_name] = prefix + quoted(
                        annotation, wrap=len(prefix + repr(annotation)) > 100
                    )
            result = component_name
        elif variants := schema.get("oneOf") or schema.get("anyOf"):
            result = " | ".join(
                dict.fromkeys(
                    self.annotation(part, f"{name}Choice{i}") for i, part in enumerate(variants, 1)
                )
            )
        elif enum := schema.get("enum"):
            result = f"Literal[{', '.join(repr(value) for value in enum)}]"
        elif (parts := schema.get("allOf")) and len(parts) == 1:
            result = self.annotation(parts[0], name)
        elif schema.get("type") == "array":
            result = f"list[{self.annotation(schema.get('items', {}), name + 'Item')}]"
        elif properties := schema.get("properties"):
            required = set(schema.get("required", ()))
            fields = {
                key: self.annotation(value, name + pascal(key)) for key, value in properties.items()
            }
            if name not in self.definitions or self.definitions[name] is None:
                lines = [f"class {name}(TypedDict, total=False):"]
                if all(key.isidentifier() and not keyword.iskeyword(key) for key in fields):
                    for key, value in fields.items():
                        lines.append(f"    {key}: {required_annotation(key, value, required)}")
                else:
                    lines = [f'{name} = TypedDict("{name}", {{']
                    for key, value in fields.items():
                        lines.append(f"    {key!r}: {required_annotation(key, value, required)!r},")
                    lines.append("}, total=False)")
                self.definitions[name] = "\n".join(lines)
            result = name
        elif schema.get("type") == "object":
            extra = schema.get("additionalProperties")
            if isinstance(extra, dict):
                result = f"dict[str, {self.annotation(extra, name + 'Value')}]"
            else:
                result = "dict[str, JsonValue]"
        else:
            result = PRIMITIVES.get(schema.get("type"), "JsonValue")
        return f"{result} | None" if schema.get("nullable") else result

    def source(self) -> str:
        content = HEADER + """from __future__ import annotations

from typing import Literal, TypeAlias

from pydantic import JsonValue
from typing_extensions import Required, TypedDict
"""
        return _format(
            content
            + "\n\n"
            + "\n\n\n".join(
                definition for definition in self.definitions.values() if definition is not None
            )
        )


def required_annotation(key: str, value: str, required: set[str]) -> str:
    return f"Required[{value}]" if key in required else value


def pascal(value: str) -> str:
    return "".join(
        part[:1].upper() + part[1:] for part in re.split(r"[^a-zA-Z0-9]+", value) if part
    )


def argument_annotation(types: Types, schema: dict[str, Any], name: str) -> str:
    value = types.annotation(schema, name)
    if schema.get("type") == "array":
        return f"Sequence[{value.removeprefix('list[').removesuffix(']')}]"
    return value


def make_method(route: str, method: str, op: dict[str, Any], types: Types) -> str:
    action = op["operationId"]
    name = pascal(action)
    path_ids = {key: key.removesuffix("_id") for key in re.findall(r"{(\w+)}", route)}
    assert len(set(path_ids.values())) == len(path_ids), action
    params: list[str] = []
    values: list[str] = []
    query = [p for p in op.get("parameters", ()) if p["in"] == "query"]
    for parameter in query:
        field = parameter["name"]
        assert (
            field.isidentifier() and not keyword.iskeyword(field) and field not in path_ids.values()
        )
        schema = parameter["schema"]
        annotation = argument_annotation(types, schema, name + pascal(field) + "Param")
        if field in {"fields", "expand"}:
            annotation = f"Sequence[{annotation}]"
        if parameter.get("required"):
            params.append(f"{field}: {annotation}")
        else:
            params.append(f"{field}: {annotation} | None = None")
        if schema.get("type") == "boolean":
            values.append(f"{field!r}: str({field}).lower() if {field} is not None else None")
        else:
            values.append(f"{field!r}: {field}")

    body = op.get("requestBody")
    if body:
        body_type = types.annotation(body["content"]["application/json"]["schema"], name + "Body")
        params.insert(
            0, f"data: {body_type}" if body.get("required") else f"data: {body_type} | None = None"
        )

    success = {
        code: response.get("content", {}).get("application/json")
        for code, response in op["responses"].items()
        if code.startswith("2")
    }
    redirect = "302" in op["responses"] and not success
    response_types = [
        types.annotation(content["schema"], name + f"Response{code}") if content else "None"
        for code, content in success.items()
    ]
    response_type = "str" if redirect else " | ".join(dict.fromkeys(response_types)) or "None"
    args = [
        "self",
        *(f"{argument}: str" for argument in path_ids.values()),
        *(["*", *params] if params else []),
    ]
    keys = ", ".join(f"{key}={argument}" for key, argument in path_ids.items())
    lookup = f"self.url_for({action!r}{', ' + keys if keys else ''})"
    description = (
        "Return the signed redirect URL without following it."
        if redirect
        else f"Send the {method.upper()} request and return the API response."
    )
    lines = [
        f"    def {action}({', '.join(args)}) -> {response_type}:",
        f'        """{description}"""',
    ]
    if redirect:
        assert not query and not body, action
        lines.append(f"        return self.transport.get_redirect_location({lookup})")
    else:
        query_args = (
            f", params=self._query({{{', '.join(values)}}}, action={action!r})" if values else ""
        )
        json_arg = ", json=data" if body else ""
        call = f"self.transport.request({method.upper()!r}, {lookup}{query_args}{json_arg})"
        lines.append(f"        {'return ' if response_type != 'None' else ''}{call}")
    return "\n".join(lines)


def generate(openapi: Path, sdk_root: Path) -> None:
    types = Types(json.loads((openapi / "components.json").read_text())["schemas"])
    existing = existing_operations()
    routes = {}
    for file in sorted((openapi / "paths").glob("*.json")):
        for route, operations in json.loads(file.read_text()).items():
            for method, op in operations.items():
                if method not in VERBS:
                    continue
                action = op["operationId"]
                if action not in existing:
                    if action in routes:
                        raise ValueError(f"Duplicate OpenAPI operation: {action}")
                    routes[action] = (route, method, op)
    methods = [make_method(*routes[action], types) for action in sorted(routes)]
    source = HEADER + """
from __future__ import annotations

from collections.abc import Sequence
from typing import Literal

from pydantic import BaseModel"""
    if any(re.search(r"\bJsonValue\b", method) for method in methods):
        source += ", JsonValue"
    source += "\n\n"
    if types.definitions:
        names = [
            name
            for name in sorted(types.definitions, key=str.casefold)
            if any(re.search(rf"\b{name}\b", method) for method in methods)
        ]
        if names:
            source += "from ._generated.operation_types import (\n" + ",\n".join(names) + ",\n)\n"
    source += "from ._kernel.resource import V2Resource\n"
    source += '''

class Operations(V2Resource[BaseModel, BaseModel, BaseModel]):
    """Documented v2 operations with no hand-written resource method."""

    path = ""

    def url_for(self, method: str, **path_params: str) -> str:
        return self._format_path(self.extra_paths[method], method, **path_params)

'''
    source += "\n    extra_paths = {\n"
    for name in sorted(routes):
        path = routes[name][0].removeprefix("/api/v2")
        prefix = f"        {name!r}: "
        source += prefix + quoted(path, wrap=len(prefix + repr(path)) + 1 > 100) + ",\n"
    source += "    }\n    operations = {name: name for name in extra_paths}\n\n"
    source += "\n\n".join(methods) + "\n"
    output = sdk_root / "plane/api/v2"
    (output / "_generated").mkdir(parents=True, exist_ok=True)
    (output / "operations.py").write_text(_format(source))
    (output / "_generated/operation_types.py").write_text(types.source())
    print(f"Generated {len(routes)} v2 operations.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("openapi", type=Path)
    parser.add_argument("--sdk-root", type=Path, default=ROOT)
    args = parser.parse_args()
    generate(args.openapi, args.sdk_root)
