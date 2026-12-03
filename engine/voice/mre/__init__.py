"""Experimental Hindi-first CurioMotion speech research modules.

The current acoustic renderer is a rejected baseline, not a validated speech
engine. The phone/event frontend is an inspectable research scaffold.
"""
from .dynamics import ReactionConfig, ReactionIntent, generate_reaction_signal
from .renderer import write_reaction_wav
from .orthography import Akshara, segment_hindi
from .gestures import Gesture, GesturePlan, GestureSample, plan_hindi_gestures, sample_gesture_plan
from .acoustics import render_gesture_audio
from .phones import (
    PhoneCandidate, SpeechEvent, compile_orthographic_phone_candidates,
    compile_speech_events,
)

__all__ = [
    "ReactionConfig", "ReactionIntent", "generate_reaction_signal",
    "write_reaction_wav", "Akshara", "segment_hindi", "Gesture",
    "GesturePlan", "GestureSample", "plan_hindi_gestures",
    "sample_gesture_plan", "render_gesture_audio", "PhoneCandidate",
    "SpeechEvent", "compile_orthographic_phone_candidates",
    "compile_speech_events",
]
