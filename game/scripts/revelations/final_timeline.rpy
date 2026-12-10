# Until We Forget - Unlockable final timeline.
# Entry point to be connected to the replay menu in Step 7.18.
init python:
    def uwf_final_timeline_available():
        return (uwf_all_routes_completed()
                and uwf_has_required_memories(tuple(mid for mid in UWF_TRUTH_REQUIREMENTS
                    if mid not in ("yuna_name", "yuna_memory", "simulation_origin", "first_loop")))
                and uwf_has_memory("missing_person")
                and uwf_has_memory("impossible_date"))

label uwf_final_timeline:
    call uwf_content_warning from _call_uwf_content_warning_2
    if not uwf_final_timeline_available() or playthrough_completed:
        centered "The final timeline is not available in this playthrough."
        return
    $ uwf_unlock_route()
    $ uwf_set_flag("final_timeline", True)
    $ uwf_set_chapter(10)
    $ uwf_set_day(308)
    $ uwf_set_scene("remember_everyone")
    scene black
    with fade
    centered "Remember."
    scene bg clubroom_sunset
    with fade
    play music audio.yuna_theme fadein 2.0 fadeout 1.0 if_changed
    "This time, I didn't count the chairs. I knew how many there should be."
    show hana neutral at sprite_center
    with dissolve
    h "You look like you've remembered something important."
    "A rooftop. A promise. A farewell that should never have needed repeating."
    hide hana
    show reina neutral at sprite_center
    with dissolve
    r "Then perhaps we should stop looking for the same answers."
    "A library. A set of impossible records. A truth we couldn't prove alone."
    hide reina
    show aiko happy at sprite_center
    with dissolve
    a "Hey. Don't forget the rest of us, okay?"
    "A photograph. A missing voice. A smile I refused to forget."
    hide aiko
    show miyu neutral at sprite_center
    with dissolve
    m "A different story this time?"
    "A manuscript. A dream. All the endings that had brought me here."
    mc "A different ending."
    hide miyu
    with dissolve
    $ uwf_discover_yuna()
    scene cg yuna_memory
    if horror_effects_enabled and persistent.uwf_horror_effects and persistent.uwf_flashing_effects:
        with uwf_cg_memory
    else:
        with uwf_cg_emotional
    $ uwf_unlock_cg("yuna_memory")
    $ uwf_remember_yuna()
    mc "Yuna Amamiya."
    "For the first time, remembering her didn't feel like finding a stranger."
    "I remembered the girl who had brought us together."
    $ uwf_set_flag("chapter_10_completed", True)
    stop music fadeout 2.0
    jump uwf_chapter_11
