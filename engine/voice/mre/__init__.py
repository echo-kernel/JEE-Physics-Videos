"""Experimental Hindi-first CurioMotion speech research modules.

The pipeline parses Hindi, plans coarse gestures, and renders an experimental
source/resonance signal. It is not a validated or intelligible speech engine.
"""
from .dynamics import ReactionConfig, ReactionIntent, generate_reaction_signal
from .renderer import write_reaction_wav
from .orthography import Akshara, segment_hindi
from .gestures import Gesture, GesturePlan, GestureSample, plan_hindi_gestures, sample_gesture_plan
from .acoustics import render_gesture_audio

__all__ = [
    "ReactionConfig", "ReactionIntent", "generate_reaction_signal",
    "write_reaction_wav", "Akshara", "segment_hindi", "Gesture",
    "GesturePlan", "GestureSample", "plan_hindi_gestures",
    "sample_gesture_plan", "render_gesture_audio",
]
