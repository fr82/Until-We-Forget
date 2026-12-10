# Until We Forget - Hana: A Promise Forgotten
label uwf_hana_ending:
    $ uwf_set_scene("hana_farewell")
    scene bg rooftop_sunset
    with fade
    play music audio.farewell fadein 2.0 fadeout 1.0 if_changed
    show hana sad at sprite_center
    with dissolve
    "The rooftop was still here. Somehow, the sunset was too."
    h "We promised we'd come back here after graduation."
    h "I brought my recipe notebook. Silly, isn't it?"
    mc "What were you going to make?"
    h "Something we could all eat together after the ceremony."
    h "I even left a page for everyone's suggestions."
    "She opened the notebook. The last page was empty."
    mc "You could have asked us to help."
    h "I know. I think I finally learned how to do that."
    h "And I would have liked to teach children how to make things without worrying about getting them wrong."
    mc "You would have been a wonderful teacher."
    h "Thank you. I wish I could have shown you."
    mc "I remember."
    h "I think that's all I really wanted. For someone to remember."
    mc "Hana, I'm sorry I couldn't keep that promise properly."
    h "You came back, didn't you?"
    show hana happy at sprite_center
    with Dissolve(0.4)
    h "That's enough for me."
    scene cg hana_farewell
    with uwf_cg_emotional
    $ uwf_unlock_cg("hana_farewell")
    h "I used to think the worst thing in the world was being forgotten."
    h "But I think never having loved anyone would be worse."
    mc "I wish we had more time."
    h "Me too."
    h "Do you remember the mornings when we walked to school?"
    mc "Even the ones when we were late."
    h "Especially those. I always wanted the walk to be a little longer."
    mc "So did I."
    "She laughed softly, and for a moment the rooftop felt ordinary again."
    h "Promise me something different this time."
    mc "What is it?"
    h "Don't spend every morning waiting for me. Have breakfast. Go outside. Make plans."
    h "You deserve to be happy even when I'm not there to see it."
    "She held my hand until the warmth began to fade."
    h "If we meet again, don't tell me how this ends."
    h "Let me fall in love with you properly."
    mc "I love you, Hana."
    h "I love you too."
    scene black
    with Dissolve(3.0)
    h "See you tomorrow, Haruto."
    $ uwf_character_ending_id = "hana"
    jump uwf_finish_character_ending
