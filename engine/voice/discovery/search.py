"""Structural scoring for CALS candidates; not a speech-quality metric."""
from __future__ import annotations

from dataclasses import dataclass

from .program import Edit, Operator, Program, enumerate_edits


@dataclass(frozen=True)
class StructuralConstraints:
    min_nodes: int = 3
    max_nodes: int = 12
    max_edges: int = 16
    max_parameters: int = 24
    required_operators: tuple[Operator, ...] = ()


@dataclass(frozen=True)
class EditRecord:
    edit: Edit
    accepted: bool
    score_before: int
    score_after: int
    reason: str


def structural_score(program: Program, constraints: StructuralConstraints = StructuralConstraints()) -> int:
    """Lower is better. This score checks graph shape only, never intelligibility."""
    program.validate()
    node_count = len(program.nodes)
    edge_count = len(program.edges)
    parameter_count = sum(len(node.parameters) for node in program.nodes)
    present = {node.operator for node in program.nodes}
    missing_operators = len(set(constraints.required_operators) - present)
    return (
        missing_operators
        + max(0, constraints.min_nodes - node_count)
        + max(0, node_count - constraints.max_nodes)
        + max(0, edge_count - constraints.max_edges)
        + max(0, parameter_count - constraints.max_parameters)
    )


def counterfactual_step(
    program: Program,
    constraints: StructuralConstraints = StructuralConstraints(),
) -> tuple[Program, tuple[EditRecord, ...]]:
    """Evaluate every legal one-step edit and retain the first strict improvement."""
    before = structural_score(program, constraints)
    records: list[EditRecord] = []
    chosen = program
    improved = False

    for edit, candidate in enumerate_edits(program):
        after = structural_score(candidate, constraints)
        accepted = not improved and after < before
        reason = "strict structural improvement" if accepted else (
            "no better than current structural score" if after >= before else
            "a deterministic earlier edit was selected"
        )
        records.append(EditRecord(edit, accepted, before, after, reason))
        if accepted:
            chosen = candidate
            improved = True

    return chosen, tuple(records)
