# Until We Forget - Aiko: One Last Smile
label uwf_aiko_ending:
    $ uwf_set_scene("aiko_farewell")
    scene bg courtyard_sunset
    with fade
    play music audio.farewell fadein 2.0 fadeout 1.0 if_changed
    show aiko happy at sprite_center
    with dissolve
    a "Okay! One last picture. No complaints."
    mc "I thought your camera was broken."
    a "Then we'll pretend. I'm very good at pretending."
    show aiko sad at sprite_center
    with Dissolve(0.4)
    a "Actually, I'm tired of pretending."
    "She reached for the little rabbit charm on her bag."
    a "Remember how long it took you to win this?"
    mc "The machine was clearly rigged."
    a "Obviously. Nothing to do with your aim."
    "She smiled, then let the charm rest in her palm."
    a "I used to think the best pictures were the ones where everyone looked happy."
    a "But my favourite ones of you are usually the ones where you're not ready."
    mc "That's a worrying collection."
    a "It's a very good collection."
    a "I'm scared, Haruto."
    mc "So am I."
    a "Good. At least I'm not the only one."
    mc "You don't have to smile for me."
    a "I know. This one's because I want to."
    a "If you forget what I looked like, that's okay."
    mc "I don't want to."
    a "I know. But don't spend your whole life trying to take the same picture again."
    a "Go somewhere new. Take terrible photos. Let people take terrible photos of you."
    mc "Even if I'm not smiling?"
    a "Especially then. That's still you."
    "She tucked the rabbit charm back against her bag."
    a "I'm glad I got to be myself with you."
    scene cg aiko_disappearing
    with uwf_cg_emotional
    $ uwf_unlock_cg("aiko_disappearing")
    a "Come closer. You're ruining the photograph."
    mc "I love you, Aiko."
    a "Love you too, idiot."
    play sound audio.camera_shutter
    scene bg courtyard_sunset
    with Dissolve(3.0)
    "I lowered the camera. There was nobody standing in front of me."
    mc "Aiko?"
    a "Thank you for remembering me."
    scene black
    with fade
    play sound audio.camera_shutter
    $ uwf_character_ending_id = "aiko"
    jump uwf_finish_character_ending
