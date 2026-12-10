# Until We Forget - persistent accessibility preferences.
default persistent.uwf_horror_effects = True
default persistent.uwf_flashing_effects = True
default persistent.uwf_reduced_motion = False
default persistent.uwf_content_warnings = True

transform uwf_motion_still:
    alpha 1.0
    xoffset 0
    yoffset 0
    zoom 1.0

label uwf_content_warning:
    if persistent.uwf_content_warnings:
        call screen uwf_content_warning_screen
    return

screen uwf_content_warning_screen():
    modal True
    zorder 100
    add Solid("#211420")
    frame:
        xalign 0.5
        yalign 0.5
        xsize 1100
        padding (55, 45)
        background Solid("#382438")
        vbox:
            spacing 25
            text "Content warning" size 48 color "#f4c9df" xalign 0.5
            text "This story contains psychological horror, grief, death, emotional distress, unsettling imagery and sudden audiovisual effects." size 32 color "#fff4f7" text_align 0.5 xalign 0.5
            text "Optional horror effects, flashes and motion can be reduced in Preferences. The story's themes and some disturbing imagery remain." size 27 color "#e5d5e8" text_align 0.5 xalign 0.5
            textbutton "Preferences" action ShowMenu("preferences") xalign 0.5
            textbutton "Continue" action Return() xalign 0.5
