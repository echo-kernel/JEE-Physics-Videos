from pathlib import Path
import json
from manim import *

ROOT = Path(__file__).resolve().parents[1]
AUDIO = ROOT / "media" / "narration"
DURATIONS = json.loads((AUDIO / "durations.json").read_text(encoding="utf-8"))

BG = "#070B18"
CYAN = "#36E4E0"
BLUE = "#3D78FF"
GOLD = "#FFC857"
WHITE = "#F4F7FF"
MUTED = "#9AA9C5"
RED = "#FF647C"

class SeriesIntroduction(Scene):
    def setup(self):
        self.camera.background_color = BG

    def voice(self, key):
        self.add_sound(str(AUDIO / f"{key}.mp3"))
        return DURATIONS[key]

    def hold(self, duration, visual_time=0.0):
        self.wait(max(0.15, duration - visual_time))

    def wipe(self, *items):
        self.play(*[FadeOut(x, shift=0.12*DOWN) for x in items], run_time=0.35)

    def grid(self):
        lines = VGroup()
        for x in range(-7, 8):
            lines.add(Line([x, -4, 0], [x, 4, 0], stroke_color="#16213A", stroke_width=1))
        for y in range(-4, 5):
            lines.add(Line([-7, y, 0], [7, y, 0], stroke_color="#16213A", stroke_width=1))
        return lines

    def construct(self):
        self.opening_hook()
        self.brand_reveal()
        self.kinematics_burst()
        self.learning_method()
        self.pyq_moment()
        self.final_reveal()

    def opening_hook(self):
        d = self.voice("hook")
        np.random.seed(23)
        stars = VGroup(*[
            Dot(
                [np.random.uniform(-7, 7), np.random.uniform(-4, 4), 0],
                radius=np.random.uniform(0.012, 0.035),
                color=CYAN if i % 5 == 0 else WHITE,
            )
            for i in range(95)
        ])
        grid = self.grid()
        self.add(stars, grid)

        question = Text("PHYSICS FEELS IMPOSSIBLE?", font_size=39, weight=BOLD, color=WHITE)
        question.move_to(UP*1.5)
        self.play(FadeIn(stars, lag_ratio=0.008), run_time=0.75)
        self.play(Write(question), run_time=0.85)

        orbit_a = Circle(radius=1.35, color=BLUE, stroke_width=3).move_to(ORIGIN)
        orbit_b = Ellipse(width=4.0, height=1.15, color=CYAN, stroke_width=3).rotate(24*DEGREES)
        core = Dot(ORIGIN, radius=0.13, color=GOLD)
        self.play(Create(orbit_a), Create(orbit_b), FadeIn(core, scale=2), run_time=0.9)
        formula = MathTex(r"\\vec F = m\\vec a", color=GOLD).scale(1.55).move_to(ORIGIN)
        self.play(Write(formula), run_time=0.75)
        self.play(Indicate(formula, color=CYAN, scale_factor=1.12), run_time=0.55)

        arrow = Arrow(LEFT*3.0+DOWN*1.25, RIGHT*2.7+DOWN*1.25, color=CYAN, stroke_width=8, buff=0)
        dot = Dot(LEFT*3.0+DOWN*1.25, radius=0.14, color=GOLD)
        self.play(GrowArrow(arrow), run_time=0.5)
        self.play(MoveAlongPath(dot, Line(LEFT*3.0+DOWN*1.25, RIGHT*2.6+DOWN*1.25)), run_time=0.95, rate_func=linear)
        reveal = Text("SEE IT. UNDERSTAND IT. SOLVE IT.", font_size=29, color=CYAN, weight=BOLD).move_to(DOWN*2.25)
        self.play(FadeIn(reveal, shift=UP*0.2), Flash(dot, color=GOLD, flash_radius=0.5), run_time=0.65)
        self.hold(d, 5.0)
        self.wipe(question, formula, arrow, dot, reveal, orbit_a, orbit_b, core, grid, stars)

    def brand_reveal(self):
        d = self.voice("brand")
        ring1 = Circle(radius=1.45, color=CYAN, stroke_width=5)
        ring2 = Ellipse(width=4.4, height=1.2, color=GOLD, stroke_width=4).rotate(22*DEGREES)
        cm = Text("CM", font_size=92, weight=BOLD, color=WHITE)
        emblem = VGroup(ring1, ring2, cm)
        title = Text("CURIOMOTION", font_size=49, weight=BOLD, color=WHITE)
        subtitle = Text("EXPLAINS", font_size=29, weight=BOLD, color=CYAN, t2c={"EXPLAINS":CYAN})
        lockup = VGroup(title, subtitle).arrange(DOWN, buff=0.08)
        self.play(Create(ring1), Create(ring2), run_time=1.0)
        self.play(FadeIn(cm, scale=1.5), run_time=0.55)
        self.play(emblem.animate.scale(0.62).shift(UP*1.0), run_time=0.55)
        self.play(Write(lockup), run_time=1.1)
        strap = Text("JEE MAIN  •  JEE ADVANCED", font_size=24, color=GOLD, weight=BOLD).next_to(lockup, DOWN, buff=0.35)
        self.play(FadeIn(strap, shift=UP*0.15), run_time=0.45)
        self.hold(d, 3.7)
        self.wipe(emblem, lockup, strap)

    def kinematics_burst(self):
        d = self.voice("journey")
        title = Text("THE JOURNEY STARTS HERE", font_size=34, color=WHITE, weight=BOLD).to_edge(UP)
        hero = Text("KINEMATICS", font_size=58, color=GOLD, weight=BOLD)
        hero.move_to(UP*1.65)
        self.play(FadeIn(title), run_time=0.4)
        self.play(Write(hero), run_time=0.7)
        path = ParametricFunction(lambda t: np.array([t-3.2, 0.35*np.sin(1.25*t), 0]), t_range=[0,6.4], color=CYAN, stroke_width=5)
        particle = Dot(path.get_start(), color=GOLD, radius=0.13)
        self.play(Create(path), run_time=0.8)
        self.play(MoveAlongPath(particle, path), run_time=1.1, rate_func=linear)
        labels = VGroup(
            Text("POSITION", font_size=23, color=CYAN),
            Text("VELOCITY", font_size=23, color=WHITE),
            Text("ACCELERATION", font_size=23, color=GOLD),
            Text("GRAPHS", font_size=23, color=WHITE),
            Text("PROJECTILES", font_size=23, color=CYAN),
            Text("RELATIVE MOTION", font_size=23, color=GOLD)
        ).arrange_in_grid(rows=2, cols=3, buff=(0.55,0.5)).move_to(DOWN*1.55)
        for label in labels:
            self.play(FadeIn(label, shift=UP*0.12), run_time=0.18)
        self.hold(d, 4.2)
        self.wipe(title, hero, path, particle, labels)

    def learning_method(self):
        d = self.voice("method")
        title = Text("NOT JUST NOTES. REAL UNDERSTANDING.", font_size=31, color=CYAN, weight=BOLD).to_edge(UP)
        self.play(FadeIn(title), run_time=0.4)
        graph_axes = Axes(x_range=[0,5,1], y_range=[0,5,1], x_length=4.7, y_length=2.7, tips=False, axis_config={"color":MUTED})
        graph = graph_axes.plot(lambda x: 0.35*x*x, x_range=[0,3.4], color=GOLD, stroke_width=5)
        graph_label = Text("BUILD THE GRAPH", font_size=23, color=WHITE).next_to(graph_axes, DOWN, buff=0.25)
        derivation = MathTex(r"v = u + at", color=CYAN).scale(1.25).move_to(RIGHT*3.4+UP*0.7)
        steps = VGroup(
            Text("Concept", font_size=24, color=WHITE),
            Text("Derivation", font_size=24, color=GOLD),
            Text("Visualisation", font_size=24, color=CYAN),
            Text("JEE-level problems", font_size=24, color=WHITE)
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.22).next_to(derivation, DOWN, buff=0.5)
        self.play(Create(graph_axes), Create(graph), FadeIn(graph_label), run_time=1.0)
        self.play(Write(derivation), run_time=0.65)
        self.play(LaggedStart(*[FadeIn(s, shift=RIGHT*0.15) for s in steps], lag_ratio=0.18), run_time=1.0)
        badge = Text("10–15 MIN FOCUSED TOPIC LESSONS", font_size=23, color=GOLD, weight=BOLD).to_edge(DOWN)
        self.play(FadeIn(badge), run_time=0.4)
        self.hold(d, 3.8)
        self.wipe(title, graph_axes, graph, graph_label, derivation, steps, badge)

    def pyq_moment(self):
        d = self.voice("challenge")
        title = Text("THEN FACE THE REAL EXAM.", font_size=36, color=WHITE, weight=BOLD).to_edge(UP)
        card = RoundedRectangle(width=10.8, height=3.7, corner_radius=0.18, color=CYAN, stroke_width=3)
        label = Text("JEE MAIN  •  PREVIOUS YEAR QUESTION", font_size=25, color=GOLD, weight=BOLD).move_to(UP*0.95)
        q = MathTex(r"x = ut + \frac{1}{2}at^2", color=WHITE).scale(1.3).move_to(ORIGIN)
        footer = Text("ORIGINAL PAPER  •  VERIFIED SESSION  •  FULL SOLUTION", font_size=19, color=CYAN).move_to(DOWN*1.05)
        group = VGroup(card, label, q, footer)
        self.play(FadeIn(title), Create(card), run_time=0.75)
        self.play(Write(label), Write(q), FadeIn(footer), run_time=1.2)
        timer = Circle(radius=0.38, color=GOLD, stroke_width=4).move_to(DOWN*2.45)
        timer_text = Text("THINK", font_size=18, color=GOLD, weight=BOLD).next_to(timer, RIGHT, buff=0.25)
        self.play(Create(timer), FadeIn(timer_text), run_time=0.4)
        self.hold(d, 2.8)
        self.wipe(title, group, timer, timer_text)

    def final_reveal(self):
        d = self.voice("finale")
        rays = VGroup()
        for angle in np.linspace(0, TAU, 24, endpoint=False):
            rays.add(Line(ORIGIN, 6.5*np.array([np.cos(angle),np.sin(angle),0]), color="#17304D", stroke_width=2))
        self.add(rays)
        main = Text("THINK CLEARLY.", font_size=49, color=WHITE, weight=BOLD)
        second = Text("SOLVE BOLDLY.", font_size=49, color=GOLD, weight=BOLD)
        pair = VGroup(main, second).arrange(DOWN, buff=0.18)
        self.play(FadeIn(pair, scale=0.85), run_time=0.9)
        self.play(pair.animate.scale(0.72).shift(UP*1.0), run_time=0.55)
        nextup = Text("NEXT UP  /  KINEMATICS", font_size=27, color=CYAN, weight=BOLD).next_to(pair, DOWN, buff=0.45)
        handle = Text("@curiomotionexplains", font_size=30, color=WHITE, weight=BOLD).next_to(nextup, DOWN, buff=0.55)
        self.play(Write(nextup), run_time=0.55)
        self.play(FadeIn(handle, shift=UP*0.15), run_time=0.55)
        self.hold(d, 2.6)
        self.wipe(rays, pair, nextup, handle)
