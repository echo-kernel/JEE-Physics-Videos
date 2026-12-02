from pathlib import Path
import json
from manim import *

ROOT = Path(__file__).resolve().parents[1]
AUDIO = ROOT / "media" / "narration"
DURATIONS = json.loads((AUDIO / "durations.json").read_text(encoding="utf-8"))

NAVY = "#0B1020"
CYAN = "#54D6D0"
GOLD = "#FFC857"
WHITE = "#F4F7FB"
MUTED = "#AAB6CC"

class SeriesIntroduction(Scene):
    def setup(self):
        self.camera.background_color = NAVY

    def voice(self, key):
        self.add_sound(str(AUDIO / f"{key}.mp3"))
        return DURATIONS[key]

    def clear_items(self, *items):
        self.play(*[FadeOut(item) for item in items], run_time=0.45)

    def brand_mark(self):
        c = Text("C", font_size=100, weight=BOLD, color=CYAN)
        m = Text("M", font_size=78, weight=BOLD, color=WHITE).next_to(c, RIGHT, buff=-0.08)
        orbit = Ellipse(width=4.3, height=1.65, color=GOLD, stroke_width=5).rotate(-18*DEGREES)
        dot = Dot(orbit.point_from_proportion(0.16), color=GOLD, radius=0.09)
        return VGroup(orbit, c, m, dot).move_to(UP*0.45)

    def construct(self):
        self.welcome()
        self.course_map()
        self.method()
        self.pyq()
        self.closing()

    def welcome(self):
        d = self.voice("welcome")
        logo = self.brand_mark()
        name = Text("CurioMotion Explains", font_size=39, color=WHITE, weight=BOLD)
        tagline = Text("JEE Main  •  JEE Advanced", font_size=25, color=GOLD)
        group = VGroup(logo, name, tagline).arrange(DOWN, buff=0.35)
        self.play(Create(logo[0]), FadeIn(logo[1:]), run_time=1.8)
        self.play(Write(name), FadeIn(tagline), run_time=1.4)
        self.wait(max(0.2, d-3.2))
        self.clear_items(group)

    def course_map(self):
        d = self.voice("course")
        title = Text("THE COMPLETE JEE PHYSICS JOURNEY", font_size=31, color=CYAN, weight=BOLD).to_edge(UP)
        start = Text("STARTING WITH", font_size=23, color=MUTED)
        kin = Text("KINEMATICS", font_size=54, color=GOLD, weight=BOLD)
        topics = VGroup(*[
            Text(t, font_size=25, color=WHITE)
            for t in ["Motion & velocity", "Graphs & equations", "Motion under gravity", "Relative & projectile motion"]
        ]).arrange(DOWN, buff=0.22)
        group = VGroup(start, kin, topics).arrange(DOWN, buff=0.32).move_to(DOWN*0.2)
        self.play(FadeIn(title), run_time=0.5)
        self.play(FadeIn(start), Write(kin), run_time=1.5)
        self.play(LaggedStart(*[FadeIn(t, shift=RIGHT*0.15) for t in topics], lag_ratio=0.18), run_time=2)
        self.wait(max(0.2,d-4.2))
        self.clear_items(title,group)

    def method(self):
        d = self.voice("method")
        title = Text("HOW EACH LESSON WORKS", font_size=35, color=CYAN, weight=BOLD).to_edge(UP)
        cards = VGroup(
            Text("Understand the concept", font_size=26, color=WHITE),
            MathTex(r"\text{Derive} \;\longrightarrow\; \text{Visualise}", color=GOLD),
            Text("Solve step by step", font_size=26, color=WHITE),
            Text("Main + Advanced depth", font_size=26, color=CYAN)
        ).arrange(DOWN, buff=0.55).move_to(DOWN*0.1)
        self.play(FadeIn(title), run_time=0.5)
        self.play(LaggedStart(*[FadeIn(x, shift=UP*0.12) for x in cards], lag_ratio=0.22), run_time=2.2)
        self.wait(max(0.2,d-3.0))
        self.clear_items(title,cards)

    def pyq(self):
        d = self.voice("pyq")
        title = Text("LEARN IT. THEN SOLVE IT.", font_size=36, color=CYAN, weight=BOLD).to_edge(UP)
        tag = Text("ACTUAL JEE MAIN PYQs", font_size=34, color=GOLD, weight=BOLD)
        steps = VGroup(
            Text("Original paper + year/session", font_size=25, color=WHITE),
            Text("Your thinking time", font_size=25, color=WHITE),
            Text("Full step-by-step solution", font_size=25, color=WHITE)
        ).arrange(DOWN, buff=0.35)
        group=VGroup(tag,steps).arrange(DOWN,buff=0.55).move_to(DOWN*0.1)
        self.play(FadeIn(title),Write(tag),run_time=1.2)
        self.play(LaggedStart(*[FadeIn(x) for x in steps],lag_ratio=0.2),run_time=1.5)
        self.wait(max(0.2,d-3.0))
        self.clear_items(title,group)

    def closing(self):
        d = self.voice("closing")
        title = Text("YOUR JEE PHYSICS JOURNEY STARTS HERE", font_size=31, color=WHITE, weight=BOLD)
        chapter = Text("NEXT: KINEMATICS", font_size=40, color=GOLD, weight=BOLD)
        handle = Text("@curiomotionexplains", font_size=31, color=CYAN, weight=BOLD)
        sub = Text("Subscribe • Learn with clarity • Practise with purpose", font_size=20, color=MUTED)
        group=VGroup(title,chapter,handle,sub).arrange(DOWN,buff=0.5).move_to(ORIGIN)
        self.play(Write(title),run_time=1.2)
        self.play(FadeIn(chapter,shift=UP*0.15),run_time=0.8)
        self.play(Write(handle),FadeIn(sub),run_time=1.2)
        self.wait(max(0.2,d-3.5))
        self.clear_items(group)
