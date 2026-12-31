
#-----------------------------------------------
# UNTIL WE FORGET
# Character Definitions, Sprites and Animations
#-----------------------------------------------


#-----------------------------------------------
# PLAYER VARIABLES
#-----------------------------------------------

default player_name = "You"


#-----------------------------------------------
# DIALOGUE SOUND PREFERENCES
#-----------------------------------------------

default persistent.dialogue_sounds = True


# ==========================================
# DIALOGUE SOUND CALLBACK
# ==========================================

init python:

    def dialogue_sound_callback(event, interact=True, **kwargs):

        if not interact:
            return

        if event == "show_done":

            if persistent.dialogue_sounds:
                renpy.music.play(
                    audio.text_blip,
                    channel="dialogue",
                    loop=False
                )

        elif event == "end":

            renpy.music.stop(
                channel="dialogue"
            )


# ==========================================
# CHARACTER DIALOGUE DEFINITIONS
# ==========================================

define h = Character(
    "Hana",
    color="#e899ae",
    image="hana",
    callback=dialogue_sound_callback
)

define r = Character(
    "Reina",
    color="#aabce8",
    image="reina",
    callback=dialogue_sound_callback
)

define a = Character(
    "Aiko",
    color="#f49ac2",
    image="aiko",
    callback=dialogue_sound_callback
)

define m = Character(
    "Miyu",
    color="#b69ae8",
    image="miyu",
    callback=dialogue_sound_callback
)

define y = Character(
    "Yuna",
    color="#b5d9cf",
    callback=dialogue_sound_callback
)

define mc = Character(
    "player_name",
    dynamic=True,
    color="#ffffff",
    callback=dialogue_sound_callback
)

define unknown = Character(
    "???",
    color="#999999",
    callback=dialogue_sound_callback
)

define system_voice = Character(
    "SYSTEM",
    color="#ff5555",
    what_color="#ff7777",
    what_prefix="[[ ",
    what_suffix=" ]"
)

define corrupted_voice = Character(
    "???",
    color="#ff4444",
    what_color="#ff8888",
    what_slow_cps=15
)


# ==========================================
# HANA MIZUKI - SPRITES
# ==========================================

image hana neutral = "images/characters/hana/hana_neutral.png"
image hana happy = "images/characters/hana/hana_happy.png"
image hana laughing = "images/characters/hana/hana_laughing.png"
image hana blushing = "images/characters/hana/hana_blushing.png"
image hana embarrassed = "images/characters/hana/hana_embarrassed.png"
image hana angry = "images/characters/hana/hana_angry.png"
image hana sad = "images/characters/hana/hana_sad.png"
image hana crying = "images/characters/hana/hana_crying.png"
image hana scared = "images/characters/hana/hana_scared.png"
image hana shocked = "images/characters/hana/hana_shocked.png"
image hana corrupted = "images/characters/hana/hana_corrupted.png"
image hana corrupted2 = "images/characters/hana/hana_corrupted2.png"
image hana empty = "images/characters/hana/hana_empty.png"


# ==========================================
# REINA SHIROGANE - SPRITES
# ==========================================

image reina neutral = "images/characters/reina/reina_neutral.png"
image reina happy = "images/characters/reina/reina_happy.png"
image reina laughing = "images/characters/reina/reina_laughing.png"
image reina blushing = "images/characters/reina/reina_blushing.png"
image reina embarrassed = "images/characters/reina/reina_embarrassed.png"
image reina angry = "images/characters/reina/reina_angry.png"
image reina sad = "images/characters/reina/reina_sad.png"
image reina crying = "images/characters/reina/reina_crying.png"
image reina scared = "images/characters/reina/reina_scared.png"
image reina shocked = "images/characters/reina/reina_shocked.png"
image reina corrupted = "images/characters/reina/reina_corrupted.png"
image reina corrupted2 = "images/characters/reina/reina_corrupted2.png"
image reina empty = "images/characters/reina/reina_empty.png"


# ==========================================
# AIKO - SPRITES
# ==========================================

image aiko neutral = "images/characters/aiko/aiko_neutral.png"
image aiko happy = "images/characters/aiko/aiko_happy.png"
image aiko laughing = "images/characters/aiko/aiko_laughing.png"
image aiko blushing = "images/characters/aiko/aiko_blushing.png"
image aiko embarrassed = "images/characters/aiko/aiko_embarrassed.png"
image aiko angry = "images/characters/aiko/aiko_angry.png"
image aiko sad = "images/characters/aiko/aiko_sad.png"
image aiko crying = "images/characters/aiko/aiko_crying.png"
image aiko scared = "images/characters/aiko/aiko_scared.png"
image aiko shocked = "images/characters/aiko/aiko_shocked.png"
image aiko corrupted = "images/characters/aiko/aiko_corrupted.png"
image aiko corrupted2 = "images/characters/aiko/aiko_corrupted2.png"
image aiko empty = "images/characters/aiko/aiko_empty.png"


# ==========================================
# MIYU - SPRITES
# ==========================================

