from manim import *
import numpy as np

config.pixel_width = 1280
config.pixel_height = 720
config.frame_rate = 30
BG = "#050816"
CYAN = "#42F5E8"
BLUE = "#397BFF"
GOLD = "#FFC857"
WHITE = "#F4F7FF"
MUTED = "#9AA9C5"

SHOTS = {
    "Teaser01Hook_P01": ("WHAT IF", "PHYSICS FINALLY MADE SENSE?", "hook"),
    "Teaser01Hook_P02": ("THE WORLD", "IS FULL OF PATTERNS", "grid"),
    "Teaser01Hook_P03": ("EVERY MOTION", "TELLS A STORY", "motion"),
    "Teaser01Hook_P04": ("EVERY FORCE", "HAS A REASON", "force"),
    "Teaser01Hook_P05": ("LET'S MAKE", "IT CLICK.", "spark"),
    "Teaser02Motion_P01": ("POSITION", "BECOMES MOTION", "motion"),
    "Teaser02Motion_P02": ("VELOCITY", "DESCRIBES CHANGE", "velocity"),
    "Teaser02Motion_P03": ("ACCELERATION", "CHANGES THE GAME", "acceleration"),
    "Teaser02Motion_P04": ("FORCE", "CONNECTS IT ALL", "force"),
    "Teaser02Motion_P05": ("F = ma", "SEE THE CONNECTION", "equation"),
    "Teaser03Visual_P01": ("DON'T JUST READ", "THE GRAPH", "graph"),
    "Teaser03Visual_P02": ("WATCH THE", "SLOPE CHANGE", "slope"),
    "Teaser03Visual_P03": ("FOLLOW THE", "CURVE", "curve"),
    "Teaser03Visual_P04": ("BUILD THE IDEA", "STEP BY STEP", "steps"),
    "Teaser03Visual_P05": ("THEN SOLVE", "REAL JEE QUESTIONS", "questions"),
    "Teaser04Brand_P01": ("CONCEPTS", "MADE VISUAL", "brand"),
    "Teaser04Brand_P02": ("DERIVATIONS", "MADE CLEAR", "equation"),
    "Teaser04Brand_P03": ("JEE MAIN", "JEE ADVANCED", "exam"),
    "Teaser04Brand_P04": ("CURIOMOTION", "EXPLAINS", "logo"),
    "Teaser04Brand_P05": ("LEARN THE WHY.", "MASTER THE HOW.", "final"),
}

class TeaserShot(Scene):
    shot_name = None
    def construct(self):
        self.camera.background_color = BG
        top, bottom, kind = SHOTS[self.shot_name]
        grid = VGroup(
            *[Line([x,-4,0],[x,4,0], color="#1B2B4A", stroke_width=.6) for x in np.arange(-7,7.1,.8)],
            *[Line([-7,y,0],[7,y,0], color="#1B2B4A", stroke_width=.6) for y in np.arange(-4,4.1,.8)]
        ).set_opacity(.22)
        self.add(grid)
        headline = Text(top, font_size=48, weight=HEAVY, color=WHITE)
        sub = Text(bottom, font_size=32, weight=BOLD, color=CYAN)
        lock = VGroup(headline, sub).arrange(DOWN, buff=.22).move_to(UP*1.05)
        visual = self.make_visual(kind)
        self.play(FadeIn(lock, shift=.18*UP), FadeIn(visual, scale=.9), run_time=.48)
        self.wait(.55)
        self.play(FadeOut(lock), FadeOut(visual), run_time=.32)
        self.wait(.15)

    def make_visual(self, kind):
        if kind in ("motion", "velocity", "acceleration"):
            track = Line(LEFT*4.6+DOWN*1.5, RIGHT*4.6+DOWN*1.5, color=MUTED, stroke_width=3)
            ball = Dot(LEFT*3.8+DOWN*1.5, radius=.2, color=GOLD)
            arrow = Arrow(LEFT*1.2+DOWN*.35, RIGHT*2.2+DOWN*.35, color=CYAN, buff=0, stroke_width=6)
            return VGroup(track, ball, arrow)
        if kind in ("force", "equation"):
            eq = MathTex(r"\\vec F = m\\vec a", color=GOLD).scale(1.55)
            arr = Arrow(LEFT*2+DOWN*1.45, RIGHT*2+DOWN*1.45, color=CYAN, buff=0, stroke_width=7)
            return VGroup(eq, arr).arrange(DOWN, buff=.4)
        if kind in ("graph", "slope", "curve"):
            axes = Axes(x_range=[0,6,1], y_range=[-1.4,1.4,1], x_length=7, y_length=2.4, tips=False,
                        axis_config={"color":MUTED, "stroke_width":2}).shift(DOWN*1.35)
            curve = axes.plot(lambda x: .85*np.sin(1.15*x), x_range=[0,6], color=CYAN, stroke_width=6)
            dot = Dot(axes.c2p(0,0), color=GOLD, radius=.11)
            return VGroup(axes, curve, dot)
        if kind in ("grid", "hook", "spark", "steps", "questions", "exam"):
            dots = VGroup(*[Dot([x,y,0], radius=.055, color=CYAN if (i+j)%2==0 else GOLD)
                            for i,x in enumerate(np.linspace(-3.8,3.8,9))
                            for j,y in enumerate(np.linspace(-1.45,-2.45,3))])
            if kind == "steps":
                cards = VGroup(*[Square(side_length=.62, color=c).shift(RIGHT*(i-2)*1.35+DOWN*1.5)
                                 for i,c in enumerate([CYAN,BLUE,GOLD,CYAN,BLUE])])
                return cards
            return dots
        if kind in ("brand", "logo", "final"):
            ring = Circle(radius=1.0, color=CYAN, stroke_width=5)
            orbit = Ellipse(width=3.6, height=.8, color=BLUE, stroke_width=4).rotate(25*DEGREES)
            core = Text("CM", font_size=58, weight=HEAVY, color=WHITE)
            return VGroup(ring, orbit, core).shift(DOWN*1.5)
        return Circle(radius=1, color=GOLD, stroke_width=5).shift(DOWN*1.5)

# Each shot is a separate Manim scene so five runners can render each chapter independently.
for _name in SHOTS:
    globals()[_name] = type(_name, (TeaserShot,), {"shot_name": _name})
