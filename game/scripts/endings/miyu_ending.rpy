# Until We Forget - Miyu: Until We Dream Again
label uwf_miyu_ending:
    $ uwf_set_scene("miyu_farewell")
    scene bg clubroom_sunset
    with fade
    play music audio.farewell fadein 2.0 fadeout 1.0 if_changed
    show miyu neutral at sprite_center
    with dissolve
    "Miyu was sitting in her usual place, with her manuscript open."
    m "I finally wrote the last sentence."
    "Beside the manuscript was a collection of sentences she had copied from books."
    mc "Are you taking those with you?"
    m "I think I've already taken what I needed from them."
    m "Do you remember when we could spend an entire afternoon here without speaking?"
    mc "Those were some of my favourite afternoons."
    m "Mine too. I never knew silence could feel like company."
    "She moved her chair a little closer to mine."
    mc "Can I hear it?"
    m "The protagonist wakes up."
    mc "That's a terrible ending."
    show miyu happy at sprite_center
    with Dissolve(0.4)
    m "Only if you think the dream meant nothing."
    "She turned the page. The next one was blank."
    m "I met you. I made friends. I fell in love."
    m "Nobody can make those things meaningless."
    m "I wanted to become a novelist."
    mc "I remember promising to read your first book."
    m "You did. In a way."
    "She touched the manuscript."
    m "It isn't the story I thought I would write. But I'm glad you were here for it."
    mc "I wish there were another chapter."
    m "There will be. It just won't be written in this notebook."
    "Outside, the last light slipped across the empty desks."
    m "I hope you look at the moon sometimes. Not because you have to remember me. Just because it's beautiful."
    mc "I don't want to forget any of it."
    show miyu sad at sprite_center
    with Dissolve(0.4)
    m "Then remember what it meant to you. Even if the words become difficult to recall."
    mc "I'll miss you."
    m "I'll miss you too."
    mc "I love you, Miyu."
    m "I love you, Haruto."
    scene bg void
    with Dissolve(2.0)
    show miyu happy at sprite_center
    with dissolve
    m "If we meet again, I'd like to hear a different story."
    m "One where you finally get to see tomorrow."
    play sound audio.page_turn
    hide miyu
    with Dissolve(3.0)
    $ uwf_character_ending_id = "miyu"
    jump uwf_finish_character_ending
