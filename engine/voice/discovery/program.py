"""Typed, deterministic program grammar for voice-discovery research.

This module describes abstract signal programs only. It does not synthesize audio.
"""
from __future__ import annotations

from dataclasses import dataclass
from enum import Enum
from typing import Iterable


class PortType(str, Enum):
    CONTROL = "control"
    SIGNAL = "signal"


class Operator(str, Enum):
    TIME_BASE = "time_base"
    INTEGRATOR = "integrator"
    NONLINEAR = "nonlinear"
    DELAY = "delay"
    EVENT_GATE = "event_gate"
    ENVELOPE = "envelope"
    MIXER = "mixer"
    OUTPUT = "output"


@dataclass(frozen=True)
class OperatorSpec:
    inputs: tuple[PortType, ...]
    output: PortType | None
    parameters: tuple[tuple[str, float, float, float], ...] = ()


SPECS = {
    Operator.TIME_BASE: OperatorSpec((), PortType.CONTROL, (("rate", 0.25, 4.0, 0.25),)),
    Operator.INTEGRATOR: OperatorSpec((PortType.CONTROL,), PortType.SIGNAL, (("gain", 0.1, 2.0, 0.1),)),
    Operator.NONLINEAR: OperatorSpec((PortType.SIGNAL,), PortType.SIGNAL, (("drive", 0.1, 3.0, 0.1),)),
    Operator.DELAY: OperatorSpec((PortType.SIGNAL,), PortType.SIGNAL, (("amount", 0.0, 1.0, 0.1),)),
    Operator.EVENT_GATE: OperatorSpec((PortType.CONTROL, PortType.SIGNAL), PortType.SIGNAL, (("threshold", 0.1, 0.9, 0.1),)),
    Operator.ENVELOPE: OperatorSpec((PortType.CONTROL,), PortType.SIGNAL, (("sustain", 0.1, 1.0, 0.1),)),
    Operator.MIXER: OperatorSpec((PortType.SIGNAL, PortType.SIGNAL), PortType.SIGNAL, (("balance", 0.0, 1.0, 0.1),)),
    Operator.OUTPUT: OperatorSpec((PortType.SIGNAL,), None, ()),
}


@dataclass(frozen=True, order=True)
class Edge:
    source: str
    target: str
    input_index: int


@dataclass(frozen=True)
class Node:
    node_id: str
    operator: Operator
    parameters: tuple[tuple[str, float], ...] = ()

    def parameter_map(self) -> dict[str, float]:
        return dict(self.parameters)


@dataclass(frozen=True)
class Program:
    nodes: tuple[Node, ...]
    edges: tuple[Edge, ...]

    def node_map(self) -> dict[str, Node]:
        return {node.node_id: node for node in self.nodes}

    def validate(self) -> None:
        node_map = self.node_map()
        if not node_map or len(node_map) != len(self.nodes):
            raise ValueError("program must contain uniquely named nodes")
        if len([n for n in self.nodes if n.operator is Operator.OUTPUT]) != 1:
            raise ValueError("program must contain exactly one output node")

        incoming: dict[tuple[str, int], Edge] = {}
        for edge in self.edges:
            if edge.source not in node_map or edge.target not in node_map:
                raise ValueError("edge references an unknown node")
            target_spec = SPECS[node_map[edge.target].operator]
            if edge.input_index < 0 or edge.input_index >= len(target_spec.inputs):
                raise ValueError("edge targets an invalid input port")
            key = (edge.target, edge.input_index)
            if key in incoming:
                raise ValueError("input port has multiple incoming edges")
            source_type = SPECS[node_map[edge.source].operator].output
            if source_type is None or source_type is not target_spec.inputs[edge.input_index]:
                raise ValueError("edge connects incompatible port types")
            incoming[key] = edge

        for node in self.nodes:
            for index in range(len(SPECS[node.operator].inputs)):
                if (node.node_id, index) not in incoming:
                    raise ValueError(f"input {index} of {node.node_id} is not connected")
            allowed = {name for name, _, _, _ in SPECS[node.operator].parameters}
            values = node.parameter_map()
            if len(values) != len(node.parameters) or set(values) - allowed:
                raise ValueError(f"invalid parameters for {node.node_id}")
            for name, value in values.items():
                _, low, high, _ = next(p for p in SPECS[node.operator].parameters if p[0] == name)
                if not low <= value <= high:
                    raise ValueError(f"parameter {name} out of range on {node.node_id}")

        # A depth-first traversal rejects cycles and disconnected nodes.
        adjacency = {node_id: [] for node_id in node_map}
        for edge in self.edges:
            adjacency[edge.source].append(edge.target)
        visiting: set[str] = set()
        visited: set[str] = set()

        def visit(node_id: str) -> None:
            if node_id in visiting:
                raise ValueError("program graph must be acyclic")
            if node_id in visited:
                return
            visiting.add(node_id)
            for child in adjacency[node_id]:
                visit(child)
            visiting.remove(node_id)
            visited.add(node_id)

        for node_id in sorted(node_map):
            visit(node_id)
        reachable = set()
        output_id = next(n.node_id for n in self.nodes if n.operator is Operator.OUTPUT)
        reverse = {node_id: [] for node_id in node_map}
        for edge in self.edges:
            reverse[edge.target].append(edge.source)
        stack = [output_id]
        while stack:
            current = stack.pop()
            if current not in reachable:
                reachable.add(current)
                stack.extend(reverse[current])
        if reachable != set(node_map):
            raise ValueError("all nodes must contribute to the output")


