# Shared page clock for drawings, automatic reading, and sound cues.
default persistent.pace35 = "normal"
init 15 python:
    # Keep only ochre pigment in the paper crop, including when the render is clipped.
    renpy.register_shader("pp35.sun", fragment_300="""
        float pp35_pigment = smoothstep(0.065, 0.17, gl_FragColor.r-gl_FragColor.b);
        gl_FragColor *= pp35_pigment;
    """)
    def scale35():
        return 1.32 if persistent.pace35=="slow" else 1.0
    def still35():
        return persistent.pace35=="still" or renpy.is_skipping() or renpy.in_rollback()
    # Auto only. Leave manual taps, still mode, skip and rollback untouched.
    rests65={"leaf06_65_13":3.75,"leaf06_83_3":3.6,"leaf06_185_5":3.65,
             "leaf06_208_2":3.3,"leaf06_244_9":3.15,"leaf06_262_9":2.94,
             "leaf06_262_10":2.7,"leaf06_265_3":2.5,"leaf06_268_2":2.2,
             "leaf06_268_4":2.45,"leaf06_268_6":2.7,"leaf06_268_9":2.95}
    rests65.update({"leaf06_82_2":2.60,"leaf06_86_2":3.85,"leaf06_191_2":4.05,
                    "leaf06_196_2":2.30,"leaf06_196_3":2.70,"leaf06_206_4":3.25,
                    "leaf06_237_2":3.20,"leaf06_242_3":2.80,"leaf06_243_2":2.25,
                    "leaf06_268_10":3.12})
    def advance35():
        if prior35 and not prior35():return False
        if not book_id or still35() or hold31.page!=book_id:return True
        if hold31.since65 is not None and hold31.leaf65==leaf06:
            pause65=rests65.get(leaf06,0.)
            if clock11.monotonic()-hold31.since65<pause65*scale35():return False
        if hold31.waiting65 or hold31.entered is None:return True
        n=book_ids.index(book_id)+1
        return clock11.monotonic()-hold31.entered >= waits35.get(n,0)*scale35()
    def ease35(t):
        t=max(0.,min(1.,t))
        return t*t*(3.-2.*t)
    def translucent35(target,child,alpha,xy=(0,0)):
        if alpha<=0:return
        if alpha>=1:
            target.blit(child,xy)
            return
        layer=renpy.Render(child.width,child.height)
        layer.blit(child,(0,0))
        layer.add_shader("renpy.alpha")
        layer.add_uniform("u_renpy_alpha",float(alpha))
        layer.add_uniform("u_renpy_over",1.0)
        target.blit(layer,xy)
    class Page35(Panel311):
        # Keep cuts for gesture changes. Dissolve only when the point of view changes.
        def __init__(self,n,frames,cuts,still,soft):
            super(Page35,self).__init__(book_ids[n-1],still,[])
            self.n=n
            self.parts=frames
            self.cuts=cuts
            self.soft=soft
            self.prop=None
            if n==56:
                self.prop=Transform("a34/A32_W06_03_v01.png",crop=(183,108,72,72),shader="pp35.sun")
            elif n==194:
                self.prop=Transform("season017/grasshopper_v01.png",crop=(699,154,80,62),blend="multiply",matrixcolor=BrightnessMatrix(.084))
        def visit(self):
            return self.parts+[self.rest]+([self.prop] if self.prop is not None else [])
        def render(self,width,height,st,at):
            if still35() or hold31.page!=self.page or hold31.entered is None:
                return renpy.render(self.rest,width,height,st,at)
            rate=scale35()
            # Keep the frame selector and the shader on the same sentence clock.
            t=time36(self.n)
            if t is None:return renpy.render(self.rest,width,height,st,at)
            if hold31.waiting65:renpy.redraw(self,.12)
            out=renpy.Render(1280,720)
            def draw(idx):return renpy.render(self.parts[idx],width,height,st,at)
            i=0
            while i+1<len(self.cuts) and t>=self.cuts[i+1]:i+=1
            if i>0 and self.soft and t<self.cuts[i]+self.soft:
                out.blit(draw(i-1),(0,0))
                translucent35(out,draw(i),ease35((t-self.cuts[i])/self.soft))
                renpy.redraw(self,.025)
            else:
                out.blit(draw(i),(0,0))
                if not hold31.waiting65 and i+1<len(self.cuts):renpy.redraw(self,max(.008,(self.cuts[i+1]-t)*rate))
            if self.n==56 and t<4.1:
                # The disc meets the existing horizon. Crop the submerged portion.
                u=ease35((t-.18)/3.86)
                y=round(108+231*u)
                x=round(183-14*u)
                h=min(72,337-y)
                if h>0:
                    disk=renpy.render(self.prop,72,72,st,at)
                    translucent35(out,disk.subsurface((0,0,72,h)),min(1.,(1-u)*7),(x,y))
                renpy.redraw(self,.025)
            elif self.n==194 and t<2.47:
                # One short ballistic leap between the two actors, then back into grass.
                if t>=1.44:
                    u=min(1.,(t-1.44)/.87)
                    x=round(444+320*u)
                    y=round(288-4*130*u*(1-u))
                    translucent35(out,renpy.render(self.prop,80,62,st,at),ease35(u*8)*ease35((1-u)*8),(x,y))
                    renpy.redraw(self,.017)
                else:renpy.redraw(self,(1.44-t)*rate)
            return out
    def frames35(n,seq,frames):
        times=[t for t,sh in seq]
        softened={14:.24,15:.25,17:.2,18:.2,19:.19,21:.19,23:.28,134:.24,136:.24,139:.28,151:.16,153:.17,159:.25,193:.24,199:.28,200:.35,203:.32,212:.15,213:.16,215:.16,218:.32,232:.33,235:.24,236:.36,237:.52,238:.44,240:.2,242:.2,258:.12}
        if n==194:
            # Retain the two seated poses and use the old painted insect as a separate prop.
            frames=frames[:2]
            times=[0,.86]
        if n==134:times=[0,.34]
        if n==196:times=[0,.91,1.92]
        if n==216:times=[0,.51,1.42]
        if n==235:times=[0,1.63]
        if n==236:times=[0,1.62]
        if n==237:times=[0,2.03]
        if n==242:times=[0,1.11,2.21]
        if n==258:times=[0,.73,1.82]
        waits35[n]=max(waits35.get(n,0),times[-1]+softened.get(n,0)+.58)
        return Page35(n,frames,times,final34[book_ids[n-1]],softened.get(n,0))
    waits35={3:1.9,56:4.28,58:2.9,66:1.4,78:3.62,86:3.62,163:1.9,180:2.7,194:2.69,201:2.7,208:3.,214:1.58,242:3.96,253:1.88,257:1.4,271:2.9,272:3.0,279:3.4,282:4.}
init 90 python:
    prior35=config.afm_callback
    config.afm_callback=advance35
