# Approved exports only. Missing sprites stay invisible.
init -2 python:
    def art_slot(path, background):
        if renpy.loadable(path):
            return Transform(path, xysize=(1280,720), fit="contain") if background else Image(path)
        return Transform("images/cover.png", xysize=(1280,720), fit="cover") if background else Null()

image bg title = art_slot("images/backgrounds/bg_title.png", True)
image bg desk = art_slot("images/backgrounds/bg_desk.png", True)
image bg forest = art_slot("images/backgrounds/bg_forest.png", True)
image bg shape = art_slot("images/backgrounds/bg_shape.png", True)
image bg drawing = art_slot("images/backgrounds/bg_drawing.png", True)
image bg dunes = art_slot("images/backgrounds/bg_dunes.png", True)
image bg dawn = art_slot("images/backgrounds/bg_dawn.png", True)
image bg wing = art_slot("images/backgrounds/bg_wing.png", True)
image bg tools = art_slot("images/backgrounds/bg_tools.png", True)
image bg planet = art_slot("images/backgrounds/bg_planet.png", True)
image bg sprout = art_slot("images/backgrounds/bg_sprout.png", True)
image bg sunset = art_slot("images/backgrounds/bg_sunset.png", True)
image bg garden = art_slot("images/backgrounds/bg_garden.png", True)
image bg dome = art_slot("images/backgrounds/bg_dome.png", True)
image bg wheat = art_slot("images/backgrounds/bg_wheat.png", True)
image prince calm = art_slot("images/characters/prince/prince_calm.png", False)
image prince smile = art_slot("images/characters/prince/prince_smile.png", False)
image prince joy = art_slot("images/characters/prince/prince_joy.png", False)
image prince surprise = art_slot("images/characters/prince/prince_surprise.png", False)
image prince sad = art_slot("images/characters/prince/prince_sad.png", False)
image prince puzzled = art_slot("images/characters/prince/prince_puzzled.png", False)
image prince thinking = art_slot("images/characters/prince/prince_thinking.png", False)
image prince closed = art_slot("images/characters/prince/prince_closed.png", False)
image prince profile = art_slot("images/characters/prince/prince_profile.png", False)
image prince seated = art_slot("images/characters/prince/prince_seated.png", False)
image prince back = art_slot("images/characters/prince/prince_back.png", False)
image pilot calm = art_slot("images/characters/pilot/pilot_calm.png", False)
image pilot tired = art_slot("images/characters/pilot/pilot_tired.png", False)
image pilot surprise = art_slot("images/characters/pilot/pilot_surprise.png", False)
image pilot confused = art_slot("images/characters/pilot/pilot_confused.png", False)
image pilot worried = art_slot("images/characters/pilot/pilot_worried.png", False)
image pilot smile = art_slot("images/characters/pilot/pilot_smile.png", False)
image fox calm = art_slot("images/characters/fox/fox_calm.png", False)
image fox curious = art_slot("images/characters/fox/fox_curious.png", False)
image fox smile = art_slot("images/characters/fox/fox_smile.png", False)
image fox serious = art_slot("images/characters/fox/fox_serious.png", False)
image fox closed = art_slot("images/characters/fox/fox_closed.png", False)
image rose bud = art_slot("images/characters/rose/rose_bud.png", False)
image rose bloom = art_slot("images/characters/rose/rose_bloom.png", False)
image rose proud = art_slot("images/characters/rose/rose_proud.png", False)
image rose shy = art_slot("images/characters/rose/rose_shy.png", False)
image rose droop = art_slot("images/characters/rose/rose_droop.png", False)

# Foot origin (360,680). Close view deliberately extends below the dialogue.
transform art_place(cx=640, scale=0.60):
    anchor (0.5, 0.0)
    pos (cx, 16)
    zoom scale

define art_blend = Dissolve(.25)

