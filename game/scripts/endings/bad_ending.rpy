# Until We Forget - System Failure
label uwf_bad_ending:
    $ uwf_set_scene("system_failure")
    $ uwf_begin_collapse(force=True)
    stop ambience fadeout 1.0
    scene bg classroom_corrupted
    with fade
    play music audio.bad_ending fadein 2.0 fadeout 1.0 if_changed
    "The classroom was empty. I tried to remember the faces that belonged to each desk."
    "Hana. Reina. Aiko. Miyu."
    "The names were becoming harder to hold on to."
    "I counted the desks. There were enough for an entire class, yet I could only remember four people."
    "On the board, someone had written the date of our graduation."
    "I looked down at my hands. When I looked back, the board was blank."
    mc "Where is everyone?"
    system_voice "Memory integrity failure."
    mc "I can't keep doing this."
    system_voice "Corrective reconstruction required."
    mc "Can you bring them back?"
    system_voice "Reconstruction in progress."
    "I waited for footsteps in the corridor. None came."
    if current_route == "hana":
        show hana corrupted at sprite_center
        h "Haruto? Can you still hear me?"
    elif current_route == "reina":
        show reina corrupted at sprite_center
        r "Something is overwriting the records."
    elif current_route == "aiko":
        show aiko corrupted at sprite_center
        a "Please tell me you can still see me."
    elif current_route == "miyu":
        show miyu corrupted at sprite_center
        m "The pages are disappearing."
    "I reached out, but the room dissolved before I could move."
    "I could still remember the sound of laughter in the clubroom, but not who had been laughing."
    "I tried to picture the table. The chairs. The afternoon light."
    "Each detail vanished as soon as I thought of the next."
    scene cg world_collapse
    with Dissolve(2.0)
    $ uwf_unlock_cg("world_collapse")
    play sound audio.reality_shatter
    system_voice "Environment integrity critical."
    scene bg void
    with Dissolve(2.0)
    stop music fadeout 2.0
    if yuna_remembered:
        "Somewhere in the darkness, I heard Yuna's voice."
    else:
        "Somewhere in the darkness, I heard an unfamiliar girl's voice."
    "Not again..."
    mc "Wait."
    mc "Who are you?"
    "There was no answer."
    "I tried to remember whether I had asked that question before."
    scene black
    with dissolve
    system_voice "Restoring initial state."
    "For an instant, I thought I heard the school bell."
    "It sounded like the beginning of an ordinary day."
    "I couldn't remember what I had wanted to say."
    if not uwf_complete_ending("system_failure"):
        centered "Ending completion was not recorded. Please load a save before the final decision."
        return
    $ uwf_archive_timeline("simulation_collapse")
    $ renpy.save_persistent()
    call uwf_ending_title("system_failure") from _call_uwf_ending_title
    call uwf_character_credits from _call_uwf_character_credits
    return
