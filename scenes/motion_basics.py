from pathlib import Path
import json
from manim import *

ROOT = Path(__file__).resolve().parents[1]
AUDIO = ROOT / "media" / "narration"
DURATIONS = json.loads((AUDIO / "durations.json").read_text(encoding="utf-8"))

BG = "#0B1020"
CYAN = "#54D6D0"
GOLD = "#FFC857"
WHITE = "#F4F7FB"
MUTED = "#AAB6CC"

class MotionBasicsLesson(Scene):
    def setup(self):
        self.camera.background_color = BG

    def voice(self, key):
        self.add_sound(str(AUDIO / f"{key}.mp3"))
        return DURATIONS[key]

    def heading(self, label):
        h = Text(label, font_size=32, color=CYAN, weight=BOLD).to_edge(UP, buff=0.35)
        self.play(FadeIn(h, shift=DOWN * 0.15), run_time=0.5)
        return h

    def clear(self, *items):
        self.play(*[FadeOut(x) for x in items], run_time=0.45)

    def construct(self):
        self.intro()
        self.position()
        self.distance_displacement()
        self.velocity()
        self.acceleration()
        self.example()
        self.practice()
        self.recap()

    def intro(self):
        d = self.voice("intro")
        title = Text("MOTION: THE FOUR BASICS", font_size=39, color=CYAN, weight=BOLD)
        sub = Text("JEE Physics • Lesson 0.1", font_size=25, color=WHITE)
        words = VGroup(*[Text(t, font_size=26, color=c) for t,c in [
            ("Position", CYAN), ("Displacement", GOLD), ("Velocity", CYAN), ("Acceleration", GOLD)
        ]]).arrange(DOWN, buff=0.22)
        group = VGroup(title, sub, words).arrange(DOWN, buff=0.4)
        self.play(Write(title), run_time=1.5)
        self.play(FadeIn(sub), LaggedStart(*[Write(x) for x in words], lag_ratio=0.2), run_time=2.5)
        self.wait(max(0.1, d - 4.5))
        self.clear(group)

    def position(self):
        d = self.voice("position")
        h = self.heading("1. POSITION")
        line = NumberLine(x_range=[-5,5,1], length=9, include_numbers=True, color=MUTED)
        line.shift(DOWN*0.35)
        origin = Dot(line.n2p(0), color=GOLD, radius=0.09)
        car = Dot(line.n2p(5), color=CYAN, radius=0.11)
        person = Dot(line.n2p(-3), color=GOLD, radius=0.11)
        labels = VGroup(
            Text("Origin (0)", font_size=20, color=GOLD).next_to(origin, DOWN),
            Text("+5 m", font_size=22, color=CYAN).next_to(car, UP),
            Text("−3 m", font_size=22, color=GOLD).next_to(person, UP),
        )
        note = Text("Position = location relative to an origin", font_size=25, color=WHITE).to_edge(DOWN)
        self.play(Create(line), FadeIn(origin, car, person), FadeIn(labels), run_time=1.8)
        self.play(Write(note), run_time=1)
        self.wait(max(0.1, d-3.2))
        self.clear(h,line,origin,car,person,labels,note)

    def distance_displacement(self):
        d = self.voice("distance")
        h = self.heading("2. DISTANCE vs DISPLACEMENT")
        start = Dot(LEFT*4+DOWN*0.2, color=GOLD)
        p1 = Dot(ORIGIN+DOWN*0.2, color=CYAN)
        end = Dot(LEFT*3+DOWN*0.2, color=GOLD)
        path1 = Arrow(start.get_center(), p1.get_center(), buff=0.1, color=CYAN, stroke_width=7)
        path2 = Arrow(p1.get_center(), end.get_center(), buff=0.1, color=GOLD, stroke_width=7)
        labels = VGroup(
            Text("Start", font_size=20, color=GOLD).next_to(start, DOWN),
            Text("4 m right", font_size=21, color=CYAN).next_to(path1, UP),
            Text("3 m left", font_size=21, color=GOLD).next_to(path2, UP),
            Text("Final point", font_size=20, color=GOLD).next_to(end, DOWN),
        )
        result = VGroup(
            MathTex(r"\text{Distance}=4+3=7\text{ m}", color=CYAN),
            MathTex(r"\text{Displacement}=+4-3=+1\text{ m}", color=GOLD)
        ).arrange(DOWN, buff=0.35).scale(0.9).to_edge(DOWN, buff=0.35)
        self.play(FadeIn(start,end,p1), GrowArrow(path1), GrowArrow(path2), FadeIn(labels), run_time=2)
        self.play(Write(result), run_time=1.6)
        self.wait(max(0.1,d-4.1))
        self.clear(h,start,end,p1,path1,path2,labels,result)

    def velocity(self):
        d = self.voice("velocity")
        h = self.heading("3. AVERAGE VELOCITY")
        eq = MathTex(r"\text{Average velocity}=\frac{\text{Displacement}}{\text{Time}}", color=CYAN).scale(1.05)
        eq.move_to(UP*0.7)
        example = MathTex(r"v_{avg}=\frac{+1\text{ m}}{7\text{ s}}=+0.143\text{ m s}^{-1}", color=GOLD).scale(0.9)
        example.next_to(eq, DOWN, buff=0.7)
        compare = VGroup(
            Text("Average speed uses DISTANCE", font_size=24, color=WHITE),
            Text("Average velocity uses DISPLACEMENT", font_size=24, color=CYAN)
        ).arrange(DOWN, buff=0.35).to_edge(DOWN, buff=0.65)
        self.play(Write(eq), run_time=1.4)
        self.play(Write(example), run_time=1.4)
        self.play(FadeIn(compare), run_time=1)
        self.wait(max(0.1,d-4.2))
        self.clear(h,eq,example,compare)

    def acceleration(self):
        d = self.voice("acceleration")
        h = self.heading("4. ACCELERATION")
        eq = MathTex(r"a_{avg}=\frac{v-u}{\Delta t}", color=CYAN).scale(1.35).move_to(UP*0.8)
        nums = VGroup(
            MathTex(r"u=2\text{ m/s}", color=WHITE),
            MathTex(r"v=10\text{ m/s}", color=WHITE),
            MathTex(r"\Delta t=4\text{ s}", color=WHITE)
        ).arrange(RIGHT, buff=0.8)
        nums.next_to(eq, DOWN, buff=0.65)
        result = MathTex(r"a=\frac{10-2}{4}=2\text{ m/s}^2", color=GOLD).scale(1.1).next_to(nums, DOWN, buff=0.75)
        unit = Text("SI unit: m/s²", font_size=24, color=CYAN).to_edge(DOWN)
        self.play(Write(eq), run_time=1.2)
        self.play(FadeIn(nums), Write(result), FadeIn(unit), run_time=2)
        self.wait(max(0.1,d-3.5))
        self.clear(h,eq,nums,result,unit)

    def example(self):
        d = self.voice("example")
        h = self.heading("5. WORKED EXAMPLE")
        q = Text("Starts at x = 2 m → x = 8 m → x = 5 m", font_size=26, color=WHITE).next_to(h, DOWN, buff=0.55)
        times = Text("3 seconds forward, then 2 seconds back", font_size=23, color=MUTED).next_to(q, DOWN, buff=0.25)
        steps = VGroup(
            MathTex(r"\text{Distance}=6+3=9\text{ m}", color=CYAN),
            MathTex(r"\text{Displacement}=5-2=3\text{ m}", color=GOLD),
            MathTex(r"\text{Total time}=3+2=5\text{ s}", color=WHITE),
            MathTex(r"\text{Average speed}=9/5=1.8\text{ m/s}", color=CYAN),
            MathTex(r"\text{Average velocity}=3/5=0.6\text{ m/s}", color=GOLD)
        ).arrange(DOWN, buff=0.3).scale(0.75).move_to(DOWN*0.65)
        self.play(FadeIn(q,times), run_time=1)
        self.play(LaggedStart(*[Write(x) for x in steps], lag_ratio=0.25), run_time=4)
        self.wait(max(0.1,d-5.2))
        self.clear(h,q,times,steps)

    def practice(self):
        d = self.voice("practice")
        h = self.heading("6. YOUR TURN — PAUSE AND SOLVE")
        q1 = Text("Q1  Walk 6 m east, then 6 m west.", font_size=25, color=WHITE)
        q2 = Text("Find distance and displacement.", font_size=23, color=CYAN)
        q3 = Text("Q2  Velocity: −4 m/s to +8 m/s in 3 s.", font_size=24, color=WHITE)
        q4 = Text("Find average acceleration.", font_size=23, color=CYAN)
        qs = VGroup(q1,q2,q3,q4).arrange(DOWN, buff=0.35).move_to(UP*0.4)
        ans = VGroup(
            MathTex(r"Q1:\; d=12\text{ m},\quad \Delta x=0", color=GOLD),
            MathTex(r"Q2:\; a=\frac{8-(-4)}{3}=+4\text{ m/s}^2", color=CYAN)
        ).arrange(DOWN,buff=0.55).scale(0.85).to_edge(DOWN,buff=0.55)
        self.play(LaggedStart(*[FadeIn(x) for x in qs], lag_ratio=0.2), run_time=1.8)
        self.wait(1.5)
        self.play(Write(ans), run_time=1.8)
        self.wait(max(0.1,d-4.8))
        self.clear(h,qs,ans)

    def recap(self):
        d = self.voice("recap")
        title = Text("LESSON 0.1 — QUICK REVISION", font_size=34, color=CYAN, weight=BOLD)
        formulas = VGroup(
            MathTex(r"\text{Displacement}=x_f-x_i", color=GOLD),
            MathTex(r"\text{Average velocity}=\frac{\Delta x}{\Delta t}", color=WHITE),
            MathTex(r"\text{Average acceleration}=\frac{\Delta v}{\Delta t}", color=CYAN)
        ).arrange(DOWN,buff=0.5).scale(0.9)
        group=VGroup(title,formulas).arrange(DOWN,buff=0.7).move_to(ORIGIN)
        self.play(FadeIn(title),run_time=0.7)
        self.play(LaggedStart(*[Write(x) for x in formulas],lag_ratio=0.25),run_time=2.4)
        self.wait(max(0.1,d-3.5))
        self.clear(group)
