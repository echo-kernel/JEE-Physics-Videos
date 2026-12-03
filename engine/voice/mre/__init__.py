"""Experimental Meaning-Reaction Engine (MRE).

Research-only: output is not validated as intelligible speech.
"""
from .dynamics import ReactionConfig, ReactionIntent, generate_reaction_signal
from .renderer import write_reaction_wav

__all__ = [
    "ReactionConfig",
    "ReactionIntent",
    "generate_reaction_signal",
    "write_reaction_wav",
]
