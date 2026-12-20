"""Hydroelectric dam cutaway explainer — Manim CE 0.19.1."""
import os
import wave
import subprocess
from pathlib import Path
import numpy as np
from manim import *


def _point3(point):
    """Normalize 2D/3D point inputs for Manim CE geometry constructors."""
    values = list(point)
    if len(values) == 2:
        values.append(0.0)
    if len(values) != 3:
        raise ValueError(f"Expected a 2D or 3D point, got {point!r}")
    return values

def line3(start, end, **kwargs):
    return Line(_point3(start), _point3(end), **kwargs)

def double_arrow3(start, end, **kwargs):
    return DoubleArrow(_point3(start), _point3(end), **kwargs)

def audio_duration(path, fallback=52.0):
    if not path or not Path(path).is_file():
        return fallback
    try:
        with wave.open(path, "rb") as wav:
            return max(10.0, wav.getnframes() / float(wav.getframerate()))
    except (wave.Error, EOFError):
        pass
    try:
        result = subprocess.run(
            ["ffprobe", "-v", "error", "-show_entries", "format=duration",
             "-of", "default=noprint_wrappers=1:nokey=1", path],
            check=True, capture_output=True, text=True, timeout=20)
        return max(10.0, float(result.stdout.strip()))
    except (FileNotFoundError, subprocess.SubprocessError, ValueError):
        return fallback

