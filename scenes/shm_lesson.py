from pathlib import Path
import json
import numpy as np
from manim import *

ROOT = Path(__file__).resolve().parents[1]
AUDIO = ROOT / "media" / "narration"
DURATIONS = json.loads((AUDIO / "durations.json").read_text(encoding="utf-8"))

BG = "#0B1020"
CYAN = "#54D6D0"
GOLD = "#FFC857"
WHITE = "#F4F7FB"
MUTED = "#AAB6CC"

class SHMLesson(Scene):
    def setup(self):
        self.camera.background_color = BG

    def voice(self, key):
        self.add_sound(str(AUDIO / f"{key}.mp3"))
        return DURATIONS[key]

    def section_title(self, text):
        title = Text(text, font_size=34, color=CYAN, weight=BOLD)
        title.to_edge(UP, buff=0.35)
        self.play(FadeIn(title, shift=DOWN * 0.15), run_time=0.6)
        return title

    def construct(self):
        self.intro()
        self.meaning()
        self.equations()
        self.spring()
        self.graph()
        self.example()
        self.advanced()
        self.recap()

    def intro(self):
        d = self.voice("intro")
        title = Text("SIMPLE HARMONIC MOTION", font_size=42, color=CYAN, weight=BOLD)
        subtitle = Text("JEE Physics • Concept + Questions", font_size=25, color=WHITE)
        formula = MathTex(r"a=-\omega^2 x", color=GOLD).scale(1.5)
        group = VGroup(title, subtitle, formula).arrange(DOWN, buff=0.45)
        self.play(Write(title), run_time=1.8)
        self.play(FadeIn(subtitle), Write(formula), run_time=1.6)
        self.wait(max(0.1, d - 3.5))
        self.play(FadeOut(group), run_time=0.6)

    def meaning(self):
        d = self.voice("meaning")
        title = self.section_title("1. What is SHM?")
        line = NumberLine(x_range=[-3, 3, 1], length=8, include_numbers=True, color=MUTED)
        line.shift(DOWN * 0.5)
        center = Dot(line.n2p(0), color=GOLD)
        left = Dot(line.n2p(-2), color=CYAN)
        right = Dot(line.n2p(2), color=CYAN)
        labels = VGroup(
            Text("Extreme", font_size=20, color=CYAN).next_to(left, DOWN),
            Text("Mean position", font_size=20, color=GOLD).next_to(center, DOWN),
            Text("Extreme", font_size=20, color=CYAN).next_to(right, DOWN),
        )
        condition = MathTex(r"a\propto -x", color=GOLD).scale(1.2).to_edge(DOWN, buff=0.55)
        self.play(Create(line), FadeIn(left, center, right), FadeIn(labels), run_time=1.8)
        self.play(Write(condition), run_time=0.8)
        self.wait(max(0.1, d - 3.2))
        self.play(FadeOut(VGroup(title, line, left, center, right, labels, condition)), run_time=0.5)

    def equations(self):
        d = self.voice("equations")
        title = self.section_title("2. The three important equations")
        eqs = VGroup(
            MathTex(r"x=A\cos(\omega t)", color=CYAN),
            MathTex(r"v=-A\omega\sin(\omega t)", color=WHITE),
            MathTex(r"a=-A\omega^2\cos(\omega t)=-\omega^2x", color=GOLD),
        ).arrange(DOWN, buff=0.55).scale(0.9).move_to(ORIGIN)
        self.play(LaggedStart(*[Write(e) for e in eqs], lag_ratio=0.35), run_time=3.4)
        self.wait(max(0.1, d - 3.8))
        self.play(FadeOut(VGroup(title, eqs)), run_time=0.5)

    def spring(self):
        d = self.voice("spring")
        title = self.section_title("3. Spring–mass system")
        wall = Line(LEFT * 5 + DOWN * 0.2, LEFT * 5 + UP * 1.2, color=MUTED, stroke_width=8)
        base = Line(LEFT * 5 + DOWN * 0.2, RIGHT * 4.5 + DOWN * 0.2, color=MUTED)
        mass = Square(side_length=0.85, color=GOLD, fill_opacity=1).move_to(LEFT * 1.0 + UP * 0.55)
        mass_label = MathTex("m", color=BG).move_to(mass)
        tracker = ValueTracker(0)
        def spring_shape():
            x_end = -1.0 + 0.8 * np.cos(tracker.get_value())
            start = -4.9
            end = x_end - 0.45
            pts = [np.array([start, 0.55, 0])]
            n = 18
            for i in range(1, n):
                x = start + (end - start) * i / n
                y = 0.55 + (0.22 if i % 2 else -0.22)
                pts.append(np.array([x, y, 0]))
            pts.append(np.array([end, 0.55, 0]))
            return VMobject(color=CYAN, stroke_width=4).set_points_as_corners(pts)
        spring = always_redraw(spring_shape)
        moving_mass = always_redraw(lambda: Square(side_length=0.85, color=GOLD, fill_opacity=1).move_to(np.array([-1.0 + 0.8 * np.cos(tracker.get_value()), 0.55, 0])))
        moving_label = always_redraw(lambda: MathTex("m", color=BG).move_to(moving_mass))
        equation = MathTex(r"F=-kx\quad\Rightarrow\quad \omega=\sqrt{\frac{k}{m}}", color=WHITE).scale(0.85).to_edge(DOWN, buff=0.55)
        self.play(Create(wall), Create(base), FadeIn(spring), FadeIn(moving_mass), FadeIn(moving_label), run_time=1.5)
        self.play(Write(equation), run_time=1.0)
        self.play(tracker.animate.set_value(2 * PI), run_time=max(2.0, d - 3.2), rate_func=linear)
        self.play(FadeOut(VGroup(title, wall, base, spring, moving_mass, moving_label, equation)), run_time=0.5)

    def graph(self):
        d = self.voice("graph")
        title = self.section_title("4. Reading the SHM graph")
        axes = Axes(x_range=[0, 2 * PI, PI / 2], y_range=[-1.4, 1.4, 1], x_length=9, y_length=3.4, tips=False, axis_config={"color": MUTED})
        axes.shift(DOWN * 0.35)
        curve = axes.plot(lambda t: np.cos(t), x_range=[0, 2 * PI], color=CYAN, stroke_width=5)
        label = MathTex(r"x=A\cos(\omega t)", color=GOLD).next_to(axes, UP, buff=0.25)
        self.play(Create(axes), Write(label), run_time=1.2)
        self.play(Create(curve), run_time=2.0)
        self.wait(max(0.1, d - 3.5))
        self.play(FadeOut(VGroup(title, axes, curve, label)), run_time=0.5)

    def example(self):
        d = self.voice("example")
        title = self.section_title("5. JEE Main solved example")
        q = Text("m = 0.5 kg     k = 200 N/m     A = 0.10 m", font_size=25, color=WHITE)
        q.next_to(title, DOWN, buff=0.5)
        steps = VGroup(
            MathTex(r"\omega=\sqrt{\frac{k}{m}}=\sqrt{\frac{200}{0.5}}=20\;\text{rad s}^{-1}", color=CYAN),
            MathTex(r"T=\frac{2\pi}{\omega}=\frac{\pi}{10}\approx0.314\;\text{s}", color=WHITE),
            MathTex(r"v_{\max}=A\omega=2\;\text{m s}^{-1}", color=GOLD),
            MathTex(r"a_{\max}=A\omega^2=40\;\text{m s}^{-2}", color=CYAN),
        ).arrange(DOWN, buff=0.48).scale(0.72).move_to(DOWN * 0.45)
        self.play(FadeIn(q), run_time=0.7)
        self.play(LaggedStart(*[Write(s) for s in steps], lag_ratio=0.2), run_time=4.2)
        self.wait(max(0.1, d - 5.2))
        self.play(FadeOut(VGroup(title, q, steps)), run_time=0.5)

    def advanced(self):
        d = self.voice("advanced")
        title = self.section_title("6. JEE Advanced checkpoint")
        question = Text("At displacement x = A/2, find the speed.", font_size=28, color=WHITE)
        question.move_to(UP * 0.9)
        derivation = VGroup(
            MathTex(r"v^2=\omega^2(A^2-x^2)", color=CYAN),
            MathTex(r"v=\omega\sqrt{A^2-\frac{A^2}{4}}", color=WHITE),
            MathTex(r"\boxed{v=\frac{\sqrt{3}}{2}A\omega}", color=GOLD),
        ).arrange(DOWN, buff=0.55).scale(0.95).move_to(DOWN * 0.45)
        self.play(FadeIn(question), run_time=0.7)
        self.play(LaggedStart(*[Write(x) for x in derivation], lag_ratio=0.3), run_time=2.8)
        self.wait(max(0.1, d - 3.8))
        self.play(FadeOut(VGroup(title, question, derivation)), run_time=0.5)

    def recap(self):
        d = self.voice("recap")
        title = Text("SHM QUICK REVISION", font_size=38, color=CYAN, weight=BOLD)
        formulas = VGroup(
            MathTex(r"a=-\omega^2x", color=GOLD),
            MathTex(r"\omega=\sqrt{\frac{k}{m}}", color=WHITE),
            MathTex(r"T=2\pi\sqrt{\frac{m}{k}}", color=CYAN),
        ).arrange(DOWN, buff=0.55).scale(1.1)
        note = Text("Mean position: maximum speed  •  Extreme: zero speed", font_size=21, color=WHITE)
        group = VGroup(title, formulas, note).arrange(DOWN, buff=0.55).move_to(ORIGIN)
        self.play(FadeIn(title), run_time=0.7)
        self.play(LaggedStart(*[Write(x) for x in formulas], lag_ratio=0.25), run_time=2.0)
        self.play(FadeIn(note), run_time=0.7)
        self.wait(max(0.1, d - 3.5))
        self.play(FadeOut(group), run_time=0.6)
