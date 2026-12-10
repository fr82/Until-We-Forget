# Until We Forget - Beautiful Lie
label uwf_false_ending:
    $ uwf_set_scene("beautiful_lie")
    stop ambience fadeout 1.0
    scene bg void
    with fade
    play music audio.sadness fadein 2.0 fadeout 1.0 if_changed
    mc "Please. Give us another beginning."
    system_voice "Request received."
    if simulation_discovered:
        system_voice "Protective reconstruction will resume."
        system_voice "Distressing memories will be suppressed within the environment."
    else:
        system_voice "Restoring stable environment."
    mc "I just want everyone to be happy."
    "I thought of the clubroom on a summer afternoon, before any of us had begun asking questions."
    mc "Can we have that again?"
    system_voice "Restoration available."
    if yuna_remembered:
        "For a moment, I remembered Yuna. I knew what I was asking the world to take away."
        "I tried to hold on to the sound of her laughter for just a little longer."
        "I knew that when I opened my eyes, I might not even know what I had lost."
    "I closed my eyes."
    stop music fadeout 2.0
    scene black
    with Dissolve(2.0)
    centered "Monday, April 6."
    scene bg bedroom_morning
    with fade
    play music audio.morning fadein 2.0 fadeout 1.0 if_changed
    "I wonder how many mornings I've forgotten."
    "Not the important ones. Birthdays, holidays, special occasions."
    "Just the ordinary mornings."
    "The sunlight was warm. My uniform was hanging exactly where I had left it."
    "I had the strange feeling that I had been worried about something."
    "Whatever it was, it could wait."
    play sound audio.phone_notification
    h "Good morning! Are you awake yet?"
    h "Don't forget we're walking together today!"
    mc "I'll be ready in a minute!"
    scene bg clubroom
    with fade
    play music audio.clubroom fadeout 1.0 fadein 1.0 if_changed
    "That afternoon, everything felt exactly as it should."
    show aiko happy at sprite_center
    a "Come on! Group photo! Everyone squeeze together!"
    hide aiko
    show reina neutral at sprite_center
    r "You took one less than five minutes ago."
    hide reina
    show hana happy at sprite_center
    h "One more won't hurt."
    hide hana
    show aiko laughing at sprite_center
    a "Exactly! Now pretend you actually like each other."
    mc "Is that an instruction specifically for Reina?"
    hide aiko
    show reina neutral at sprite_center
    r "I am reconsidering my participation."
    "We laughed."
    scene cg group_photo
    with uwf_cg_soft
    play sound audio.camera_shutter
    $ uwf_unlock_cg("group_photo")
    "Everyone was smiling."
    "There was nothing wrong with this picture."
    "I looked at it for a little longer than I needed to."
    "Five smiling faces. I could not imagine wanting anything else."
    scene bg clubroom_sunset
    with fade
    show miyu neutral at sprite_center
    m "Haruto?"
    mc "Hmm?"
    m "Are you happy?"
    mc "Of course I am."
    show miyu sad at sprite_center
    m "I see."
    mc "Why do you ask?"
    m "No particular reason."
    "She closed her notebook without showing me what she had written."
    "My eyes wandered to the sixth chair."
    "It was empty. I couldn't think of anyone who might sit there."
    "I almost suggested putting it away."
    "Instead, I left it where it was."
    hide miyu
    show hana happy at sprite_center
    h "See you tomorrow, Haruto!"
    mc "See you tomorrow."
    "Outside, the evening sunlight fell across the courtyard."
    "I hoped tomorrow would be exactly like today."
    stop music fadeout 2.0
    scene black
    with Dissolve(2.0)
    h "See you tomorrow, Haruto!"
    pause 1.0
    h "See you tomorrow, Haruto!"
    if not uwf_complete_ending("beautiful_lie"):
        centered "Ending completion was not recorded. Please load a save before the final decision."
        return
    $ uwf_archive_timeline("player_choice")
    $ renpy.save_persistent()
    call uwf_ending_title("beautiful_lie") from _call_uwf_ending_title_3
    call uwf_character_credits from _call_uwf_character_credits_3
    return