class HydroDamCutaway(MovingCameraScene):
    def construct(self):
        C = {
            "bg":"#0B111A", "ground":"#1E293B", "edge":"#475569",
            "concrete":"#64748B", "water":"#0369A1", "cyan":"#22D3EE",
            "steel":"#CBD5E1", "copper":"#F97316", "energy":"#34D399",
            "white":"#F8FAFC", "muted":"#94A3B8"
        }
        self.camera.background_color = C["bg"]
        duration = audio_duration(os.getenv("DAM_NARRATION_AUDIO", ""))
        # All play() transitions below total 16.5 seconds.
        overhead = 16.5
        remaining = max(6.0, duration - overhead)
        holds = [remaining*x for x in (.08,.14,.14,.18,.14,.18,.14)]

        # Valley, reservoir and downstream tailrace.
        ground = Polygon(
            [-7.4,-3.6,0],[7.4,-3.6,0],[7.4,-2.0,0],
            [1.6,-2.0,0],[.8,-2.4,0],[-7.4,-2.4,0],
            color=C["edge"], stroke_width=2, fill_color=C["ground"], fill_opacity=1)
        reservoir = Polygon(
            [-7.4,1.4,0],[-1.35,1.4,0],[-1.95,-2.4,0],[-7.4,-2.4,0],
            stroke_width=0, fill_color=C["water"], fill_opacity=.94)
        waterline = line3([-7.4,1.4,0],[-1.35,1.4,0],color=C["cyan"],stroke_width=3)
        tailrace = Rectangle(width=4.8,height=.45,stroke_width=0,fill_color=C["water"],fill_opacity=.9).move_to([5,-2.22,0])
        tail_line = line3([2.6,-2],[7.4,-2],color=C["cyan"],stroke_width=2.5)

        dam = Polygon(
            [-1.35,1.85,0],[-.45,1.85,0],[.8,-2.4,0],[-1.95,-2.4,0],
            color=C["steel"],stroke_width=2,fill_color=C["concrete"],fill_opacity=1)
        crest = line3([-1.35,1.88],[-.45,1.88],color="#0F172A",stroke_width=6)

        # Separate bypass spillway, visibly distinct from the turbine waterway.
        spill = line3([-.42,1.55],[.7,-1.95],color=C["cyan"],stroke_width=7,stroke_opacity=0)
        spill_gate = Rectangle(width=.14,height=.55,fill_color=C["steel"],fill_opacity=1).move_to([-.52,1.55,0])

        # Intake rack and controllable gate.
        intake = Rectangle(width=.44,height=.66,fill_color=C["water"],fill_opacity=1,stroke_color=C["steel"],stroke_width=2).move_to([-1.62,.35,0])
        rack = VGroup(*[
            line3([-1.84,.08+i*.13],[-1.84,.15+i*.13],color=C["white"],stroke_width=2.5)
            for i in range(4)])
        gate = Rectangle(width=.1,height=.62,fill_color=C["copper"],fill_opacity=1,stroke_width=0).move_to([-1.42,.35,0])

        # Penstock, turbine runner, shaft and generator are connected in sequence.
        penstock_shell = line3([-1.4,.35],[1.4,-1.65],color="#334155",stroke_width=28)
        penstock_water = line3([-1.4,.35],[1.4,-1.65],color=C["water"],stroke_width=17)
        turbine_center = np.array([1.55,-1.65,0])
        turbine_ring = Circle(.46,color=C["steel"],stroke_width=4,fill_color="#0F172A",fill_opacity=1).move_to(turbine_center)
        blades = VGroup(*[
            Polygon([0,.06,0],[.35,.12,0],[.27,-.08,0],[-.03,-.06,0],
                    fill_color=C["copper"],fill_opacity=1,stroke_width=0)
            .rotate(i*TAU/3).move_to(turbine_center) for i in range(3)])
        turbine_hub = Dot(turbine_center,radius=.11,color=C["white"])
        runner = VGroup(blades,turbine_hub)
        shaft = line3([1.55,-1.2],[1.55,-.72],color=C["steel"],stroke_width=7)
        gen_center = np.array([1.55,-.35,0])
        stator = Circle(.42,color=C["copper"],stroke_width=7,fill_color="#1E293B",fill_opacity=1).move_to(gen_center)
        coils = VGroup(*[
            Arc(radius=.30,start_angle=i*PI/2,angle=PI/2,color=C["copper"],stroke_width=5).move_to(gen_center)
            for i in range(4)])
        rotor = VGroup(
            Rectangle(width=.48,height=.13,fill_color=C["energy"],fill_opacity=1,stroke_width=0).move_to(gen_center),
            Rectangle(width=.13,height=.48,fill_color=C["energy"],fill_opacity=1,stroke_width=0).move_to(gen_center),
            Dot(gen_center,radius=.08,color=C["white"]))
        powerhouse = Rectangle(width=2.6,height=2.25,fill_color="#0F172A",fill_opacity=.94,stroke_color=C["edge"],stroke_width=2.5).move_to([2.2,-.88,0])
        # Put the machinery in front of the powerhouse wall as a cutaway.
        draft_tube = line3([1.85,-1.85],[2.7,-2.2],color=C["cyan"],stroke_width=11,stroke_opacity=.8)

        transformer = VGroup(
            Rectangle(width=.72,height=.78,fill_color="#334155",fill_opacity=1,stroke_color=C["steel"],stroke_width=2),
            *[line3([-.25+i*.12,-.35],[-.25+i*.12,.35],color=C["copper"],stroke_width=2) for i in range(5)]
        ).move_to([3.9,-1.61,0])
        pylon_x=5.95
        pylon=VGroup(
            line3([pylon_x-.38,-2],[pylon_x,1.35],color=C["steel"],stroke_width=3),
            line3([pylon_x+.38,-2],[pylon_x,1.35],color=C["steel"],stroke_width=3),
            line3([pylon_x-.8,.8],[pylon_x+.8,.8],color=C["steel"],stroke_width=3),
            line3([pylon_x-.95,.2],[pylon_x+.95,.2],color=C["steel"],stroke_width=3),
            line3([pylon_x-.35,-.7],[pylon_x+.35,-.7],color=C["steel"],stroke_width=2))
        cable1=line3([1.97,-.35],[3.55,-.99],color=C["energy"],stroke_width=3)
        cable2=line3([4.25,-.99],[pylon_x-.8,.8],color=C["energy"],stroke_width=3)
        cable3=line3([pylon_x+.8,.8],[7.4,.65],color=C["energy"],stroke_width=3)

        # Small flow markers move continuously along the penstock and grid.
        water_dots=VGroup(*[Dot(radius=.055,color=C["cyan"]).move_to(penstock_water.point_from_proportion(i/6)) for i in range(6)])
        grid_path=VMobject().set_points_as_corners([
            [1.97,-.35,0],[3.55,-.99,0],[4.25,-.99,0],
            [pylon_x-.8,.8,0],[pylon_x+.8,.8,0],[7.4,.65,0]])
        energy_dots=VGroup(*[Dot(radius=.065,color=C["energy"]) for _ in range(5)])
        for i,dot in enumerate(water_dots):
            dot.add_updater(lambda m,dt,i=i: m.move_to(penstock_water.point_from_proportion((self.renderer.time*.34+i/6)%1)))
        for i,dot in enumerate(energy_dots):
            dot.add_updater(lambda m,dt,i=i: m.move_to(grid_path.point_from_proportion((self.renderer.time*.25+i/5)%1)))
        runner.add_updater(lambda m,dt: m.rotate(-2.8*dt))
        rotor.add_updater(lambda m,dt: m.rotate(3.6*dt))

        # Render order: structural shell first, cutaway machinery and flow on top.
        scene=VGroup(
            ground,reservoir,waterline,tailrace,tail_line,dam,crest,spill,spill_gate,
            penstock_shell,powerhouse,penstock_water,intake,rack,gate,turbine_ring,
            draft_tube,shaft,stator,coils,transformer,pylon,cable1,cable2,cable3,
            runner,rotor,water_dots,energy_dots)
        scene.set_z_index(0)
        for obj in [penstock_water,intake,rack,gate,turbine_ring,shaft,stator,coils,runner,rotor,draft_tube]:
            obj.set_z_index(2)

        def banner(title,subtitle):
            heading=Text(title,font="DejaVu Sans",font_size=26,weight=BOLD,color=C["white"])
            sub=Text(subtitle,font="DejaVu Sans",font_size=16,color=C["muted"])
            content=VGroup(heading,sub).arrange(DOWN,aligned_edge=LEFT,buff=.08)
            bg=BackgroundRectangle(content,color=C["bg"],fill_opacity=.88,buff=.18)
            group=VGroup(bg,content)
            frame=self.camera.frame
            group.scale(frame.width/config.frame_width)
            group.move_to(frame.get_corner(UL) + RIGHT*(group.width/2 + .30*frame.width/config.frame_width) + DOWN*(group.height/2 + .30*frame.width/config.frame_width))
            group.set_z_index(10)
            return group

        # The exact transition budget is 16.5 s; chapter holds fill the narration.
        self.camera.frame.save_state()
        b=banner("HYDROELECTRIC POWER","How stored water becomes electricity")
        self.play(FadeIn(scene),run_time=1.4)
        self.play(FadeIn(b),run_time=.8)
        self.wait(holds[0])

        head=double_arrow3([-3.2,-2.3],[-3.2,1.35],color=C["cyan"],buff=.05)
        head_text=Text("HEAD (H)",font_size=18,color=C["cyan"]).next_to(head,LEFT,.12)
        self.play(FadeOut(b),self.camera.frame.animate.scale(.68).move_to([-2.8,-.2,0]),run_time=1.4)
        b=banner("01  THE RESERVOIR","Water stored at height holds gravitational potential energy")
        self.play(FadeIn(b),GrowArrow(head),FadeIn(head_text),run_time=.9)
        self.wait(holds[1])

        self.play(FadeOut(b),FadeOut(head),FadeOut(head_text),
                  self.camera.frame.animate.scale(.62/.68).move_to([-1.25,.25,0]),
                  gate.animate.shift(UP*.28),run_time=1.3)
        b=banner("02  CONTROLLED INTAKE","Trash racks block debris; gates regulate the flow")
        self.play(FadeIn(b),run_time=.7)
        self.wait(holds[2])

        self.play(FadeOut(b),self.camera.frame.animate.scale(1.15/.62).move_to([1.3,-1.05,0]),run_time=1.4)
        b=banner("03  PENSTOCK & TURBINE","Pressurised water turns the turbine runner")
        self.play(FadeIn(b),run_time=.7)
        self.wait(holds[3])

        mag=Circle(.53,color=C["energy"],stroke_width=3).move_to(gen_center)
        self.play(FadeOut(b),self.camera.frame.animate.scale(.78/1.15).move_to([1.75,-.45,0]),run_time=1.2)
        b=banner("04  THE GENERATOR","A rotating magnetic field induces current in stator coils")
        self.play(FadeIn(b),Create(mag),run_time=.8)
        self.play(mag.animate.scale(1.35).set_stroke(opacity=0),run_time=.8)
        self.wait(holds[4])

        tx=Text("STEP-UP TRANSFORMER",font_size=15,color=C["energy"]).next_to(transformer,UP,.12)
        self.play(FadeOut(b),self.camera.frame.animate.scale(1.48/.78).move_to([4.6,-.35,0]),run_time=1.4)
        b=banner("05  POWER TO THE GRID","The transformer raises voltage for efficient transmission")
        self.play(FadeIn(b),FadeIn(tx),run_time=.8)
        self.wait(holds[5])

        self.play(FadeOut(b),FadeOut(tx),Restore(self.camera.frame),
                  gate.animate.shift(UP*.28),spill.animate.set_stroke(opacity=.95),run_time=1.5)
        b=banner("06  SPILLWAY SAFETY","Excess reservoir water bypasses the powerhouse")
        self.play(FadeIn(b),run_time=.7)
        self.wait(holds[6])
        self.play(FadeOut(b),run_time=.7)
        final_hold = duration - self.renderer.time
        if final_hold > 0.05:
            self.wait(final_hold)
