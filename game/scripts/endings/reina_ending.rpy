# Until We Forget - Reina: Beyond the Truth
label uwf_reina_ending:
    $ uwf_set_scene("reina_farewell")
    scene bg library
    with fade
    play music audio.farewell fadein 2.0 fadeout 1.0 if_changed
    show reina neutral at sprite_center
    with dissolve
    "Reina had reserved my usual seat. The clock above us had stopped."
    r "I thought we should finish where we started."
    mc "Another mathematics assignment?"
    r "Fortunately for you, no."
    "A pencil rested between the two books on the table."
    mc "Is that my promotion?"
    r "Consider it a permanent appointment."
    "I smiled. She looked at the clock again."
    r "I used to think a stopped clock was simply a problem waiting to be fixed."
    mc "And now?"
    r "Now I would be satisfied with another five minutes."
    "Neither of us looked away."
    show reina sad at sprite_center
    with Dissolve(0.4)
    r "I kept thinking that if I understood everything, I could prevent this."
    r "There was always another experiment. Another explanation."
    mc "You don't have to solve everything."
    r "An irritatingly reasonable observation."
    "She closed the notebook and pushed it aside."
    r "I've decided I don't need to prove it anymore."
    show reina blushing at sprite_center
    with Dissolve(0.4)
    r "I love you. That's enough evidence for me."
    mc "I love you too."
    r "There is one experiment I never managed to finish."
    mc "Which one?"
    r "Finding out what our lives would be like after school."
    r "I imagined a laboratory, an apartment full of books, and you complaining about the amount of shelf space."
    mc "I'd have built another shelf."
    r "It would have been crooked."
    mc "Probably."
    "She laughed. I wanted to remember that sound more than any of our discoveries."
    r "I cannot tell you what happens next."
    mc "That's all right."
    r "Yes. I think it is."
    scene bg void
    with Dissolve(2.0)
    show reina sad at sprite_center
    with dissolve
    r "I would have liked to see what you became."
    mc "I'll try to become someone you'd be proud of."
    show reina happy at sprite_center
    with Dissolve(0.4)
    r "You already are."
    hide reina
    with Dissolve(3.0)
    r "Find the truth, Haruto. Even if I'm not part of it."
    $ uwf_character_ending_id = "reina"
    jump uwf_finish_character_ending
