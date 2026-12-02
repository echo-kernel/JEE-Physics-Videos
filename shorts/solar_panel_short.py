from pathlib import Path
import json
import numpy as np
from manim import *

# YouTube Shorts: vertical 9:16, 1080 x 1920, 30 FPS.
config.pixel_width = 1080
config.pixel_height = 1920
config.frame_width = 6
config.frame_height = 10.6667

ROOT = Path(__file__).resolve().parents[1]
AUDIO = ROOT / "media" / "narration"
DURATIONS = json.loads((AUDIO / "durations.json").read_text())


class SolarPanelShort(Scene):
    def heading(self, text):
        return Text(text, font_size=31, color=YELLOW, weight=BOLD).move_to(UP * 4.0)

    def section(self, key, title, items):
        h = self.heading(title)
        group = VGroup(*items)
        self.play(FadeIn(h), run_time=0.35)
        self.play(LaggedStart(*[FadeIn(x, shift=UP * 0.12) for x in group],
                              lag_ratio=0.12), run_time=0.8)
        self.add_sound(str(AUDIO / (key + ".mp3")))
        self.wait(max(1.0, DURATIONS[key]))
        self.play(FadeOut(VGroup(h, group)), run_time=0.3)

    def construct(self):
        self.camera.background_color = "#101827"
        brand = Text("CURIOMOTION EXPLAINS", font_size=23, color="#8FE7E2")
        brand.to_edge(UP, buff=0.25)
        self.add(brand)

        sun = Circle(radius=0.48, color=YELLOW, fill_color=YELLOW, fill_opacity=1)
        sun.move_to(LEFT * 1.4 + UP * 2.1)
        rays = VGroup(*[
            Line(ORIGIN, UP * 0.3, color=YELLOW, stroke_width=5).move_to(
                LEFT * 1.4 + UP * 2.1 + 0.78 * np.array([np.cos(a), np.sin(a), 0]))
            for a in np.linspace(0, TAU, 12, endpoint=False)
        ])
        self.section("hook", "HOW DOES SUNLIGHT POWER A HOME?", [
            Text("SUNLIGHT", font_size=34, color=YELLOW).move_to(UP * 2.8),
            sun, rays,
            Arrow(LEFT * 0.5 + UP * 1.4, RIGHT * 0.7 + UP * 0.5, color=YELLOW),
            Text("ELECTRICITY", font_size=35, color=GREEN).move_to(DOWN * 0.7),
            Text("Let's follow the energy step by step", font_size=24).move_to(DOWN * 1.7)
        ])

        panel = RoundedRectangle(width=4.2, height=2.4, corner_radius=0.12,
                                 color="#8FE7E2", fill_color="#173B5A", fill_opacity=1)
        grid = VGroup()
        for x in [-1.25, -0.42, 0.42, 1.25]:
            grid.add(Line([x, -1.05, 0], [x, 1.05, 0], color="#9BE7E5", stroke_width=2))
        for y in [-0.52, 0.0, 0.52]:
            grid.add(Line([-2.05, y, 0], [2.05, y, 0], color="#9BE7E5", stroke_width=2))
        panel_group = VGroup(panel, grid).move_to(DOWN * 0.4)
        photons = VGroup(*[
            Dot(LEFT * 1.4 + UP * (1.7 - i * 0.48), color=YELLOW, radius=0.09)
            for i in range(3)
        ])
        self.section("sunlight", "1. PHOTONS REACH SILICON CELLS", [
            Text("Light carries energy", font_size=27).move_to(UP * 2.1),
            panel_group, photons,
            Text("Photovoltaic cell", font_size=27).move_to(DOWN * 2.1)
        ])

        top = Rectangle(width=4.0, height=0.9, color=BLUE, fill_color=BLUE, fill_opacity=0.8).move_to(UP * 0.5)
        bottom = Rectangle(width=4.0, height=0.9, color=ORANGE, fill_color=ORANGE, fill_opacity=0.8).move_to(DOWN * 0.4)
        junction = Line(LEFT * 2 + DOWN * 0.0, RIGHT * 2 + DOWN * 0.0, color=WHITE, stroke_width=3)
        charges = VGroup(*[
            Dot(LEFT * 1.4 + UP * (0.25 if i % 2 else 0.7), color=YELLOW, radius=0.1)
            for i in range(5)
        ])
        self.section("electricity", "2. A JUNCTION SEPARATES CHARGE", [
            Text("An internal electric field creates voltage", font_size=23).move_to(UP * 2.0),
            top, bottom, junction, charges,
            Arrow(LEFT * 1.5 + DOWN * 1.7, RIGHT * 1.5 + DOWN * 1.7,
                  color=GREEN, stroke_width=7),
            Text("Connected circuit → current flows", font_size=25).move_to(DOWN * 2.5)
        ])

        modules = VGroup(*[
            RoundedRectangle(width=1.05, height=1.5, corner_radius=0.05,
                             color="#8FE7E2", fill_color="#173B5A", fill_opacity=1)
            for _ in range(3)
        ]).arrange(RIGHT, buff=0.16).move_to(UP * 0.3)
        for m in modules:
            m.add(Line(m.get_left() + RIGHT * 0.35, m.get_right() + LEFT * 0.35,
                       color="#8FE7E2"))
        self.section("panel", "3. MANY CELLS MAKE A SOLAR MODULE", [
            modules,
            Text("Cells → module → solar array", font_size=29).move_to(DOWN * 1.2),
            Text("More connected cells can deliver more power", font_size=22).move_to(DOWN * 2.0)
        ])

        dc = RoundedRectangle(width=1.35, height=1.05, color=BLUE, fill_opacity=0.25).move_to(LEFT * 1.6)
        inv = RoundedRectangle(width=1.6, height=1.35, color=YELLOW, fill_opacity=0.18)
        ac = RoundedRectangle(width=1.35, height=1.05, color=GREEN, fill_opacity=0.2).move_to(RIGHT * 1.6)
        conversion = VGroup(
            dc, inv, ac,
            Arrow(dc.get_right(), inv.get_left(), color=WHITE),
            Arrow(inv.get_right(), ac.get_left(), color=WHITE),
            Text("DC", font_size=31, color=BLUE).move_to(dc),
            Text("INVERTER", font_size=19, color=YELLOW).move_to(inv),
            Text("AC", font_size=31, color=GREEN).move_to(ac)
        )
        self.section("inverter", "4. THE INVERTER CONVERTS DC TO AC", [
            conversion,
            Text("Direct current", font_size=23).move_to(LEFT * 1.6 + DOWN * 1.1),
            Text("Alternating current", font_size=23).move_to(RIGHT * 1.6 + DOWN * 1.1)
        ])

        house = VGroup(
            Square(side_length=2.1, color=WHITE).move_to(DOWN * 0.5),
            Triangle(color=YELLOW).scale(1.5).move_to(UP * 0.9),
            Rectangle(width=0.55, height=1.0, color=BLUE).move_to(DOWN * 1.0),
            Text("HOME", font_size=25).move_to(DOWN * 2.0)
        )
        self.section("home", "5. AC ELECTRICITY POWERS YOUR HOME", [
            Text("USABLE HOUSEHOLD POWER", font_size=25, color=GREEN).move_to(UP * 2.1),
            house
        ])

        summary = VGroup(
            Text("SUNLIGHT", font_size=31, color=YELLOW),
            Text("↓", font_size=38),
            Text("PHOTOVOLTAIC CELLS", font_size=27, color="#8FE7E2"),
            Text("↓", font_size=38),
            Text("DC ELECTRICITY", font_size=29, color=BLUE),
            Text("↓", font_size=38),
            Text("INVERTER → AC", font_size=29, color=GREEN),
            Text("↓", font_size=38),
            Text("YOUR HOME", font_size=32, color=WHITE)
        ).arrange(DOWN, buff=0.12).move_to(ORIGIN)
        self.section("outro", "THE COMPLETE ENERGY JOURNEY", [summary])
