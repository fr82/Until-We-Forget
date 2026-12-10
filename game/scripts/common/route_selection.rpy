# Until We Forget — Common route selection
label uwf_route_selection:
    $ uwf_set_scene("route_selection")
    scene bg bedroom
    with fade
    play music audio.night fadein 1.5 fadeout 1.0 if_changed
    play ambience audio.room_tone fadein 1.0 fadeout 0.8 if_changed
    "That evening, I lay on my bed, watching the light disappear from the ceiling."
    "For once, there was no homework waiting for me tomorrow."
    "My phone was beside me. The club's group chat had been unusually busy."
    "Aiko had sent twelve photographs of the celebration. Reina had corrected three of her captions."
    "Hana had reminded everyone to drink enough water. Miyu had sent a picture of a book she was reading."
    "I smiled as I scrolled through the messages."
    "Somewhere between April and July, these people had become an important part of my life."
    if route_locked:
        jump uwf_route_dispatch
    if not uwf_get_eligible_routes():
        jump uwf_no_romantic_route
    "There was someone I particularly wanted to see again."
    "Someone I wanted to get to know beyond the walls of the clubroom."
    $ uwf_request_checkpoint()
    menu:
        "Who did I want to spend more time with?"
        "Hana — spend a quiet afternoon together." if uwf_is_route_eligible("hana"):
            $ uwf_record_choice("romantic_route", "hana")
            $ uwf_lock_route("hana")
            mc "Maybe Hana would like to go somewhere together."
            "I opened our conversation and began typing."
            play sound audio.phone_notification
            h "I'd love to! Let me know when you're free."
            "Her reply arrived before I'd even put my phone down."
        "Reina — arrange a study session together." if uwf_is_route_eligible("reina"):
            $ uwf_record_choice("romantic_route", "reina")
            $ uwf_lock_route("reina")
            mc "I wonder if Reina has any plans for the holidays."
            "I sent her a message suggesting we meet at the library."
            play sound audio.phone_notification
            r "Studying during the holidays? Finally, a sensible suggestion."
            r "Saturday works for me."
        "Aiko — help with her summer photo project." if uwf_is_route_eligible("aiko"):
            $ uwf_record_choice("romantic_route", "aiko")
            $ uwf_lock_route("aiko")
            mc "I should ask Aiko about that bucket list."
            "I sent her a message."
            play sound audio.phone_notification
            a "YES! Assistant photographer reporting for duty?"
            mc "I really need to negotiate a salary."
        "Miyu — share a quiet reading afternoon." if uwf_is_route_eligible("miyu"):
            $ uwf_record_choice("romantic_route", "miyu")
            $ uwf_lock_route("miyu")
            mc "Maybe Miyu would enjoy some company."
            "I asked whether she'd like to meet during the holidays."
            play sound audio.phone_notification
            m "That would be lovely. I'll bring something for you to read."
    "I set my phone down. For the first time that evening, I was looking forward to the days ahead."
    jump uwf_route_dispatch

label uwf_route_dispatch:
    stop music fadeout 1.5
    stop ambience fadeout 1.0
    scene black
    with fade
    if not route_locked or current_route not in UWF_CHARACTERS:
        jump uwf_no_romantic_route
    $ uwf_set_flag("common_route_completed", True)
    $ uwf_set_scene("route_locked_" + current_route)
    if current_route == "hana" and renpy.has_label("uwf_hana_route"):
        jump expression "uwf_hana_route"
    elif current_route == "reina" and renpy.has_label("uwf_reina_route"):
        jump expression "uwf_reina_route"
    elif current_route == "aiko" and renpy.has_label("uwf_aiko_route"):
        jump expression "uwf_aiko_route"
    elif current_route == "miyu" and renpy.has_label("uwf_miyu_route"):
        jump expression "uwf_miyu_route"
    # Temporary development checkpoint. Does not award an ending.
    $ uwf_route_display_name = UWF_CHARACTER_NAMES[current_route]
    centered "[uwf_route_display_name]'s route selected.\n\nEnd of the common route."
    return

label uwf_no_romantic_route:
    $ uwf_set_scene("no_romantic_route")
    $ uwf_set_flag("common_route_completed", True)
    $ uwf_set_flag("no_romantic_route", True)
    $ uwf_record_choice("romantic_route", "none")
    "I opened the group chat, typed a message wishing everyone a good summer, and put my phone away."
    "There was always next term."
    "For some reason, that thought didn't make me feel any better."
    stop music fadeout 2.0
    stop ambience fadeout 1.0
    scene black
    with fade
    if renpy.has_label("uwf_bad_ending"):
        $ uwf_set_final_choice("give_up")
        jump expression "uwf_bad_ending"
    centered "End of the common route.\n\nNo romantic route unlocked."
    return
