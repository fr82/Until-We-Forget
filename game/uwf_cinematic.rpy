# Until We Forget
# Cinematic CG transitions

define uwf_cg_soft = Dissolve(0.6)

define uwf_cg_romantic = Dissolve(1.2)

define uwf_cg_memory = Fade(
    0.4, 0.25, 0.8, color="#FFFFFF"
)

define uwf_cg_photo = Fade(
    0.08, 0.05, 0.35, color="#FFFFFF"
)

define uwf_cg_emotional = Dissolve(1.5)

define uwf_cg_final = Fade(
    1.0, 0.5, 1.5, color="#000000"
)

transform uwf_cg_slow_zoom:
    alpha 1.0
    xalign 0.5
    yalign 0.5
    zoom 1.0
    ease 5.0 zoom 1.035
