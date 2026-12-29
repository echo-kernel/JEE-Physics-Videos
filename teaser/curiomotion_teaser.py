from manim import *
import numpy as np

config.pixel_width = 1280
config.pixel_height = 720
config.frame_rate = 30
BG="#050816"; CYAN="#42F5E8"; BLUE="#397BFF"; GOLD="#FFC857"; WHITE="#F4F7FF"; MUTED="#9AA9C5"

class Teaser01Hook(Scene):
    def construct(self):
        self.camera.background_color=BG
        grid=VGroup(*[Line([x,-4,0],[x,4,0],color="#1B2B4A",stroke_width=.7) for x in np.arange(-7,7.1,.7)],
                    *[Line([-7,y,0],[7,y,0],color="#1B2B4A",stroke_width=.7) for y in np.arange(-4,4.1,.7)])
        self.add(grid.set_opacity(.28))
        stars=VGroup(*[Dot([np.random.uniform(-6.5,6.5),np.random.uniform(-3.5,3.5),0],radius=.025,color=CYAN if i%4==0 else WHITE) for i in range(90)])
        self.play(FadeIn(stars,lag_ratio=.006),run_time=1)
        title=VGroup(Text("WHAT IF PHYSICS",font_size=58,weight=HEAVY,color=WHITE),Text("FINALLY MADE SENSE?",font_size=58,weight=HEAVY,color=CYAN)).arrange(DOWN,buff=.16)
        self.play(FadeIn(title,shift=.35*UP,scale=.92),run_time=1.1)
        self.wait(3.8)
        self.play(FadeOut(title),FadeOut(stars),run_time=.6)
        self.wait(1.0)

class Teaser02Motion(Scene):
    def construct(self):
        self.camera.background_color=BG
        heading=Text("DON'T JUST MEMORISE MOTION.",font_size=34,color=WHITE,weight=BOLD).to_edge(UP,buff=.55)
        self.play(FadeIn(heading),run_time=.6)
        track=Line(LEFT*5.4,RIGHT*5.4,color=MUTED,stroke_width=3).shift(DOWN*.5)
        ball=Dot(LEFT*5+DOWN*.5,radius=.22,color=GOLD); trail=TracedPath(ball.get_center,stroke_color=CYAN,stroke_width=5)
        self.add(track,trail,ball)
        self.play(ball.animate.move_to(RIGHT*4.8+DOWN*.5),run_time=2.5,rate_func=linear)
        arrow=Arrow(LEFT*1.4+UP*.6,RIGHT*2.2+UP*.6,color=CYAN,stroke_width=7,buff=0)
        eq=MathTex(r"\\vec F=m\\vec a",color=WHITE).scale(1.25).move_to(DOWN*2)
        vel=MathTex(r"\\vec v",color=GOLD).scale(1.2).next_to(arrow,UP)
        self.play(GrowArrow(arrow),FadeIn(vel),Write(eq),run_time=1)
        self.wait(2.3)
        self.play(*[FadeOut(x) for x in [heading,track,trail,ball,arrow,vel,eq]],run_time=.6)
        self.wait(.8)

class Teaser03Visual(Scene):
    def construct(self):
        self.camera.background_color=BG
        title=Text("SEE THE IDEA. FOLLOW THE LOGIC.",font_size=35,color=WHITE,weight=BOLD).to_edge(UP,buff=.55)
        self.play(FadeIn(title),run_time=.6)
        axes=Axes(x_range=[0,6,1],y_range=[-1.5,1.5,1],x_length=8.5,y_length=3,tips=False,axis_config={"color":MUTED,"stroke_width":2}).shift(DOWN*.35)
        curve=axes.plot(lambda x:.9*np.sin(1.15*x),x_range=[0,6],color=CYAN,stroke_width=6)
        dot=Dot(axes.c2p(0,0),color=GOLD,radius=.12)
        self.play(Create(axes),run_time=.7)
        self.play(Create(curve),MoveAlongPath(dot,curve),run_time=2.2,rate_func=linear)
        tags=VGroup(*[Text(t,font_size=25,color=c,weight=BOLD) for t,c in [("CONCEPTS",CYAN),("VISUAL DERIVATIONS",GOLD),("REAL JEE QUESTIONS",WHITE)]]).arrange(RIGHT,buff=.55).to_edge(DOWN,buff=.55)
        self.play(FadeIn(tags,shift=.2*UP),run_time=.7)
        self.wait(3.3)
        self.play(*[FadeOut(x) for x in [title,axes,curve,dot,tags]],run_time=.6)
        self.wait(.8)

class Teaser04Brand(Scene):
    def construct(self):
        self.camera.background_color=BG
        halo=Circle(radius=1,color=CYAN,stroke_width=3)
        o1=Ellipse(width=4,height=1.1,color=BLUE,stroke_width=4).rotate(25*DEGREES)
        o2=Ellipse(width=3.7,height=.75,color=GOLD,stroke_width=2).rotate(-28*DEGREES)
        core=Text("CM",font_size=76,weight=HEAVY,color=WHITE)
        emblem=VGroup(halo,o1,o2,core)
        self.play(Create(halo),Create(o1),Create(o2),FadeIn(core,scale=1.5),run_time=1.4)
        name=Text("CURIOMOTION",font_size=54,weight=HEAVY,color=WHITE)
        expl=Text("EXPLAINS",font_size=34,weight=BOLD,color=CYAN)
        lock=VGroup(name,expl).arrange(DOWN,buff=.04)
        self.play(emblem.animate.scale(.72).shift(UP*.65),Write(name),FadeIn(expl),run_time=1.1)
        line=Text("JEE MAIN  •  JEE ADVANCED  •  SCIENCE",font_size=22,color=GOLD,weight=BOLD).next_to(lock,DOWN,buff=.42)
        handle=Text("@curiomotionexplains",font_size=23,color=MUTED).next_to(line,DOWN,buff=.25)
        self.play(FadeIn(line),FadeIn(handle),run_time=.7)
        self.wait(5.0)
