from manim import *
import numpy as np

config.pixel_width = 1280
config.pixel_height = 720
config.frame_rate = 30

BG = "#03050D"
CYAN = "#42F5E8"
BLUE = "#397BFF"
GOLD = "#FFC857"
WHITE = "#F4F7FF"
RED = "#FF4B35"

SHOTS = {
    "Teaser01Hook_P01": ("WHAT IF", "PHYSICS HIT DIFFERENT", "hook"),
    "Teaser01Hook_P02": ("THE UNIVERSE", "RUNS ON RULES", "grid"),
    "Teaser01Hook_P03": ("EVERY MOVE", "HAS A REASON", "motion"),
    "Teaser01Hook_P04": ("EVERY FORCE", "LEAVES A MARK", "force"),
    "Teaser01Hook_P05": ("READY?", "SEE IT IN MOTION", "spark"),
    "Teaser02Motion_P01": ("POSITION", "IGNITES MOTION", "motion"),
    "Teaser02Motion_P02": ("VELOCITY", "PICKS UP SPEED", "velocity"),
    "Teaser02Motion_P03": ("ACCELERATION", "CHANGES EVERYTHING", "acceleration"),
    "Teaser02Motion_P04": ("FORCE", "DRIVES THE ACTION", "force"),
    "Teaser02Motion_P05": ("F = ma", "THE LAW OF MOTION", "equation"),
    "Teaser03Visual_P01": ("SEE THE GRAPH", "COME ALIVE", "graph"),
    "Teaser03Visual_P02": ("TRACK THE SLOPE", "FEEL THE CHANGE", "slope"),
    "Teaser03Visual_P03": ("FOLLOW THE CURVE", "UNLOCK THE PATTERN", "curve"),
    "Teaser03Visual_P04": ("BUILD THE IDEA", "PIECE BY PIECE", "steps"),
    "Teaser03Visual_P05": ("THEN TAKE ON", "JEE LEVEL PROBLEMS", "questions"),
    "Teaser04Brand_P01": ("BIG IDEAS", "CINEMATICALLY EXPLAINED", "brand"),
    "Teaser04Brand_P02": ("NO MORE ROTE", "UNDERSTAND THE WHY", "equation"),
    "Teaser04Brand_P03": ("JEE MAIN", "JEE ADVANCED", "exam"),
    "Teaser04Brand_P04": ("CURIOMOTION", "EXPLAINS", "logo"),
    "Teaser04Brand_P05": ("THINK BIG.", "LEARN DIFFERENT.", "final"),
}


