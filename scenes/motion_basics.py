from pathlib import Path
import json
import numpy as np
from manim import *
from scenes.teaching_tools import TeachingToolsMixin

ROOT = Path(__file__).resolve().parents[1]
AUDIO = ROOT / "media" / "narration"
DURATIONS = json.loads((AUDIO / "durations.json").read_text(encoding="utf-8"))

BG = "#080D1B"
PANEL = "#101C35"
CYAN = "#55E6DD"
GOLD = "#FFC857"
WHITE = "#F4F7FB"
MUTED = "#AAB6CC"
BLUE = "#548BFF"
PURPLE = "#A78BFA"


class MotionBasicsLesson(TeachingToolsMixin, Scene):
    """Detailed JEE foundation lesson: motion, position, distance, velocity and acceleration."""

    def setup(self):
        self.camera.background_color = BG

    def voice(self, key):
        self.add_sound(str(AUDIO / f"{key}.mp3"))
        return DURATIONS[key]

    def heading(self, label, sub=None):
        h = Text(label, font_size=31, color=CYAN, weight=BOLD).to_edge(UP, buff=0.35)
        self.play(FadeIn(h, shift=DOWN * 0.15), run_time=0.45)
        if sub:
            s = Text(sub, font_size=19, color=MUTED).next_to(h, DOWN, buff=0.16)
            self.play(FadeIn(s), run_time=0.25)
            return VGroup(h, s)
        return h

    def clear(self, *items):
        if hasattr(self, "_teaching_cursor"):
            self.hide_cursor(run_time=0.15)
        live = [x for x in items if x is not None]
        if live:
            self.play(*[FadeOut(x) for x in live], run_time=0.35)

    def pause_for_voice(self, duration, animation_time):
        self.wait(max(0.2, duration - animation_time))

    def card(self, text, color=CYAN, width=4.0):
        r = RoundedRectangle(width=width, height=0.68, corner_radius=0.12,
                             stroke_color=color, fill_color=PANEL, fill_opacity=1)
        t = Text(text, font_size=21, color=color, weight=BOLD)
        return VGroup(r, t)

    def construct(self):
        self.intro()
        self.reference_frame()
        self.position()
        self.distance()
        self.displacement()
        self.speed()
        self.velocity()
        self.instantaneous()
        self.acceleration()
        self.signs()
        self.example()
        self.practice()
        self.recap()

    def intro(self):
        d = self.voice("intro")
        title = Text("MOTION: THE FOUR BASICS", font_size=39, color=WHITE, weight=HEAVY)
        sub = Text("JEE PHYSICS  |  FOUNDATION LESSON 0.1", font_size=21, color=CYAN, weight=BOLD)
        labels = VGroup(
            self.card("POSITION", CYAN), self.card("DISTANCE", GOLD),
            self.card("VELOCITY", BLUE), self.card("ACCELERATION", PURPLE)
        ).arrange_in_grid(rows=2, cols=2, buff=0.28).scale(0.9)
        group = VGroup(title, sub, labels).arrange(DOWN, buff=0.55).move_to(ORIGIN)
        self.play(FadeIn(title, shift=UP * 0.2), run_time=0.8)
        self.play(FadeIn(sub), run_time=0.35)
        self.play(LaggedStart(*[FadeIn(x, shift=UP * 0.15) for x in labels], lag_ratio=0.15), run_time=1.0)
        self.pause_for_voice(d, 2.3)
        self.clear(group)

    def reference_frame(self):
        d = self.voice("reference")
        h = self.heading("0. REFERENCE FRAME", "Motion is described relative to an observer")
        train = RoundedRectangle(width=4.5, height=1.35, corner_radius=0.2,
                                 color=CYAN, fill_color=PANEL, fill_opacity=0.9).shift(UP * 0.4)
        windows = VGroup(*[
            Square(side_length=0.45, color=BLUE).move_to(train.get_center() + LEFT * 1.2 + RIGHT * i * 0.8 + UP * 0.12)
            for i in range(4)
        ])
        passenger = Dot(train.get_center() + LEFT * 0.8 + DOWN * 0.15, color=GOLD, radius=0.12)
        platform = Line(LEFT * 5 + DOWN * 1.4, RIGHT * 5 + DOWN * 1.4, color=MUTED, stroke_width=4)
        observer = Triangle(color=GOLD, fill_opacity=1).scale(0.18).move_to(DOWN * 1.05 + RIGHT * 3.6)
        labels = VGroup(
            Text("Passenger: at rest relative to the train", font_size=20, color=CYAN),
            Text("Platform observer: train is moving", font_size=20, color=GOLD)
        ).arrange(DOWN, buff=0.22).to_edge(DOWN, buff=0.35)
        self.play(Create(train), FadeIn(windows, passenger), run_time=0.8)
        self.point_at(passenger)
        self.play(Create(platform), FadeIn(observer), run_time=0.5)
        self.point_at(observer)
        self.play(FadeIn(labels), run_time=0.45)
        self.pause_for_voice(d, 1.9)
        self.clear(h, train, windows, passenger, platform, observer, labels)

    def position(self):
        d = self.voice("position")
        h = self.heading("1. POSITION", "Choose an origin and a positive direction")
        line = NumberLine(x_range=[-5, 5, 1], length=10, include_numbers=True,
                          color=MUTED, font_size=22).shift(DOWN * 0.45)
        origin = Dot(line.n2p(0), color=GOLD, radius=0.12)
        right = Dot(line.n2p(4), color=CYAN, radius=0.12)
        left = Dot(line.n2p(-3), color=PURPLE, radius=0.12)
        labels = VGroup(
            Text("Origin: x = 0", font_size=21, color=GOLD).next_to(origin, DOWN),
            MathTex("x=+4\\,m", color=CYAN).next_to(right, UP),
            MathTex("x=-3\\,m", color=PURPLE).next_to(left, UP)
        )
        note = Text("Position = coordinate of the object at that instant",
                    font_size=22, color=WHITE).to_edge(DOWN, buff=0.3)
        self.play(Create(line), run_time=0.8)
        self.point_at(line.n2p(0))
        self.play(FadeIn(origin, right, left), FadeIn(labels), run_time=0.65)
        self.point_at(labels[1])
        self.play(FadeIn(note), run_time=0.35)
        self.pause_for_voice(d, 1.9)
        self.clear(h, line, origin, right, left, labels, note)

    def distance(self):
        d = self.voice("distance")
        h = self.heading("2. DISTANCE", "Total length of the actual path")
        start = Dot(LEFT * 4 + DOWN * 0.35, color=GOLD, radius=0.12)
        middle = Dot(ORIGIN + DOWN * 0.35, color=CYAN, radius=0.12)
        finish = Dot(LEFT * 1 + DOWN * 0.35, color=GOLD, radius=0.12)
        a1 = Arrow(start.get_center(), middle.get_center(), buff=0.1, color=CYAN, stroke_width=7)
        a2 = Arrow(middle.get_center(), finish.get_center(), buff=0.1, color=GOLD, stroke_width=7)
        labs = VGroup(
            Text("4 m east", font_size=23, color=CYAN).next_to(a1, UP),
            Text("3 m west", font_size=23, color=GOLD).next_to(a2, UP),
            MathTex("Distance=4+3=7\\,m", color=WHITE).scale(1.15).to_edge(DOWN, buff=0.45)
        )
        self.play(FadeIn(start, middle, finish), GrowArrow(a1), GrowArrow(a2), run_time=1.0)
        self.trace_path(a1, run_time=0.9)
        self.play(FadeIn(labs), run_time=0.5)
        self.pause_for_voice(d, 1.8)
        self.clear(h, start, middle, finish, a1, a2, labs)

    def displacement(self):
        d = self.voice("displacement")
        h = self.heading("3. DISPLACEMENT", "Change in position: final minus initial")
        axis = NumberLine(x_range=[-1, 5, 1], length=9, include_numbers=True,
                          color=MUTED).shift(DOWN * 0.2)
        p0, p4, p1 = axis.n2p(0), axis.n2p(4), axis.n2p(1)
        dots = VGroup(Dot(p0, color=GOLD), Dot(p4, color=CYAN), Dot(p1, color=PURPLE))
        move = Arrow(p0, p4, buff=0.12, color=CYAN, stroke_width=6)
        back = Arrow(p4, p1, buff=0.12, color=GOLD, stroke_width=6)
        net = Arrow(p0 + DOWN * 0.8, p1 + DOWN * 0.8, buff=0.05, color=PURPLE, stroke_width=7)
        formula = MathTex(r"\Delta x=x_f-x_i=+1-0=+1\,m", color=PURPLE).scale(1.0).to_edge(DOWN, buff=0.35)
        self.play(Create(axis), FadeIn(dots), run_time=0.75)
        self.play(GrowArrow(move), GrowArrow(back), run_time=0.9)
        self.play(GrowArrow(net), run_time=0.45)
        self.write_step(formula, run_time=1.0)
        self.point_at(formula)
        self.pause_for_voice(d, 2.4)
        self.clear(h, axis, dots, move, back, net, formula)

    def speed(self):
        d = self.voice("speed")
        h = self.heading("4. AVERAGE SPEED", "Scalar: total distance divided by total time")
        eq = MathTex(r"\text{Average speed}=\frac{\text{Total distance}}{\text{Total time}}",
                     color=CYAN).scale(1.1).move_to(UP * 0.65)
        example = MathTex(r"\frac{100\,m}{20\,s}=5\,m/s", color=GOLD).scale(1.25).next_to(eq, DOWN, buff=0.6)
        conversion = MathTex(r"1\,km/h=\frac{5}{18}\,m/s", color=WHITE).scale(1.0).next_to(example, DOWN, buff=0.55)
        scalar = Text("No direction sign is attached to speed.", font_size=22, color=MUTED).to_edge(DOWN)
        self.write_step(eq, run_time=1.2)
        self.write_step(example, run_time=0.9)
        self.write_step(conversion, run_time=0.9)
        self.point_at(scalar)
        self.pause_for_voice(d, 2.5)
        self.clear(h, eq, example, conversion, scalar)

    def velocity(self):
        d = self.voice("velocity")
        h = self.heading("5. AVERAGE VELOCITY", "Vector: displacement divided by time")
        eq = MathTex(r"v_{avg}=\frac{\Delta x}{\Delta t}", color=CYAN).scale(1.4).move_to(UP * 0.85)
        rows = VGroup(
            MathTex(r"\text{Average speed}=\frac{7}{7}=1\,m/s", color=GOLD),
            MathTex(r"\text{Average velocity}=\frac{+1}{7}=+0.143\,m/s", color=CYAN),
            Text("Same journey. Different quantities.", font_size=23, color=WHITE)
        ).arrange(DOWN, buff=0.42).scale(0.9).next_to(eq, DOWN, buff=0.55)
        self.write_step(eq, run_time=1.0)
        self.play(LaggedStart(*[FadeIn(x, shift=UP * 0.1) for x in rows], lag_ratio=0.18), run_time=1.0)
        self.pause_for_voice(d, 1.9)
        self.clear(h, eq, rows)

    def instantaneous(self):
        d = self.voice("instantaneous")
        h = self.heading("6. INSTANTANEOUS VELOCITY", "Velocity at one particular instant")
        axes = Axes(x_range=[0, 5, 1], y_range=[0, 5, 1], x_length=7, y_length=3.4,
                    tips=False, axis_config={"color": MUTED}).shift(DOWN * 0.45)
        curve = axes.plot(lambda t: 0.18 * t * t + 0.35, x_range=[0, 4.5], color=CYAN, stroke_width=5)
        t0 = 3.0
        point = axes.c2p(t0, 0.18*t0*t0+0.35)
        tangent = axes.get_secant_slope_group(x=t0, graph=curve, dx=0.7,
                                              secant_line_color=GOLD, secant_line_length=4)
        dot = Dot(point, color=GOLD, radius=0.1)
        formulas = VGroup(
            MathTex(r"v=\lim_{\Delta t\to0}\frac{\Delta x}{\Delta t}", color=WHITE),
            MathTex(r"v=\frac{dx}{dt}", color=GOLD)
        ).arrange(DOWN, buff=0.25).scale(0.9).to_edge(DOWN, buff=0.25)
        self.play(Create(axes), Create(curve), run_time=1.0)
        self.trace_path(curve, run_time=1.2)
        self.play(FadeIn(dot), Create(tangent), run_time=0.65)
        self.write_step(formulas[0], run_time=0.9)
        self.write_step(formulas[1], run_time=0.8)
        self.pause_for_voice(d, 2.4)
        self.clear(h, axes, curve, tangent, dot, formulas)

    def acceleration(self):
        d = self.voice("acceleration")
        h = self.heading("7. ACCELERATION", "Rate of change of velocity")
        equation = MathTex(r"a_{avg}=\frac{v-u}{\Delta t}", color=CYAN).scale(1.35).move_to(UP * 1.0)
        values = VGroup(
            MathTex(r"u=2\,m/s", color=WHITE),
            MathTex(r"v=10\,m/s", color=WHITE),
            MathTex(r"\Delta t=4\,s", color=WHITE)
        ).arrange(RIGHT, buff=0.75).next_to(equation, DOWN, buff=0.55)
        result = MathTex(r"a=\frac{10-2}{4}=2\,m/s^2", color=GOLD).scale(1.2).next_to(values, DOWN, buff=0.65)
        instant = MathTex(r"a=\frac{dv}{dt}=\frac{d^2x}{dt^2}", color=CYAN).scale(0.95).to_edge(DOWN, buff=0.35)
        self.write_step(equation, run_time=1.0)
        self.play(FadeIn(values), run_time=0.45)
        self.write_step(result, run_time=1.0)
        self.write_step(instant, run_time=0.85)
        self.pause_for_voice(d, 2.5)
        self.clear(h, equation, values, result, instant)

    def signs(self):
        d = self.voice("signs")
        h = self.heading("8. SIGNS: SPEEDING UP OR SLOWING DOWN", "Compare the signs of velocity and acceleration")
        headers = VGroup(
            Text("VELOCITY", font_size=21, color=CYAN, weight=BOLD),
            Text("ACCELERATION", font_size=21, color=GOLD, weight=BOLD),
            Text("WHAT HAPPENS?", font_size=21, color=WHITE, weight=BOLD)
        ).arrange(RIGHT, buff=0.75).move_to(UP * 1.0)
        same = VGroup(
            MathTex(r"+", color=CYAN), MathTex(r"+", color=GOLD),
            Text("Speed increases", font_size=22, color=CYAN)
        ).arrange(RIGHT, buff=1.05).move_to(UP * 0.15)
        opposite = VGroup(
            MathTex(r"+", color=CYAN), MathTex(r"-", color=GOLD),
            Text("Speed decreases", font_size=22, color=GOLD)
        ).arrange(RIGHT, buff=1.05).move_to(DOWN * 0.65)
        note = Text("Negative acceleration does NOT always mean slowing down.",
                    font_size=21, color=WHITE).to_edge(DOWN, buff=0.35)
        self.play(FadeIn(headers), run_time=0.4)
        self.play(FadeIn(same), FadeIn(opposite), run_time=0.7)
        self.play(FadeIn(note), run_time=0.4)
        self.pause_for_voice(d, 2.0)
        self.clear(h, headers, same, opposite, note)

    def example(self):
        d = self.voice("example")
        h = self.heading("9. COMPLETE WORKED EXAMPLE", "Calculate distance, displacement, average speed and velocity")
        path = NumberLine(x_range=[0, 10, 1], length=8, include_numbers=True,
                          color=MUTED).shift(UP * 0.45)
        p2, p8, p5 = path.n2p(2), path.n2p(8), path.n2p(5)
        dots = VGroup(Dot(p2, color=GOLD), Dot(p8, color=CYAN), Dot(p5, color=PURPLE))
        labels = VGroup(
            Text("Start: 2 m", font_size=18, color=GOLD).next_to(p2, DOWN),
            Text("Turn: 8 m", font_size=18, color=CYAN).next_to(p8, UP),
            Text("Finish: 5 m", font_size=18, color=PURPLE).next_to(p5, DOWN)
        )
        forward = Arrow(p2, p8, buff=0.12, color=CYAN)
        backward = Arrow(p8, p5, buff=0.12, color=GOLD)
        answers = VGroup(
            MathTex(r"Distance=6+3=9\,m", color=CYAN),
            MathTex(r"Displacement=5-2=+3\,m", color=PURPLE),
            MathTex(r"Time=3+2=5\,s", color=WHITE),
            MathTex(r"Average speed=9/5=1.8\,m/s", color=GOLD),
            MathTex(r"Average velocity=+3/5=+0.6\,m/s", color=CYAN)
        ).arrange(DOWN, buff=0.19).scale(0.72).to_edge(DOWN, buff=0.12)
        self.play(Create(path), FadeIn(dots), FadeIn(labels), run_time=0.8)
        self.point_at(labels[0])
        self.play(GrowArrow(forward), run_time=0.45)
        self.trace_path(forward, run_time=0.7)
        self.trace_path(backward, run_time=0.6)
        for answer in answers:
            self.write_step(answer, run_time=0.55)
        self.pause_for_voice(d, 3.5)
        self.clear(h, path, dots, labels, forward, backward, answers)

    def practice(self):
        d = self.voice("practice")
        h = self.heading("10. PAUSE AND SOLVE", "Try each question before the answer appears")
        questions = VGroup(
            Text("Q1  Walk 6 m east, then 6 m west. Find distance and displacement.", font_size=22, color=WHITE),
            Text("Q2  Velocity changes from −4 m/s to +8 m/s in 3 s. Find acceleration.", font_size=21, color=WHITE),
            Text("Q3  Travel 60 m in 10 s, then 40 m in 10 s. Find average speed.", font_size=21, color=WHITE)
        ).arrange(DOWN, buff=0.5).move_to(UP * 0.65)
        answers = VGroup(
            MathTex(r"Q1:\; distance=12\,m,\quad displacement=0", color=GOLD),
            MathTex(r"Q2:\; a=\frac{8-(-4)}{3}=+4\,m/s^2", color=CYAN),
            MathTex(r"Q3:\; speed=\frac{60+40}{20}=5\,m/s", color=PURPLE)
        ).arrange(DOWN, buff=0.32).scale(0.76).to_edge(DOWN, buff=0.3)
        self.play(LaggedStart(*[FadeIn(x) for x in questions], lag_ratio=0.18), run_time=1.2)
        self.wait(min(2.0, max(0.5, d * 0.18)))
        for answer in answers:
            self.write_step(answer, run_time=0.65)
        self.pause_for_voice(d, 3.0)
        self.clear(h, questions, answers)

    def recap(self):
        d = self.voice("recap")
        title = Text("LESSON 0.1 — QUICK REVISION", font_size=34, color=CYAN, weight=BOLD).to_edge(UP)
        formulas = VGroup(
            MathTex(r"\Delta x=x_f-x_i", color=GOLD),
            MathTex(r"Speed_{avg}=\frac{distance}{time}", color=WHITE),
            MathTex(r"Velocity_{avg}=\frac{\Delta x}{\Delta t}", color=CYAN),
            MathTex(r"a_{avg}=\frac{\Delta v}{\Delta t}", color=PURPLE)
        ).arrange(DOWN, buff=0.35).scale(0.9).move_to(ORIGIN)
        footer = Text("NEXT: POSITION–TIME AND VELOCITY–TIME GRAPHS",
                      font_size=20, color=GOLD, weight=BOLD).to_edge(DOWN, buff=0.3)
        self.play(FadeIn(title), run_time=0.5)
        self.play(LaggedStart(*[Write(x) for x in formulas], lag_ratio=0.18), run_time=1.6)
        self.play(FadeIn(footer), run_time=0.4)
        self.pause_for_voice(d, 2.8)
        self.clear(title, formulas, footer)
