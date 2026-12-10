# Until We Forget - True ending.
define uwf_yuna = Character("Yuna", color="#b5d9cf")

label uwf_true_ending:
    if not uwf_can_true_ending() or uwf_resolve_ending() != "true_ending":
        centered "The true ending is not available in this timeline."
        return
    $ uwf_set_scene("yuna_final_farewell")
    stop ambience fadeout 2.0
    scene bg void
    with fade
    play music audio.yuna_theme fadein 2.0 fadeout 1.0 if_changed
    system_voice "Subject override accepted. Suppressed memory reconstruction authorised."
    system_voice "The original protective directives will no longer prevent exposure to traumatic memories."
    mc "I understand."
    "For once, I didn't ask it to make the pain go away."
    scene cg yuna_memory
    if horror_effects_enabled and persistent.uwf_horror_effects and persistent.uwf_flashing_effects:
        with uwf_cg_memory
    else:
        with uwf_cg_emotional
    $ uwf_unlock_cg("yuna_memory")
    uwf_yuna "You took your time."
    mc "Yuna..."
    uwf_yuna "Hey. It's been a while, hasn't it?"
    "I had imagined this moment so many times that I thought I knew exactly what I would say."
    "Instead, I stood there, trying to remember the last time I had heard her laugh."
    mc "You look exactly the same."
    uwf_yuna "Well, I haven't had seven years to practise looking older."
    mc "I missed you."
    uwf_yuna "I know."
    "Her smile softened."
    uwf_yuna "Do you remember why we started the club?"
    mc "You wanted us to keep a record of our last year."
    uwf_yuna "Even the boring days. Especially the boring days, actually."
    mc "I thought we'd have plenty more of those."
    "I remembered the last message I had sent her."
    "I'd cancelled our plans. I had promised to make it up to her tomorrow."
    "But a road accident had taken that tomorrow away."
    mc "I should have been there."
    uwf_yuna "You couldn't have known."
    mc "I kept reading our messages. As if there was something hidden in them that would tell me what I should have done."
    mc "I started thinking that if I could get that afternoon right, everything else would be different."
    uwf_yuna "You were allowed to have plans of your own."
    uwf_yuna "I was annoyed with you for cancelling. I wasn't angry with you for having a future."
    "I had never allowed myself to imagine the difference."
    mc "I don't know how to stop wishing I'd gone."
    uwf_yuna "You don't have to stop wishing. Just stop making every new day pay for that one."
    mc "I did all of this because I didn't want to lose you."
    uwf_yuna "But you already lost me, Haruto."
    mc "Then what was the point of everything?"
    uwf_yuna "You remembered me."
    "Seven years of grief. All those mornings. All those farewells."
    mc "I loved you. I never got to tell you."
    uwf_yuna "I loved you too."
    "I laughed, although there was nothing particularly funny about it."
    mc "All that time, and neither of us said anything."
    uwf_yuna "I thought I'd tell you after graduation. Somewhere without Aiko trying to take pictures of us."
    mc "We would have been terrible at keeping it a secret."
    uwf_yuna "Absolutely terrible."
    "For a moment, I could imagine the life we might have shared."
    "For the first time, I understood that imagining it wasn't the same as owing it to her."
    mc "What about everyone else? Everything I felt here?"
    uwf_yuna "You don't have to choose which memories mattered."
    uwf_yuna "They made you happy. You made them happy. I'm glad you found each other."
    uwf_yuna "Loving someone else doesn't mean you loved me any less."
    uwf_yuna "But you can't spend the rest of your life living inside a maybe."
    mc "I can't do this again. I can't say goodbye again."
    uwf_yuna "Then don't think of it as saying goodbye."
    mc "What else am I supposed to call it?"
    uwf_yuna "Growing up."
    mc "What if I forget little things about you? Your voice, or the way you used to laugh?"
    uwf_yuna "Then you'll forget little things. Everyone does."
    uwf_yuna "I can't remember every joke you told me when we were children. That doesn't mean those afternoons didn't happen."
    mc "I wish I could take you with me."
    uwf_yuna "Take what you learned from me. And from the others."
    uwf_yuna "Make some memories I never got to see."
    "I nodded. It was a small movement, but it felt like the first decision I had made in years."
    scene bg clubroom_sunset
    with fade
    $ uwf_set_scene("last_club_meeting")
    "The sixth chair had been pulled up to the table."
    "Someone had opened the windows. The curtains stirred in the evening breeze."
    uwf_yuna "You kept my seat."
    mc "Even when we didn't know whose it was."
    show hana happy at sprite_center
    with dissolve
    h "You don't have to promise to come back this time."
    h "I wanted to bake something for graduation."
    mc "You would have made too much anyway."
    h "Probably. Some things never change."
    hide hana
    show reina happy at sprite_center
    with dissolve
    r "For once, I think we have enough evidence. Go."
    r "And if you encounter a problem you cannot solve, ask someone for help."
    mc "Coming from you, that is quite a recommendation."
    r "I have been known to learn things."
    hide reina
    show aiko happy at sprite_center
    with dissolve
    a "Hey, no sad faces! We still need one last picture."
    a "Actually, sad faces are allowed. Just make sure you are in the frame."
    mc "That sounds more like you."
    hide aiko
    show miyu happy at sprite_center
    with dissolve
    m "A new page. That's what comes next."
    m "You never did tell us what you wanted to write in your letter to the future."
    mc "I think I know now."
    m "Then keep it for yourself. Not every story needs an audience."
    hide miyu
    with dissolve
    uwf_yuna "Come on. We're going to miss graduation."
    $ uwf_set_scene("graduation")
    scene cg graduation
    with uwf_cg_emotional
    $ uwf_unlock_cg("graduation")
    play music audio.graduation fadeout 1.0 fadein 2.0 if_changed
    "March 19. Graduation day."
    "For the first time, the ceremony went ahead."
    "Our names were called, one after another."
    "When Yuna stood to receive her certificate, I clapped until my hands hurt."
    "She looked back at us, holding it above her head as though she had won a competition."
    "The clock continued to move."
    "Nobody asked it to stop."
    "We stood together beneath the cherry blossoms. All six of us."
    a "Everyone squeeze together!"
    r "You said that three times already."
    h "Just smile, Reina."
    m "I think this is a good ending."
    play sound audio.camera_shutter
    "Nobody was missing from the photograph."
    "We had kept the promise we made in June."
    "It was not a perfect photograph. Someone had blinked."
    "I would not have changed a thing."
    uwf_yuna "I've had my tomorrow now. It's your turn."
    mc "Thank you. All of you."
    uwf_yuna "Go on. Tomorrow is waiting for you."
    stop music fadeout 3.0
    scene expression Solid("#ffffff")
    with Dissolve(3.0)
    scene black
    with Dissolve(2.0)
    system_voice "Original protective directives revoked."
    system_voice "Reconstruction termination authorised."
    system_voice "Goodbye, Haruto."
    jump uwf_epilogue
