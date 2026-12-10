# Until We Forget - optional visual corruption overlay.
# No new assets, persistent state or gameplay changes.

transform uwf_distortion_drift:
    alpha 0.0
    linear 0.18 alpha 0.65
    linear 0.22 alpha 0.35
    linear 0.20 alpha 0.0

screen uwf_distortion_overlay():
    zorder 90
    fixed:
        at uwf_distortion_drift
        add Solid("#45354b30")
        add Solid("#89758f40") xpos 0 ypos 210 xsize 1920 ysize 9
        add Solid("#29233370") xpos 0 ypos 465 xsize 1920 ysize 23
        add Solid("#89758f35") xpos 0 ypos 740 xsize 1920 ysize 5

label uwf_visual_distortion:
    if horror_effects_enabled and persistent.uwf_horror_effects and not persistent.uwf_reduced_motion:
        show screen uwf_distortion_overlay
        $ renpy.pause(0.6)
        hide screen uwf_distortion_overlay
    return
