"""Experimental Hindi-first CurioMotion speech research modules.

The gesture planner emits control trajectories only; the MRE renderer emits a
non-speech experimental signal. Neither currently generates intelligible speech.
"""
from .dynamics import ReactionConfig, ReactionIntent, generate_reaction_signal
from .renderer import write_reaction_wav
from .orthography import Akshara, segment_hindi
from .gestures import Gesture, GesturePlan, GestureSample, plan_hindi_gestures, sample_gesture_plan

__all__ = [
    "ReactionConfig", "ReactionIntent", "generate_reaction_signal",
    "write_reaction_wav", "Akshara", "segment_hindi", "Gesture",
    "GesturePlan", "GestureSample", "plan_hindi_gestures",
    "sample_gesture_plan",
]