class TeaserShot(Scene):
    shot_name = None

    def construct(self):
        self.camera.background_color = BG
        top, bottom, kind = SHOTS[self.shot_name]

        # Cinematic deep-space streaks and drifting embers.
        streaks = VGroup()
        for i in range(34):
            y = np.random.uniform(-3.8, 3.8)
            x = np.random.uniform(-7.2, 7.2)
            length = np.random.uniform(0.35, 2.1)
            streaks.add(Line([x, y, 0], [x + length, y, 0],
                             stroke_width=np.random.uniform(0.6, 2.2),
                             color=CYAN if i % 3 else BLUE).set_opacity(
                                 np.random.uniform(0.12, 0.42)))
        embers = VGroup(*[
            Dot([np.random.uniform(-6.5, 6.5), np.random.uniform(-3.5, 3.5), 0],
                radius=np.random.uniform(0.018, 0.045),
                color=GOLD if i % 2 else RED).set_opacity(0.75)
            for i in range(42)
        ])
        self.add(streaks, embers)

        # Build thick, outlined lettering; avoid plain fade-in title cards.
        headline = Text(top, font_size=76, weight=HEAVY, color=WHITE,
                        stroke_width=2.4, stroke_color=BLUE)
        if headline.width > 11.2:
            headline.scale_to_fit_width(11.2)
        sub = Text(bottom, font_size=38, weight=HEAVY, color=GOLD,
                   stroke_width=1.1, stroke_color=RED)
        if sub.width > 11.0:
            sub.scale_to_fit_width(11.0)
        title = VGroup(headline, sub).arrange(DOWN, buff=0.28).move_to(UP * 0.9)
        target_head = headline.get_center().copy()
        target_sub = sub.get_center().copy()
        headline.scale(0.18).move_to(LEFT * 8 + UP * 1.1).rotate(-6 * DEGREES)
        sub.scale(0.35).move_to(RIGHT * 8 + DOWN * 2.2).rotate(4 * DEGREES)

        # Fast kinetic impact: title shoots in, flash punches the frame,
        # then a second line slams upward with sparks bursting outward.
        flash = Rectangle(width=14.5, height=8.5, stroke_width=0,
                          fill_color=WHITE, fill_opacity=0).set_z_index(20)
        impact = Circle(radius=0.12, color=GOLD, stroke_width=10).move_to(ORIGIN)
        rays = VGroup(*[
            Line(ORIGIN, 0.8 * np.array([np.cos(a), np.sin(a), 0]),
                 color=GOLD if i % 2 else CYAN, stroke_width=4)
            for i, a in enumerate(np.linspace(0, TAU, 24, endpoint=False))
        ])
        visual = self.make_visual(kind)

        self.play(
            headline.animate.scale(1 / 0.18).rotate(6 * DEGREES).move_to(target_head),
            FadeIn(visual, scale=0.35),
            run_time=0.42,
            rate_func=rate_functions.ease_out_expo,
        )
        self.play(
            flash.animate.set_fill(WHITE, opacity=0.72),
            FadeIn(impact), Create(rays),
            run_time=0.07,
        )
        self.play(
            flash.animate.set_fill(WHITE, opacity=0),
            FadeOut(impact), FadeOut(rays),
            sub.animate.scale(1 / 0.35).rotate(-4 * DEGREES).move_to(target_sub),
            run_time=0.24,
            rate_func=rate_functions.ease_out_cubic,
        )
        self.play(
            headline.animate.move_to(target_head),
            sub.animate.move_to(target_sub),
            run_time=0.12,
        )
        self.wait(0.34)
        self.play(
            *[streak.animate.shift(RIGHT * 1.8).set_opacity(0)
              for streak in streaks],
            FadeOut(title, shift=UP * 0.45),
            FadeOut(visual, scale=1.25),
            run_time=0.28,
            rate_func=rate_functions.ease_in_expo,
        )
        self.wait(0.03)

    def make_visual(self, kind):
        if kind in ("motion", "velocity", "acceleration"):
            track = Line(LEFT * 4.8 + DOWN * 1.65, RIGHT * 4.8 + DOWN * 1.65,
                         color=BLUE, stroke_width=5)
            ball = Dot(LEFT * 3.8 + DOWN * 1.65, radius=0.23, color=GOLD)
            arrow = Arrow(LEFT * 1.5 + DOWN * 0.25, RIGHT * 2.7 + DOWN * 0.25,
                          color=CYAN, buff=0, stroke_width=8)
            return VGroup(track, ball, arrow).set_z_index(3)
        if kind in ("force", "equation"):
            # Text avoids a LaTeX runtime dependency for this simple formula.
            eq = Text("F = ma", font_size=72, weight=HEAVY, color=GOLD,
                      stroke_width=2, stroke_color=RED)
            arr = Arrow(LEFT * 2.4 + DOWN * 1.55, RIGHT * 2.4 + DOWN * 1.55,
                        color=CYAN, buff=0, stroke_width=9)
            return VGroup(eq, arr).arrange(DOWN, buff=0.38).set_z_index(3)
        if kind in ("graph", "slope", "curve"):
            axes = Axes(x_range=[0, 6, 1], y_range=[-1.4, 1.4, 1],
                        x_length=7, y_length=2.4, tips=False,
                        axis_config={"color": WHITE, "stroke_width": 3}).shift(DOWN * 1.5)
            curve = axes.plot(lambda x: 0.85 * np.sin(1.15 * x),
                              x_range=[0, 6], color=CYAN, stroke_width=8)
            dot = Dot(axes.c2p(0, 0), color=GOLD, radius=0.14)
            return VGroup(axes, curve, dot).set_z_index(3)
        if kind in ("grid", "hook", "spark", "steps", "questions", "exam"):
            if kind == "steps":
                cards = VGroup(*[
                    Square(side_length=0.72, color=c, stroke_width=5).shift(
                        RIGHT * (i - 2) * 1.45 + DOWN * 1.55)
                    for i, c in enumerate([CYAN, BLUE, GOLD, CYAN, RED])
                ])
                return cards.set_z_index(3)
            sparks = VGroup(*[
                Star(n=4, outer_radius=0.16, inner_radius=0.045,
                     color=GOLD if i % 2 else CYAN).move_to(
                         [x, y, 0])
                for i, (x, y) in enumerate(zip(
                    np.linspace(-4, 4, 17), np.sin(np.linspace(0, TAU, 17)) * 1.2 - 1.6))
            ])
            return sparks.set_z_index(3)
        if kind in ("brand", "logo", "final"):
            ring = Circle(radius=1.0, color=CYAN, stroke_width=8)
            orbit = Ellipse(width=3.8, height=0.85, color=BLUE, stroke_width=6).rotate(25 * DEGREES)
            core = Text("CM", font_size=68, weight=HEAVY, color=WHITE,
                        stroke_width=2, stroke_color=GOLD)
            return VGroup(ring, orbit, core).shift(DOWN * 1.55).set_z_index(3)
        return Circle(radius=1, color=GOLD, stroke_width=7).shift(DOWN * 1.5)


# Every shot remains independently renderable: 5 workers per chapter, 20 total.
for _name in SHOTS:
    globals()[_name] = type(_name, (TeaserShot,), {"shot_name": _name})
