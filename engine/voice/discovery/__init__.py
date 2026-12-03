"""Research-only tools for testing speech-generation hypotheses.

No audio synthesis is performed by this package.
"""
from .program import (
    Edge,
    Edit,
    Node,
    Operator,
    PortType,
    Program,
    enumerate_edits,
    minimal_program,
)
from .search import (
    EditRecord,
    StructuralConstraints,
    counterfactual_step,
    structural_score,
)

__all__ = [
    "Edge", "Edit", "Node", "Operator", "PortType", "Program",
    "enumerate_edits", "minimal_program", "EditRecord",
    "StructuralConstraints", "counterfactual_step", "structural_score",
]
