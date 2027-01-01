# A23 • Two stage studies. All props live in the existing window's upper field.
init python:
    import math as math23
    class Sky23(renpy.Displayable):
        def __init__(self, cue, **kwargs):
            super(Sky23, self).__init__(**kwargs)
            self.cue = cue
        def render(self, width, height, st, at):
            r = renpy.Render(1280, 426)
            canvas = r.canvas()
            k = self.cue
            moving = not still35() and not renpy.is_skipping() and not renpy.in_rollback()
            t = st if moving else 12.0
            if k in (125,126,127,128,132):
                # Wick stays inside the glass. Vary its tip and the amber wash, never the whole page.
                glow=.8+.11*math23.sin(3.2*t)+.06*math23.sin(7*t)
                for i in range(6,0,-1):
                    canvas.circle((245,188,57,int((18-2*i)*glow)),(346,107),4+i*3)
                tip=346+int(1.8*math23.sin(4*t))
                canvas.polygon((223,140,39,180), [(342,113),(343,108),(tip,99),(348,106),(350,112),(347,115)])
                canvas.polygon((255,244,184,232), [(344,113),(346,107),(349,113),(347,115)])
            if 261<=k<=265:
                # Repeated points of light echo the small gold star already painted on the paper.
                stars = [(457,114,7),(840,80,9),(390,228,5),(1031,146,5),(636,66,5),(138,250,4),(737,188,4)]
                count = (0,1,3,7,7)[k-261]
                for i,(x,y,h) in enumerate(stars[:count]):
                    phase = min(1., max(0., (t-.28*max(0,i-(3 if k==264 else 1)))*1.35))
                    alpha = int(phase*(147+41*math23.sin(1.47*t+2.41*i)))
                    canvas.polygon((246,193,91,alpha),[(x,y-h),(x+2,y-2),(x+h-1,y),(x+2,y+1),(x,y+h+1),(x-2,y+2),(x-h+1,y),(x-2,y-1)])
            if moving:
                renpy.redraw(self, .075)
            return r

screen stage23():
    if book_id and book_id not in final34 and not renpy.get_screen("study_card"):
        $ k23 = {'ch14_s01_p003': 125, 'ch14_s01_p004': 126, 'ch14_s01_p005': 127, 'ch14_s02_p001': 128, 'ch14_s02_p005': 132, 'ch26_s02_p004': 262, 'ch26_s02_p005': 263, 'ch26_s02_p006': 264, 'ch26_s02_p007': 265}.get(book_id)
        if k23 and (k23 not in (125,126) or plate_ids.get(book_id)=="EX02-041") and not (k23==127 and plate_ids.get(book_id)=="RET-127") and (k23 < 260 or renpy.loadable("plates/A23-dusk.png")):
            add Sky23(k23) id "sky23" pos (0,0)

