from pathlib import Path
import json
import numpy as np
from manim import *

# Illustrated-storytelling Science Short. Vertical 1080x1920, 30 fps.
config.pixel_width = 1080
config.pixel_height = 1920
config.frame_width = 6
config.frame_height = 10.6667

ROOT = Path(__file__).resolve().parents[1]
AUDIO = ROOT / "media" / "narration"
DURATIONS = json.loads((AUDIO / "durations.json").read_text())


class SolarPanelStoryShort(Scene):
    """A story-led illustrated lesson that moves into clear science diagrams."""

    INK = "#263448"
    PAPER = "#F6EBD6"
    TEAL = "#2B8C87"
    GOLD = "#F4B942"
    BLUE = "#4D83B7"
    RED = "#D96B55"
    GREEN = "#5E9D72"

    def label(self, value, size=25, color=None):
        txt = Text(value, font_size=size, color=color or self.INK,
                   weight=BOLD, font="DejaVu Sans")
        # Keep every title inside the 1080x1920 safe area.
        txt.scale_to_fit_width(5.35)
        return txt

    def caption(self, value):
        panel = RoundedRectangle(width=5.35, height=0.82, corner_radius=0.14,
                                 stroke_color=self.INK, stroke_width=2,
                                 fill_color=self.PAPER, fill_opacity=0.97)
        txt = Text(value, font_size=22, color=self.INK, weight=BOLD)
        txt.scale_to_fit_width(4.95)
        return VGroup(panel, txt)

    def room(self):
        # Warm illustrated science lab: wall, floor, window, shelves and equipment.
        wall = Rectangle(width=6.2, height=8.2, stroke_width=0,
                         fill_color="#E9D9BA", fill_opacity=1).move_to(UP * 0.7)
        floor = Rectangle(width=6.2, height=2.5, stroke_width=0,
                          fill_color="#B98D68", fill_opacity=1).move_to(DOWN * 4.65)
        board = RoundedRectangle(width=3.0, height=2.0, corner_radius=0.12,
                                 fill_color="#315A59", fill_opacity=1,
                                 stroke_color=self.INK).move_to(UP * 2.7 + LEFT * 1.15)
        board_lines = VGroup(
            Line(LEFT*2.25+UP*3.15, RIGHT*0.0+UP*3.15, color="#F6EBD6"),
            Line(LEFT*2.25+UP*2.65, LEFT*0.15+UP*2.65, color="#F6EBD6"),
            MathTex(r"E=mc^2", color="#F6EBD6").scale(0.55).move_to(LEFT*1.1+UP*2.3)
        )
        window = Rectangle(width=1.6, height=2.0, stroke_color=self.INK,
                           stroke_width=5, fill_color="#A9D4D5",
                           fill_opacity=1).move_to(RIGHT*1.85+UP*2.7)
        mullions = VGroup(Line(window.get_top(), window.get_bottom(), color=self.INK, stroke_width=4),
                          Line(window.get_left(), window.get_right(), color=self.INK, stroke_width=4))
        shelf = Rectangle(width=2.4, height=0.18, fill_color="#805A42",
                          fill_opacity=1, stroke_color=self.INK).move_to(RIGHT*1.55+UP*0.8)
        books = VGroup(*[
            Rectangle(width=0.28, height=h, fill_color=c, fill_opacity=1,
                      stroke_color=self.INK, stroke_width=1.5)
            for h,c in [(0.75,self.RED),(0.62,self.BLUE),(0.82,self.GREEN),(0.68,self.GOLD)]
        ]).arrange(RIGHT, buff=0.04).move_to(RIGHT*1.55+UP*1.28)
        desk = Polygon(LEFT*2.8+DOWN*2.4, RIGHT*2.6+DOWN*2.4,
                       RIGHT*2.35+DOWN*3.1, LEFT*2.55+DOWN*3.1,
                       color=self.INK, fill_color="#A87854", fill_opacity=1)
        legs = VGroup(Line(LEFT*2.2+DOWN*3.0, LEFT*2.2+DOWN*4.25, color=self.INK, stroke_width=8),
                      Line(RIGHT*2.0+DOWN*3.0, RIGHT*2.0+DOWN*4.25, color=self.INK, stroke_width=8))
        return VGroup(wall, floor, window, mullions, board, board_lines,
                      shelf, books, desk, legs)

    def person(self, teacher=True):
        skin = "#D99B72" if teacher else "#C98561"
        coat = "#F5F1E8" if teacher else "#397D91"
        hair = "#514039" if teacher else "#302D35"
        head = Circle(radius=0.48, fill_color=skin, fill_opacity=1,
                      stroke_color=self.INK, stroke_width=3).move_to(UP*1.55)
        hair_cap = Arc(radius=0.49, start_angle=0.15, angle=PI-0.3,
                       color=hair, stroke_width=12).move_to(UP*1.72)
        eyes = VGroup(Dot(LEFT*0.17+UP*1.62, radius=0.035, color=self.INK),
                      Dot(RIGHT*0.17+UP*1.62, radius=0.035, color=self.INK))
        smile = Arc(radius=0.16, start_angle=PI+0.25, angle=PI-0.5,
                    color=self.INK, stroke_width=2.5).move_to(UP*1.39)
        torso = RoundedRectangle(width=1.18, height=1.65, corner_radius=0.18,
                                 fill_color=coat, fill_opacity=1,
                                 stroke_color=self.INK, stroke_width=3).move_to(DOWN*0.05)
        neck = Rectangle(width=0.25, height=0.28, fill_color=skin,
                         fill_opacity=1, stroke_width=0).move_to(UP*0.98)
        lapel = VGroup(
            Line(LEFT*0.35+UP*0.72, LEFT*0.05+DOWN*0.45, color="#B7B4AA", stroke_width=3),
            Line(RIGHT*0.35+UP*0.72, RIGHT*0.05+DOWN*0.45, color="#B7B4AA", stroke_width=3)
        ) if teacher else VGroup()
        arm = Line(RIGHT*0.42+UP*0.42, RIGHT*1.05+UP*0.85,
                   color=skin, stroke_width=15)
        hand = Circle(radius=0.13, fill_color=skin, fill_opacity=1,
                      stroke_color=self.INK, stroke_width=2).move_to(arm.get_end())
        other_arm = Line(LEFT*0.42+UP*0.4, LEFT*0.82+DOWN*0.55,
                         color=skin, stroke_width=14)
        legs = VGroup(
            Line(LEFT*0.28+DOWN*0.85, LEFT*0.35+DOWN*1.75, color="#34475B", stroke_width=17),
            Line(RIGHT*0.28+DOWN*0.85, RIGHT*0.35+DOWN*1.75, color="#34475B", stroke_width=17)
        )
        shoes = VGroup(
            Line(LEFT*0.35+DOWN*1.75, LEFT*0.05+DOWN*1.75, color=self.INK, stroke_width=13),
            Line(RIGHT*0.35+DOWN*1.75, RIGHT*0.05+DOWN*1.75, color=self.INK, stroke_width=13)
        )
        return VGroup(legs, shoes, torso, neck, lapel, arm, hand, other_arm,
                      head, hair_cap, eyes, smile)

    def section(self, key, visual, run_time=0.65):
        self.play(FadeIn(visual, shift=UP*0.12), run_time=run_time)
        self.add_sound(str(AUDIO / (key + ".mp3")))
        self.wait(max(0.8, DURATIONS[key]))
        self.play(FadeOut(visual), run_time=0.35)

    def solar_panel(self):
        frame = RoundedRectangle(width=3.9, height=2.5, corner_radius=0.12,
                                 fill_color="#24506D", fill_opacity=1,
                                 stroke_color="#D8F0EE", stroke_width=5)
        cells = VGroup()
        for x in np.linspace(-1.35, 1.35, 4):
            for y in [-0.72, 0, 0.72]:
                cells.add(Rectangle(width=0.62, height=0.58,
                                    fill_color="#3D7898", fill_opacity=1,
                                    stroke_color="#B5DDE0", stroke_width=1.5).move_to([x,y,0]))
        return VGroup(frame, cells)

    def construct(self):
        self.camera.background_color = self.PAPER
        brand = self.label("CURIOMOTION EXPLAINS", 20, self.TEAL).to_edge(UP, buff=0.22)
        self.add(brand)

        # Opening story: a teacher and curious student in an illustrated lab.
        room = self.room()
        teacher = self.person(True).scale(0.88).move_to(LEFT*1.45+DOWN*1.0)
        student = self.person(False).scale(0.78).move_to(RIGHT*1.45+DOWN*1.12)
        student[2].set_fill("#397D91", opacity=1)
        bubble = self.caption("How can sunlight power a home?")
        bubble.move_to(UP*4.15)
        intro = VGroup(room, teacher, student, bubble)
        self.play(FadeIn(room), FadeIn(teacher, shift=RIGHT*0.2),
                  FadeIn(student, shift=LEFT*0.2), FadeIn(bubble), run_time=1.1)
        self.add_sound(str(AUDIO / "hook.mp3"))
        self.play(Rotate(teacher[5], angle=-0.22, about_point=teacher[5].get_start()), run_time=0.4)
        self.wait(max(1.0, DURATIONS["hook"]))
        self.play(FadeOut(intro), run_time=0.5)

        # Sunlight lands on a detailed illustrated rooftop panel.
        sun = VGroup(Circle(radius=0.48, fill_color=self.GOLD, fill_opacity=1,
                            stroke_color="#D58D2E", stroke_width=4),
                     *[Line(ORIGIN, UP*0.27, color=self.GOLD, stroke_width=7)
                       for _ in range(12)])
        for i, ray in enumerate(sun[1:]):
            ray.rotate(i*TAU/12).move_to(UP*2.2)
        sun[0].move_to(UP*2.2)
        panel = self.solar_panel().move_to(DOWN*0.65)
        rays = VGroup(*[Arrow(UP*1.45+LEFT*x, UP*0.5+LEFT*x,
                              color=self.GOLD, stroke_width=5, max_tip_length_to_length_ratio=0.2)
                        for x in [-1.0,0,1.0]])
        roof = Polygon(LEFT*2.45+DOWN*1.9, ORIGIN+DOWN*0.7,
                       RIGHT*2.45+DOWN*1.9, color=self.INK,
                       fill_color="#B96F4C", fill_opacity=1)
        scene = VGroup(sun, roof, panel, rays,
                       self.label("PHOTONS CARRY ENERGY", 25).move_to(DOWN*2.65))
        self.section("sunlight", scene)

        # Zoom into the silicon cell: layered junction, charges and an electric field.
        p = Rectangle(width=4.5, height=1.15, fill_color="#6FA6C7",
                      fill_opacity=1, stroke_color=self.INK).move_to(UP*0.65)
        n = Rectangle(width=4.5, height=1.15, fill_color="#E6A16D",
                      fill_opacity=1, stroke_color=self.INK).move_to(DOWN*0.55)
        boundary = Line(LEFT*2.25, RIGHT*2.25, color=WHITE, stroke_width=5)
        electrons = VGroup(*[Dot(LEFT*1.7+UP*(0.25+(i%2)*0.55),
                                  color="#FFF3A6", radius=0.11) for i in range(6)])
        field = Arrow(DOWN*1.4, UP*1.35, color=self.GREEN, stroke_width=8)
        cutaway = VGroup(
            self.label("INSIDE A PHOTOVOLTAIC CELL", 25).move_to(UP*3.1),
            self.label("N-TYPE SILICON", 22, self.INK).move_to(UP*1.1),
            self.label("P-TYPE SILICON", 22, self.INK).move_to(DOWN*0.95),
            p, n, boundary, electrons, field,
            self.label("INTERNAL ELECTRIC FIELD", 20, self.GREEN).move_to(DOWN*2.1)
        )
        self.play(FadeIn(cutaway), run_time=0.7)
        self.add_sound(str(AUDIO / "electricity.mp3"))
        self.play(*[electron.animate.shift(RIGHT*0.45) for electron in electrons],
                  run_time=1.0)
        self.wait(max(0.8, DURATIONS["electricity"]-1.0))
        self.play(FadeOut(cutaway), run_time=0.35)

        # Cell-to-module scale-up: a clean exploded visual sequence.
        single = self.solar_panel().scale(0.52).move_to(UP*0.6)
        modules = VGroup(*[self.solar_panel().scale(0.34) for _ in range(3)]).arrange(RIGHT, buff=0.12).move_to(DOWN*0.9)
        scaleup = VGroup(self.label("ONE CELL", 25).move_to(UP*2.3),
                         single, Arrow(DOWN*0.45, DOWN*0.65, color=self.TEAL),
                         modules, self.label("CONNECTED MODULES → ARRAY", 23).move_to(DOWN*2.25))
        self.section("panel", scaleup)

        # DC to AC: animated flow through an inverter.
        dc = RoundedRectangle(width=1.35, height=1.45, corner_radius=0.12,
                              fill_color="#6FA6C7", fill_opacity=1,
                              stroke_color=self.INK).move_to(LEFT*1.75)
        inverter = RoundedRectangle(width=1.65, height=1.75, corner_radius=0.12,
                                    fill_color="#E8C56C", fill_opacity=1,
                                    stroke_color=self.INK)
        ac = RoundedRectangle(width=1.35, height=1.45, corner_radius=0.12,
                              fill_color="#80B98C", fill_opacity=1,
                              stroke_color=self.INK).move_to(RIGHT*1.75)
        dc_group = VGroup(dc, self.label("DC", 33).move_to(dc))
        inv_group = VGroup(inverter, self.label("INVERTER", 18).move_to(inverter))
        ac_group = VGroup(ac, self.label("AC", 33).move_to(ac))
        conversion = VGroup(
            self.label("THE INVERTER CHANGES THE CURRENT", 24).move_to(UP*2.2),
            dc_group, inv_group, ac_group,
            Arrow(dc.get_right(), inverter.get_left(), color=self.TEAL, stroke_width=7),
            Arrow(inverter.get_right(), ac.get_left(), color=self.TEAL, stroke_width=7),
            self.label("DIRECT", 19).move_to(LEFT*1.75+DOWN*1.25),
            self.label("ALTERNATING", 19).move_to(RIGHT*1.75+DOWN*1.25)
        )
        self.section("inverter", conversion)

        # Final illustrated home and energy route.
        house = VGroup(
            Square(side_length=2.25, fill_color="#F0D5A8", fill_opacity=1,
                   stroke_color=self.INK, stroke_width=4).move_to(DOWN*0.45),
            Polygon(LEFT*1.45+UP*0.65, UP*2.0, RIGHT*1.45+UP*0.65,
                    color=self.INK, fill_color=self.RED, fill_opacity=1),
            Rectangle(width=0.52, height=1.0, fill_color="#6B8DA8",
                      fill_opacity=1, stroke_color=self.INK).move_to(DOWN*1.05),
            Rectangle(width=0.48, height=0.58, fill_color="#A9D4D5",
                      fill_opacity=1, stroke_color=self.INK).move_to(LEFT*0.65+DOWN*0.25),
            self.label("HOME", 25).move_to(DOWN*1.85)
        )
        wire = VGroup(Line(LEFT*2.1+UP*2.0, LEFT*1.4+UP*2.0, color=self.GOLD, stroke_width=7),
                      Line(LEFT*1.4+UP*2.0, LEFT*1.4+UP*1.25, color=self.GOLD, stroke_width=7))
        ending = VGroup(self.label("SUNLIGHT → ELECTRICITY → HOME", 23).move_to(UP*3.2),
                        house, wire, self.label("CLEAN ENERGY, STEP BY STEP", 23, self.GREEN).move_to(DOWN*2.7))
        self.section("home", ending)

        recap = VGroup(*[
            self.label(t, 26, c)
            for t,c in [("SUNLIGHT", self.GOLD),("↓",self.INK),
                        ("PHOTOVOLTAIC CELL",self.BLUE),("↓",self.INK),
                        ("DC ELECTRICITY",self.BLUE),("↓",self.INK),
                        ("INVERTER → AC",self.GREEN),("↓",self.INK),
                        ("YOUR HOME",self.RED)]
        ]).arrange(DOWN, buff=0.12).move_to(DOWN*0.1)
        self.section("outro", VGroup(self.label("THE WHOLE JOURNEY", 27).move_to(UP*4.0), recap))
