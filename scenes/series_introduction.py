from pathlib import Path
import json
import numpy as np
from manim import *

ROOT = Path(__file__).resolve().parents[1]
AUDIO = ROOT / "media" / "narration"
DURATIONS = json.loads((AUDIO / "durations.json").read_text(encoding="utf-8"))

BG = "#050816"
PANEL = "#0C1530"
CYAN = "#42F5E8"
BLUE = "#397BFF"
GOLD = "#FFC857"
WHITE = "#F4F7FF"
MUTED = "#9AA9C5"
PURPLE = "#9B7BFF"


class SeriesIntroduction(Scene):
    """A redesigned, trailer-paced brand film for CurioMotion Explains."""

    def setup(self):
        self.camera.background_color = BG

    def voice(self, key):
        self.add_sound(str(AUDIO / f"{key}.mp3"))
        return DURATIONS[key]

    def hold(self, duration, visual_time=0.0):
        self.wait(max(0.2, duration - visual_time))

    def wipe(self, *items):
        live = [item for item in items if item is not None]
        if live:
            self.play(*[FadeOut(item, shift=0.12 * DOWN) for item in live], run_time=0.35)

    def grid(self, opacity=0.35):
        lines = VGroup()
        for x in np.arange(-7, 7.1, 0.7):
            lines.add(Line([x, -4, 0], [x, 4, 0], stroke_color="#1B2B4A", stroke_width=0.7))
        for y in np.arange(-4, 4.1, 0.7):
            lines.add(Line([-7, y, 0], [7, y, 0], stroke_color="#1B2B4A", stroke_width=0.7))
        lines.set_opacity(opacity)
        return lines

    def streaks(self, count=28):
        rng = np.random.default_rng(41)
        group = VGroup()
        for _ in range(count):
            x = rng.uniform(-7, 7)
            y = rng.uniform(-4, 4)
            length = rng.uniform(0.25, 1.2)
            group.add(Line([x, y, 0], [x + length, y - 0.06, 0],
                           stroke_color=CYAN if rng.random() > 0.35 else BLUE,
                           stroke_width=rng.uniform(1.0, 2.5)).set_opacity(0.65))
        return group

    def construct(self):
        self.cold_open()
        self.brand_reveal()
        self.journey_sequence()
        self.visual_learning()
        self.real_pyq_reveal()
        self.final_reveal()

    def cold_open(self):
        d = self.voice("hook")
        grid = self.grid()
        stars = VGroup(*[
            Dot([np.random.uniform(-7, 7), np.random.uniform(-4, 4), 0],
                radius=np.random.uniform(0.012, 0.035),
                color=CYAN if i % 4 == 0 else WHITE).set_opacity(0.75)
            for i in range(120)
        ])
        streaks = self.streaks()
        self.add(grid)
        self.play(FadeIn(stars, lag_ratio=0.004), run_time=0.55)
        self.play(LaggedStart(*[FadeIn(s, shift=0.2 * LEFT) for s in streaks],
                              lag_ratio=0.012), run_time=0.65)

        question = Text("WHAT IF PHYSICS", font_size=47, weight=HEAVY, color=WHITE)
        question2 = Text("FINALLY MADE SENSE?", font_size=47, weight=HEAVY, color=CYAN)
        title = VGroup(question, question2).arrange(DOWN, buff=0.12).move_to(UP * 1.45)
        self.play(FadeIn(title, shift=0.45 * UP, scale=0.92), run_time=0.75)

        # A fast, high-energy collision of a moving particle and a force vector.
        impact_point = ORIGIN + DOWN * 0.45
        rings = VGroup(*[
            Circle(radius=r, color=col, stroke_width=3).move_to(impact_point)
            for r, col in [(0.55, CYAN), (0.95, BLUE), (1.35, PURPLE)]
        ])
        particle = Dot(LEFT * 5 + DOWN * 0.45, radius=0.13, color=GOLD)
        vector = Arrow(LEFT * 2.7 + DOWN * 0.45, RIGHT * 2.5 + DOWN * 0.45,
                       buff=0, color=CYAN, stroke_width=7)
        self.play(MoveAlongPath(particle, Line(particle.get_center(), impact_point)),
                  run_time=0.65, rate_func=rush_into)
        self.play(Flash(impact_point, color=GOLD, flash_radius=1.35, line_length=0.45),
                  LaggedStart(*[Create(r) for r in rings], lag_ratio=0.08),
                  GrowArrow(vector), run_time=0.7)
        equation = MathTex(r"\vec F = m\vec a", color=GOLD).scale(1.65).move_to(impact_point)
        self.play(Write(equation), run_time=0.6)
        slogan = Text("SEE IT.  UNDERSTAND IT.  SOLVE IT.",
                      font_size=27, weight=BOLD, color=WHITE).move_to(DOWN * 2.35)
        self.play(FadeIn(slogan, shift=UP * 0.25), run_time=0.45)
        self.hold(d, 4.4)
        self.wipe(grid, stars, streaks, title, rings, particle, vector, equation, slogan)

    def brand_reveal(self):
        d = self.voice("brand")
        halo = Circle(radius=1.55, color=CYAN, stroke_width=2).set_opacity(0.8)
        orbit1 = Ellipse(width=4.6, height=1.15, color=BLUE, stroke_width=4).rotate(24 * DEGREES)
        orbit2 = Ellipse(width=4.0, height=0.8, color=GOLD, stroke_width=2).rotate(-31 * DEGREES)
        core = Text("CM", font_size=86, weight=HEAVY, color=WHITE)
        emblem = VGroup(halo, orbit1, orbit2, core)
        self.play(Create(halo), run_time=0.55)
        self.play(Create(orbit1), Create(orbit2), run_time=0.75)
        self.play(FadeIn(core, scale=1.8), Flash(ORIGIN, color=CYAN, flash_radius=1.4), run_time=0.55)
        self.play(emblem.animate.scale(0.56).move_to(UP * 1.15), run_time=0.55)

        name = Text("CURIOMOTION", font_size=51, weight=HEAVY, color=WHITE)
        explains = Text("EXPLAINS", font_size=31, weight=BOLD, color=CYAN)
        lockup = VGroup(name, explains).arrange(DOWN, buff=0.03)
        descriptor = Text("THE SCIENCE BEHIND EVERY SOLUTION",
                          font_size=18, color=MUTED, weight=MEDIUM).next_to(lockup, DOWN, buff=0.35)
        exam = Text("JEE MAIN   /   JEE ADVANCED", font_size=25,
                    color=GOLD, weight=BOLD).next_to(descriptor, DOWN, buff=0.5)
        self.play(Write(name), run_time=0.75)
        self.play(FadeIn(explains, shift=UP * 0.15), run_time=0.4)
        self.play(FadeIn(descriptor), FadeIn(exam, shift=UP * 0.15), run_time=0.55)
        self.hold(d, 3.0)
        self.wipe(emblem, lockup, descriptor, exam)

    def journey_sequence(self):
        d = self.voice("journey")
        top = Text("ONE IDEA BUILDS THE NEXT.", font_size=28, color=MUTED, weight=BOLD).to_edge(UP)
        hero = Text("KINEMATICS", font_size=61, color=GOLD, weight=HEAVY).move_to(UP * 1.65)
        self.play(FadeIn(top), run_time=0.35)
        self.play(FadeIn(hero, shift=0.3 * UP, scale=0.9), run_time=0.65)

        axes = Axes(x_range=[0, 6, 1], y_range=[-1.5, 1.5, 1],
                    x_length=10.5, y_length=2.0, tips=False,
                    axis_config={"color": MUTED, "stroke_width": 2}).move_to(DOWN * 0.25)
        curve = axes.plot(lambda x: 0.8 * np.sin(1.15 * x), x_range=[0, 6], color=CYAN, stroke_width=5)
        dot = Dot(axes.c2p(0, 0), radius=0.12, color=GOLD)
        self.play(Create(axes), run_time=0.45)
        self.play(Create(curve), MoveAlongPath(dot, curve), run_time=1.15, rate_func=linear)

        topics = ["POSITION", "VELOCITY", "ACCELERATION", "GRAPHS",
                  "RELATIVE MOTION", "PROJECTILES"]
        chips = VGroup()
        for i, word in enumerate(topics):
            color = [CYAN, WHITE, GOLD, BLUE, PURPLE, CYAN][i]
            chip = RoundedRectangle(width=3.45, height=0.55, corner_radius=0.12,
                                    stroke_color=color, fill_color=PANEL,
                                    fill_opacity=0.95, stroke_width=1.5)
            label = Text(word, font_size=19, color=color, weight=BOLD)
            chips.add(VGroup(chip, label))
        chips.arrange_in_grid(rows=2, cols=3, buff=(0.25, 0.22)).move_to(DOWN * 2.35)
        self.play(LaggedStart(*[FadeIn(c, shift=0.18 * UP) for c in chips],
                              lag_ratio=0.12), run_time=1.0)
        self.hold(d, 4.0)
        self.wipe(top, hero, axes, curve, dot, chips)

    def visual_learning(self):
        d = self.voice("method")
        title = Text("UNDERSTAND THE WHY.", font_size=39, color=WHITE, weight=HEAVY).to_edge(UP)
        subtitle = Text("NOT JUST THE FORMULA.", font_size=27, color=CYAN, weight=BOLD).next_to(title, DOWN, buff=0.12)
        self.play(FadeIn(title, shift=UP * 0.2), FadeIn(subtitle), run_time=0.55)

        panel_left = RoundedRectangle(width=5.4, height=4.0, corner_radius=0.16,
                                      color=BLUE, fill_color=PANEL, fill_opacity=0.9)
        panel_left.move_to(LEFT * 3.0 + DOWN * 0.55)
        axes = Axes(x_range=[0, 5, 1], y_range=[0, 5, 1], x_length=4.2,
                    y_length=2.7, tips=False, axis_config={"color": MUTED})
        axes.move_to(panel_left.get_center() + DOWN * 0.05)
        graph = axes.plot(lambda x: 0.16 * x * x + 0.25, x_range=[0, 4.4],
                          color=GOLD, stroke_width=5)
        panel_right = RoundedRectangle(width=5.4, height=4.0, corner_radius=0.16,
                                       color=CYAN, fill_color=PANEL, fill_opacity=0.9)
        panel_right.move_to(RIGHT * 3.0 + DOWN * 0.55)
        equation = MathTex(r"v = u + at", color=CYAN).scale(1.45)
        equation.move_to(panel_right.get_center() + UP * 0.75)
        derivation = VGroup(
            MathTex(r"a = \frac{dv}{dt}", color=WHITE),
            MathTex(r"v = u + \int a\,dt", color=WHITE),
            MathTex(r"v = u + at", color=GOLD)
        ).arrange(DOWN, buff=0.38).scale(0.8).move_to(panel_right.get_center() + DOWN * 0.65)
        self.play(Create(panel_left), Create(panel_right), run_time=0.55)
        self.play(Create(axes), Create(graph), run_time=0.9)
        self.play(Write(equation), run_time=0.55)
        self.play(LaggedStart(*[Write(x) for x in derivation], lag_ratio=0.22), run_time=0.9)
        footer = Text("CONCEPTS  •  VISUAL DERIVATIONS  •  SOLVED EXAMPLES",
                      font_size=21, color=GOLD, weight=BOLD).to_edge(DOWN)
        self.play(FadeIn(footer), run_time=0.4)
        self.hold(d, 3.5)
        self.wipe(title, subtitle, panel_left, axes, graph, panel_right, equation, derivation, footer)

    def real_pyq_reveal(self):
        d = self.voice("challenge")
        title = Text("LEARN IT.  THEN PROVE IT.", font_size=37,
                     color=WHITE, weight=HEAVY).to_edge(UP)
        self.play(FadeIn(title), run_time=0.4)

        card = RoundedRectangle(width=11.3, height=4.2, corner_radius=0.2,
                                color=CYAN, fill_color=PANEL, fill_opacity=0.98,
                                stroke_width=2.5)
        tag = Text("THE REAL EXAM CHALLENGE", font_size=22, color=GOLD, weight=BOLD)
        tag.move_to(UP * 1.25)
        question = MathTex(r"x = ut + \frac{1}{2}at^2", color=WHITE).scale(1.5)
        question.move_to(UP * 0.25)
        divider = Line(LEFT * 4.6 + DOWN * 0.55, RIGHT * 4.6 + DOWN * 0.55,
                       color="#294365", stroke_width=2)
        meta = Text("ORIGINAL JEE PAPER  •  YEAR + SESSION VERIFIED",
                    font_size=20, color=CYAN, weight=BOLD).move_to(DOWN * 1.0)
        footer = Text("ATTEMPT FIRST  →  FULL STEP-BY-STEP SOLUTION",
                      font_size=19, color=MUTED).move_to(DOWN * 1.55)
        self.play(FadeIn(card, scale=0.94), run_time=0.55)
        self.play(Write(tag), Write(question), run_time=0.9)
        self.play(Create(divider), FadeIn(meta), FadeIn(footer), run_time=0.65)
        timer = Circle(radius=0.3, color=GOLD, stroke_width=4).move_to(DOWN * 2.55)
        think = Text("YOUR TURN", font_size=19, color=GOLD, weight=BOLD).next_to(timer, RIGHT, buff=0.2)
        self.play(Create(timer), FadeIn(think), run_time=0.35)
        self.hold(d, 2.8)
        self.wipe(title, card, tag, question, divider, meta, footer, timer, think)

    def final_reveal(self):
        d = self.voice("finale")
        grid = self.grid(0.22)
        rays = VGroup(*[
            Line(ORIGIN, 7 * np.array([np.cos(a), np.sin(a), 0]),
                 color="#14294A", stroke_width=2)
            for a in np.linspace(0, TAU, 32, endpoint=False)
        ])
        self.add(grid, rays)
        first = Text("THINK CLEARLY.", font_size=51, color=WHITE, weight=HEAVY)
        second = Text("SOLVE BOLDLY.", font_size=51, color=GOLD, weight=HEAVY)
        pair = VGroup(first, second).arrange(DOWN, buff=0.16)
        self.play(FadeIn(pair, scale=0.82), run_time=0.8)
        self.play(pair.animate.scale(0.76).shift(UP * 0.75), run_time=0.5)
        nextup = Text("THE JOURNEY BEGINS WITH KINEMATICS",
                      font_size=23, color=CYAN, weight=BOLD).next_to(pair, DOWN, buff=0.45)
        handle = Text("@curiomotionexplains", font_size=27, color=WHITE, weight=BOLD).next_to(nextup, DOWN, buff=0.5)
        self.play(Write(nextup), run_time=0.6)
        self.play(FadeIn(handle, shift=UP * 0.18), run_time=0.45)
        self.play(Flash(ORIGIN, color=CYAN, flash_radius=2.0), run_time=0.45)
        self.hold(d, 2.8)
        self.wipe(grid, rays, pair, nextup, handle)
