from manim import *
class Boyle(Scene):
 def construct(self):
  self.camera.background_color='#102E40'
  def label(t,x,y,size=31,c=WHITE):
   return Text(t,font='DejaVu Sans',font_size=size,color=c).move_to([x,y,0])
  self.add(label('¿Qué cambia al comprimir un gas?',0,3.28,40),label('Temperatura y cantidad de gas constantes',0,2.52,24,'#9FDCD6'))
  v=ValueTracker(60)
  def piston():
   h=v.get_value()/15
   return VGroup(Rectangle(width=2.94,height=h,fill_color='#2BACAA',fill_opacity=.82,stroke_width=0).move_to([-3.6,-2+h/2,0]),Line([-3.6,-2+h,0],[-3.6,2.15,0],color=GREY_B,stroke_width=13),Line([-5.1,-2+h,0],[-2.1,-2+h,0],color='#FFAB61',stroke_width=17))
  self.add(always_redraw(piston),VMobject().set_points_as_corners([[-5.1,2.15,0],[-5.1,-2,0],[-2.1,-2,0],[-2.1,2.15,0]]))
  self.add(label('Volumen',2.2,1.6,24),label('Presión absoluta',2.2,-.42,24))
  self.add(always_redraw(lambda:label(f'{v.get_value():.1f} mL'.replace('.',','),2.2,.85,42,'#7DE1CC')),always_redraw(lambda:label(f'{6000/v.get_value():.1f} kPa'.replace('.',','),2.2,-1.23,42,'#FFAB61')))
  self.wait(2)
  self.play(v.animate.set_value(30),run_time=4)
  self.play(FadeIn(label('La mitad del volumen, el doble de presión.',0,-3,30)))
  self.wait(3)