image miyu neutral = "images/characters/miyu/miyu_neutral.png"
image miyu happy = "images/characters/miyu/miyu_happy.png"
image miyu laughing = "images/characters/miyu/miyu_laughing.png"
image miyu blushing = "images/characters/miyu/miyu_blushing.png"
image miyu embarrassed = "images/characters/miyu/miyu_embarrassed.png"
image miyu angry = "images/characters/miyu/miyu_angry.png"
image miyu sad = "images/characters/miyu/miyu_sad.png"
image miyu crying = "images/characters/miyu/miyu_crying.png"
image miyu scared = "images/characters/miyu/miyu_scared.png"
image miyu shocked = "images/characters/miyu/miyu_shocked.png"
image miyu corrupted = "images/characters/miyu/miyu_corrupted.png"
image miyu corrupted2 = "images/characters/miyu/miyu_corrupted2.png"
image miyu empty = "images/characters/miyu/miyu_empty.png"


# ==========================================
# CHARACTER POSITIONING
# ==========================================

# Single character.

transform sprite_center:
    xalign 0.5
    yalign 1.0
    ysize 1080
    fit "contain"


# Two characters.

transform sprite_left:
    xalign 0.2
    yalign 1.0
    ysize 1080
    fit "contain"

transform sprite_right:
    xalign 0.8
    yalign 1.0
    ysize 1080
    fit "contain"


# Three characters.

transform sprite_three_left:
    xalign 0.05
    yalign 1.0
    ysize 1000
    fit "contain"

transform sprite_three_center:
    xalign 0.5
    yalign 1.0
    ysize 1000
    fit "contain"

transform sprite_three_right:
    xalign 0.95
    yalign 1.0
    ysize 1000
    fit "contain"


# Four characters.

transform sprite_four_1:
    xalign 0.0
    yalign 1.0
    ysize 950
    fit "contain"

transform sprite_four_2:
    xalign 0.33
    yalign 1.0
    ysize 950
    fit "contain"

transform sprite_four_3:
    xalign 0.67
    yalign 1.0
    ysize 950
    fit "contain"

transform sprite_four_4:
    xalign 1.0
    yalign 1.0
    ysize 950
    fit "contain"


# ==========================================
# CHARACTER ENTRANCE AND EXIT ANIMATIONS
# ==========================================

transform sprite_entrance:
    alpha 1.0
    linear 0.4 alpha 1.0

transform sprite_slide_left:
    alpha 1.0
    xoffset -100
    easeout 0.4 xoffset 0 alpha 1.0

transform sprite_slide_right:
    alpha 1.0
    xoffset 100
    easeout 0.4 xoffset 0 alpha 1.0

transform sprite_exit:
    alpha 1.0
    linear 0.4 alpha 0.0


# ==========================================
# EMOTIONAL ANIMATIONS
# ==========================================

transform sprite_shake:
    alpha 1.0
    xoffset 0
    linear 0.04 xoffset -10
    linear 0.04 xoffset 10
    linear 0.04 xoffset -10
    linear 0.04 xoffset 10
    linear 0.04 xoffset 0

transform sprite_bounce:
    alpha 1.0
    yoffset 0
    easeout 0.15 yoffset -25
    easein 0.15 yoffset 0

transform sprite_nod:
    alpha 1.0
    yoffset 0
    ease 0.15 yoffset 12
    ease 0.15 yoffset 0

transform sprite_sad:
    alpha 1.0
    yoffset 0
    ease 0.5 yoffset 15

transform sprite_recover:
    alpha 1.0
    yoffset 15
    ease 0.5 yoffset 0


# ==========================================
# CHARACTER FOCUS
# ==========================================

transform sprite_active:
    linear 0.2 matrixcolor BrightnessMatrix(0.0)

transform sprite_inactive:
    linear 0.2 matrixcolor BrightnessMatrix(-0.20)


# ==========================================
# PSYCHOLOGICAL HORROR ANIMATIONS
# ==========================================

transform sprite_glitch:
    xoffset 0
    alpha 1.0
    linear 0.03 xoffset -20 alpha 0.7
    linear 0.03 xoffset 15 alpha 1.0
    linear 0.03 xoffset -8 alpha 0.5
    linear 0.03 xoffset 0 alpha 1.0

transform sprite_glitch_heavy:
    xoffset 0
    yoffset 0
    alpha 1.0
    linear 0.03 xoffset -35 yoffset 5 alpha 0.5
    linear 0.03 xoffset 30 yoffset -5 alpha 1.0
    linear 0.03 xoffset -20 yoffset 10 alpha 0.3
    linear 0.03 xoffset 15 yoffset -10 alpha 0.8
    linear 0.03 xoffset 0 yoffset 0 alpha 1.0

transform sprite_flicker:
    alpha 1.0
    pause 0.12
    alpha 0.2
    pause 0.05
    alpha 1.0
    pause 0.08
    alpha 0.0
    pause 0.04
    alpha 1.0

transform sprite_disappear:
    alpha 1.0
    linear 0.1 alpha 0.3
    linear 0.1 alpha 0.9
    linear 0.1 alpha 0.2
    linear 0.1 alpha 0.6
    linear 0.8 alpha 0.0

transform sprite_ghost:
    alpha 0.35

transform sprite_shadow:
    matrixcolor BrightnessMatrix(-1.0)
