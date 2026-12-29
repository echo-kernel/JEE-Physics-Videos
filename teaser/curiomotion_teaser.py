from manim import *
import numpy as np

config.pixel_width = 1280
config.pixel_height = 720
config.frame_rate = 30
config.background_color = "#050816"

BG = "#050816"
CYAN = "#42F5E8"
BLUE = "#397BFF"
GOLD = "#FFC857"
WHITE = "#F4F7FF"
MUTED = "#9AA9C5"
PURPLE = "#9B7BFF"

class CurioMotionTeaser(Scene):
    """30-second cinematic channel teaser; motion graphics, not a full 3D render."""

    def construct(self):
        self.camera.background_color = BG
        self.opening()
        self.motion_sequence()
        self.visual_learning()
        self.brand_end()

    def grid(self, opacity=0.28):
        lines = VGroup()
        for x in np.arange(-7, 7.1, 0.7):
            lines.add(Line([x, -4, 0], [x, 4, 0], color="#1B2B4A", stroke_width=0.7))
        for y in np.arange(-4, 4.1, 0.7):
            lines.add(Line([-7, y, 0], [7, y, 0], color="#1B2B4A", stroke_width=0.7))
        return lines.set_opacity(opacity)

    def opening(self):
        grid = self.grid()
        self.add(grid)
        particles = VGroup(*[
            Dot([np.random.uniform(-6.5, 6.5), np.random.uniform(-3.5, 3.5), 0],
                radius=0.025, color=CYAN if i % 4 == 0 else WHITE)
            for i in range(70)
        ])
        self.play(FadeIn(particles, lag_ratio=0.008), run_time=1.0)
        a = Text("WHAT IF PHYSICS", font_size=58, weight=HEAVY, color=WHITE)
        b = Text("FINALLY MADE SENSE?", font_size=58, weight=HEAVY, color=CYAN)
        title = VGroup(a, b).arrange(DOWN, buff=0.16)
        self.play(FadeIn(title, shift=0.35*UP, scale=0.92), run_time=1.0)
        self.wait(1.0)
        self.play(FadeOut(title), FadeOut(particles), run_time=0.55)

    def motion_sequence(self):
        heading = Text("DON'T JUST MEMORISE MOTION.", font_size=34,
                       color=WHITE, weight=BOLD).to_edge(UP, buff=0.55)
        self.play(FadeIn(heading), run_time=0.45)
        track = Line(LEFT*5.4, RIGHT*5.4, color=MUTED, stroke_width=3).shift(DOWN*0.5)
        ball = Dot(LEFT*5.0+DOWN*0.5, radius=0.22, color=GOLD)
        trail = TracedPath(ball.get_center, stroke_color=CYAN, stroke_width=5)
        self.add(track, trail, ball)
        self.play(ball.animate.move_to(RIGHT*4.8+DOWN*0.5), run_time=2.1, rate_func=linear)
        arrow = Arrow(LEFT*1.4+UP*0.6, RIGHT*2.2+UP*0.6,
                      color=CYAN, stroke_width=7, buff=0)
        velocity = MathTex(r"\vec v", color=GOLD).scale(1.2).next_to(arrow, UP, buff=0.15)
        equation = MathTex(r"\vec F = m\vec a", color=WHITE).scale(1.25).move_to(DOWN*2.0)
        self.play(GrowArrow(arrow), FadeIn(velocity), Write(equation), run_time=0.9)
        self.wait(0.65)
        self.play(*[FadeOut(x) for x in [heading, track, trail, ball, arrow, velocity, equation]], run_time=0.45)

    def visual_learning(self):
        title = Text("SEE THE IDEA.  FOLLOW THE LOGIC.", font_size=35,
                     color=WHITE, weight=BOLD).to_edge(UP, buff=0.55)
        self.play(FadeIn(title), run_time=0.4)
        axes = Axes(x_range=[0, 6, 1], y_range=[-1.5, 1.5, 1],
                    x_length=8.5, y_length=3.0, tips=False,
                    axis_config={"color": MUTED, "stroke_width": 2}).shift(DOWN*0.35)
        curve = axes.plot(lambda x: 0.9*np.sin(1.15*x), x_range=[0, 6], color=CYAN, stroke_width=6)
        dot = Dot(axes.c2p(0, 0), color=GOLD, radius=0.12)
        self.play(Create(axes), run_time=0.55)
        self.play(Create(curve), MoveAlongPath(dot, curve), run_time=1.8, rate_func=linear)
        tags = VGroup(
            Text("CONCEPTS", font_size=25, color=CYAN, weight=BOLD),
            Text("VISUAL DERIVATIONS", font_size=25, color=GOLD, weight=BOLD),
            Text("REAL JEE QUESTIONS", font_size=25, color=WHITE, weight=BOLD)
        ).arrange(RIGHT, buff=0.55).to_edge(DOWN, buff=0.55)
        self.play(FadeIn(tags, shift=0.2*UP), run_time=0.65)
        self.wait(0.7)
        self.play(*[FadeOut(x) for x in [title, axes, curve, dot, tags]], run_time=0.5)

    def brand_end(self):
        halo = Circle(radius=1.0, color=CYAN, stroke_width=3)
        orbit1 = Ellipse(width=4.0, height=1.1, color=BLUE, stroke_width=4).rotate(25*DEGREES)
        orbit2 = Ellipse(width=3.7, height=0.75, color=GOLD, stroke_width=2).rotate(-28*DEGREES)
        core = Text("CM", font_size=76, weight=HEAVY, color=WHITE)
        emblem = VGroup(halo, orbit1, orbit2, core)
        self.play(Create(halo), Create(orbit1), Create(orbit2), FadeIn(core, scale=1.5), run_time=1.2)
        name = Text("CURIOMOTION", font_size=54, weight=HEAVY, color=WHITE)
        explains = Text("EXPLAINS", font_size=34, weight=BOLD, color=CYAN)
        lockup = VGroup(name, explains).arrange(DOWN, buff=0.04).next_to(emblem, DOWN, buff=0.35)
        self.play(emblem.animate.scale(0.72).shift(UP*0.65), Write(name), FadeIn(explains), run_time=1.0)
        line = Text("JEE MAIN  •  JEE ADVANCED  •  SCIENCE", font_size=22,
                    color=GOLD, weight=BOLD).next_to(lockup, DOWN, buff=0.42)
        handle = Text("@curiomotionexplains", font_size=23, color=MUTED).next_to(line, DOWN, buff=0.25)
        self.play(FadeIn(line), FadeIn(handle), run_time=0.6)
        self.wait(2.0)
