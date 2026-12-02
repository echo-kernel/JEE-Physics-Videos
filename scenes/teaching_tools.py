"""Reusable teacher-style animation tools for CurioMotion Explains lessons.

Usage in a lesson scene:
    from scenes.teaching_tools import TeachingToolsMixin

    class GraphLesson(TeachingToolsMixin, Scene):
        def construct(self):
            equation = MathTex(r"v = \frac{dx}{dt}")
            self.write_step(equation)
            self.point_at(equation, equation[0])
            self.hide_cursor()
"""
from manim import *


class TeachingToolsMixin:
    """Cursor, progressive writing, tracing and focus helpers for Manim scenes."""

    def create_teaching_cursor(self, color=GOLD):
        ring = Circle(radius=0.105, color=color, stroke_width=3)
        core = Dot(radius=0.035, color=WHITE)
        cursor = VGroup(ring, core)
        cursor.set_z_index(100)
        return cursor

    def show_cursor(self, point, color=GOLD, run_time=0.25):
        if not hasattr(self, "_teaching_cursor"):
            self._teaching_cursor = self.create_teaching_cursor(color)
        self._teaching_cursor.move_to(point)
        self.play(FadeIn(self._teaching_cursor, scale=0.7), run_time=run_time)
        return self._teaching_cursor

    def move_cursor(self, point, run_time=0.45, rate_func=smooth):
        if not hasattr(self, "_teaching_cursor"):
            self.show_cursor(point)
        else:
            self.play(self._teaching_cursor.animate.move_to(point),
                      run_time=run_time, rate_func=rate_func)
        return self._teaching_cursor

    def point_at(self, target, point=None, run_time=0.4, offset=RIGHT * 0.22 + DOWN * 0.18):
        """Move the cursor beside a formula, label, graph feature or diagram part."""
        # Accept either a Manim mobject or an explicit point (e.g. NumberLine.n2p()).
        anchor = point if point is not None else (
            target.get_center() if hasattr(target, "get_center") else np.asarray(target, dtype=float)
        )
        if not hasattr(self, "_teaching_cursor"):
            self.show_cursor(anchor + offset)
        else:
            self.move_cursor(anchor + offset, run_time=run_time)
        return self._teaching_cursor

    def write_step(self, mob, run_time=1.25, color=GOLD, show_cursor=True):
        """Reveal one equation/text step while the cursor tracks the writing."""
        start = mob.get_left() + DOWN * 0.22
        end = mob.get_right() + DOWN * 0.22
        if show_cursor:
            if not hasattr(self, "_teaching_cursor"):
                self.show_cursor(start, color=color, run_time=0.18)
            else:
                self._teaching_cursor.move_to(start)
        animations = [Write(mob)]
        if show_cursor:
            animations.append(self._teaching_cursor.animate.move_to(end))
        self.play(*animations, run_time=run_time)
        return mob

    def trace_path(self, path, run_time=1.5, color=GOLD, create_path=False):
        """Move the cursor along a graph, vector, trajectory or drawn route."""
        if not hasattr(self, "_teaching_cursor"):
            self.show_cursor(path.get_start(), color=color)
        if create_path:
            self.play(Create(path), MoveAlongPath(self._teaching_cursor, path),
                      run_time=run_time, rate_func=linear)
        else:
            self.play(MoveAlongPath(self._teaching_cursor, path),
                      run_time=run_time, rate_func=linear)
        return path

    def focus_on(self, mob, color=GOLD, run_time=0.35, buff=0.12):
        """Outline the exact expression or diagram being discussed."""
        frame = SurroundingRectangle(mob, color=color, buff=buff, corner_radius=0.08)
        frame.set_z_index(90)
        self.play(Create(frame), run_time=run_time)
        self.point_at(mob, run_time=0.25)
        return frame

    def hide_cursor(self, run_time=0.2):
        if hasattr(self, "_teaching_cursor"):
            self.play(FadeOut(self._teaching_cursor), run_time=run_time)
            del self._teaching_cursor