@dataclass(frozen=True)
class Edit:
    kind: str
    target: str
    detail: str
    before: str
    after: str


def _replace_node(program: Program, replacement: Node) -> Program:
    nodes = tuple(replacement if n.node_id == replacement.node_id else n for n in program.nodes)
    return Program(nodes, program.edges)


def enumerate_edits(program: Program) -> tuple[tuple[Edit, Program], ...]:
    """Return legal single edits in a stable, reproducible order."""
    program.validate()
    candidates: list[tuple[Edit, Program]] = []
    nodes = program.node_map()

    # Operator substitutions preserve the exact port signature.
    for node in sorted(program.nodes, key=lambda item: item.node_id):
        current = SPECS[node.operator]
        for operator in Operator:
            spec = SPECS[operator]
            if operator == node.operator or spec.inputs != current.inputs or spec.output != current.output:
                continue
            defaults = tuple((name, low) for name, low, _, _ in spec.parameters)
            changed = Node(node.node_id, operator, defaults)
            edited = _replace_node(program, changed)
            try:
                edited.validate()
            except ValueError:
                continue
            candidates.append((Edit("operator", node.node_id, "replace operator", node.operator.value, operator.value), edited))

    # Parameter steps are bounded and use each parameter's declared step.
    for node in sorted(program.nodes, key=lambda item: item.node_id):
        spec = SPECS[node.operator]
        values = node.parameter_map()
        for name, low, high, step in spec.parameters:
            current = values.get(name, low)
            for direction in (-1, 1):
                updated = round(current + direction * step, 8)
                if updated < low or updated > high:
                    continue
                new_values = dict(values)
                new_values[name] = updated
                changed = Node(node.node_id, node.operator, tuple(sorted(new_values.items())))
                edited = _replace_node(program, changed)
                candidates.append((Edit("parameter", node.node_id, name, str(current), str(updated)), edited))

    # Rewire one input to another compatible source, provided the result remains a DAG.
    existing = set(program.edges)
    for target in sorted(program.nodes, key=lambda item: item.node_id):
        for index, expected_type in enumerate(SPECS[target.operator].inputs):
            old_edge = next(e for e in program.edges if e.target == target.node_id and e.input_index == index)
            for source in sorted(program.nodes, key=lambda item: item.node_id):
                if source.node_id == target.node_id:
                    continue
                if SPECS[source.operator].output is not expected_type:
                    continue
                new_edge = Edge(source.node_id, target.node_id, index)
                if new_edge in existing or new_edge == old_edge:
                    continue
                new_edges = tuple(sorted((set(program.edges) - {old_edge}) | {new_edge}))
                edited = Program(program.nodes, new_edges)
                try:
                    edited.validate()
                except ValueError:
                    continue
                candidates.append((Edit("edge", target.node_id, f"input {index}", old_edge.source, source.node_id), edited))

    return tuple(candidates)


def minimal_program() -> Program:
    """Small valid abstract graph used for deterministic simulator tests."""
    program = Program(
        nodes=(
            Node("clock", Operator.TIME_BASE, (("rate", 1.0),)),
            Node("source", Operator.INTEGRATOR, (("gain", 1.0),)),
            Node("shape", Operator.NONLINEAR, (("drive", 1.0),)),
            Node("out", Operator.OUTPUT),
        ),
        edges=(
            Edge("clock", "source", 0),
            Edge("source", "shape", 0),
            Edge("shape", "out", 0),
        ),
    )
    program.validate()
    return program
