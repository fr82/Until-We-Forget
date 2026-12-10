
# ==========================================
# UNTIL WE FORGET
# Startup Splashscreen
# ==========================================

image uwf_splash = Transform(
    "images/backgrounds/splashscreen.png",
    size=(1920, 1080)
)


label splashscreen:

    scene black
    with None

    show uwf_splash
    with Dissolve(0.8)

    pause 2.0

    scene black
    with Dissolve(0.8)

    return
