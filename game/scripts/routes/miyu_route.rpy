# Until We Forget — Miyu route, Chapters 5–9.
label uwf_miyu_route:
    $ uwf_set_chapter(5)
    $ uwf_set_day(124)
    $ uwf_set_scene("miyu_summer")
    scene black
    with fade
    centered "Chapter 5\nCloser Than Yesterday"
    scene bg library
    with dissolve
    play music audio.miyu_theme fadein 2.0 fadeout 1.0 if_changed
    play ambience audio.room_tone fadein 1.0 fadeout 0.8 if_changed
    "August 7. Friday."
    "The library was almost empty. Miyu had reserved the seat beside hers with a paperback."
    show miyu happy at sprite_center, sprite_entrance
    m "I wasn't sure you'd come."
    mc "Did we have an appointment?"
    m "Not exactly. I was hoping."
    "She moved the book and I sat down."
    m "I brought two books. I couldn't decide which one you'd like."
    mc "What are my options?"
    m "A mystery about a missing letter, or a story about a man who runs a bookshop."
    mc "Does anything happen in the bookshop?"
    m "He makes tea. Occasionally someone buys a book."
    mc "Sounds like a dangerous amount of excitement."
    show miyu happy
    m "There's a particularly dramatic chapter about a leaking roof."
    "I laughed a little too loudly. The librarian looked over."
    "Miyu hid her smile behind her book."
    m "You don't have to read the same thing as me."
    menu:
        "Spend the afternoon reading beside her.":
            $ uwf_record_choice("miyu_summer", "stay")
            $ uwf_record_relationship_event("miyu", "miyu_summer_companionship", 10)
            mc "I've got nowhere else I'd rather be."
            show miyu blushing
            m "Oh. Then I'll try not to turn the pages too loudly."
        "Ask for a book recommendation.":
            $ uwf_record_choice("miyu_summer", "book")
            $ uwf_record_relationship_event("miyu", "miyu_summer_companionship", 5)
            m "Here. The ending is rather lovely."
        "Stay for a little while.":
            $ uwf_record_choice("miyu_summer", "brief")
            mc "I can stay until lunch."
            m "That's alright."
    "Every so often she looked up, as if checking that I was still there."
    play sound audio.page_turn
    "By the time I finished the first chapter, the afternoon had slipped away."
    "At the window, a square of sunlight had moved from her shoes to the edge of the table."
    mc "How many pages did you read?"
    m "Not many. I kept thinking about a sentence."
    mc "A good one?"
    m "One I wish I'd written."
    "She copied it into her notebook, then added the title underneath."
    mc "You collect sentences?"
    m "Sometimes. It's nice to have something to return to."
    "Outside the library, we stood beneath the awning while a brief summer shower passed."
    m "Thank you for coming today."
    mc "I barely said anything."
    m "You didn't have to."
    scene bg clubroom
    with fade
    $ uwf_set_day(155)
    $ uwf_set_scene("miyu_clubroom_reading")
    "September 7."
    show miyu embarrassed at sprite_center
    m "Would you read something for me? It's not finished."
    mc "Of course."
    scene cg miyu_clubroom
    with uwf_cg_soft
    $ uwf_unlock_cg("miyu_clubroom")
    "Her manuscript followed a boy who collected ordinary memories in a notebook."
    "He always arrived early, but somehow felt late. He made jokes whenever a conversation became uncomfortable."
    mc "He sounds suspiciously familiar."
    m "Does he? I started writing him before we met."
    menu:
        "Ask what she wants the boy to find.":
            $ uwf_record_choice("miyu_reading", "meaning")
            $ uwf_record_relationship_event("miyu", "miyu_clubroom_reading", 10)
            m "Somewhere he can stop looking backwards."
            mc "I'd like to read the rest when you're ready."
            m "I'd like that too."
        "Compliment her writing.":
            $ uwf_record_choice("miyu_reading", "compliment")
            $ uwf_record_relationship_event("miyu", "miyu_clubroom_reading", 5)
            m "Thank you. I was worried it was too quiet."
        "Return the manuscript.":
            $ uwf_record_choice("miyu_reading", "return")
            mc "I should let you finish it first."
            m "Perhaps."
    "There were little corrections in the margins, some in pencil and some in ink."
    mc "How do you decide when a sentence is finished?"
    m "Usually when changing it makes it worse."
    mc "That sounds like my approach to homework."
    m "Perhaps you should become a novelist."
    mc "My first novel would be about a student who never finishes his homework."
    m "A tragedy, then."
    "I returned the manuscript carefully. On the inside cover was a faint indentation, as though someone had erased a dedication."
    "I couldn't make out the words."
    $ uwf_trigger_horror_event("miyu_familiar_protagonist", "deja_vu")
    $ uwf_set_flag("chapter_05_completed", True)
    jump uwf_miyu_chapter_06

label uwf_miyu_chapter_06:
    $ uwf_set_chapter(6)
    $ uwf_set_day(182)
    $ uwf_set_scene("miyu_emotional_support")
    scene black
    with fade
    centered "Chapter 6\nBehind Your Smile"
    scene bg corridor
    with dissolve
    play music audio.school_days fadeout 1.0 fadein 1.0 if_changed
    "October 5."
    "Two classmates passed me, laughing about the girl who wrote stories instead of talking to people."
    "Miyu stood beside the window, holding her notebook against her chest."
    show miyu sad at sprite_center
    mc "Miyu?"
    m "It's nothing. They weren't entirely wrong."
    scene bg clubroom_sunset
    with dissolve
    show miyu sad at sprite_center
    play music audio.sunset fadeout 1.0 fadein 1.0 if_changed
    m "Do you ever wish I was more like everyone else?"
    "She opened her notebook, then closed it without writing anything."
    m "I had something to say to them. I thought of it after they left."
    mc "That happens to me too. Usually on the way home."
    m "Sometimes I rehearse a conversation before it happens. Then someone asks a different question and I lose my place."
    "She watched a leaf drift past the window."
    m "It must be exhausting for other people."
    menu:
        "Then you wouldn't be the Miyu I enjoy spending time with.":
            $ uwf_record_choice("miyu_support", "acceptance")
            $ uwf_record_relationship_event("miyu", "miyu_emotional_support", 15)
            mc "You don't need to become someone else for me."
            if persistent.uwf_reduced_motion:
                show miyu blushing at sprite_center, uwf_motion_still
            else:
                show miyu blushing at sprite_center, uwf_gentle_reaction
            m "I don't think anyone has ever said it quite like that."
        "Tell her there's nothing wrong with being quiet.":
            $ uwf_record_choice("miyu_support", "reassure")
            $ uwf_record_relationship_event("miyu", "miyu_emotional_support", 5)
            m "I'll try to remember that."
        "Suggest she try to be more outgoing.":
            $ uwf_record_choice("miyu_support", "outgoing")
            $ uwf_add_affection("miyu", -5)
            m "I suppose I could try harder."
    m "When I was little, books were easier than people. They never minded if I needed time to find the right words."
    m "There was a girl who read everything I wrote. Even the awful stories about talking cats."
    mc "What happened to her?"
    show miyu neutral
    m "I don't know. That's strange, isn't it? I remember the stories better than her face."
    menu:
        "Offer to read her stories whenever she wants.":
            $ uwf_record_choice("miyu_past", "listen")
            $ uwf_record_relationship_event("miyu", "miyu_shared_past", 10)
            m "Even the talking cats?"
            mc "Especially the talking cats."
            show miyu happy
        "Ask about her favourite childhood book.":
            $ uwf_record_choice("miyu_past", "books")
            $ uwf_record_relationship_event("miyu", "miyu_shared_past", 5)
            m "I'll bring it tomorrow."
        "Let the subject rest.":
            $ uwf_record_choice("miyu_past", "space")
            "We watched the light move across the desks."
    "Before we left, Miyu stopped beside the club noticeboard."
    m "Do you think I could put a story here? Something short."
    mc "It's your club too."
    m "I know. I suppose I needed to hear it."
    "A week later, a handwritten story appeared beside Aiko's photographs. It was about a cat that adopted a lonely librarian."
    "Someone had drawn a tiny heart in the corner of the page."
    "Miyu pretended not to notice it, but she was smiling."
    $ uwf_set_flag("chapter_06_completed", True)
    jump uwf_miyu_chapter_07

label uwf_miyu_chapter_07:
    $ uwf_set_chapter(7)
    $ uwf_set_day(217)
    $ uwf_set_scene("miyu_sunset_promise")
    scene black
    with fade
    centered "Chapter 7\nA Promise Between Us"
    scene bg rooftop_sunset
    with dissolve
    play music audio.sunset fadeout 1.0 fadein 1.0 if_changed
    play ambience audio.wind_ambience fadein 1.0 fadeout 0.8 if_changed
    "November 9."
    show miyu happy at sprite_center
    m "I wanted to see the moon before the clouds arrived."
    mc "Do you come here often?"
    m "Sometimes. The sky makes my problems feel a little smaller."
    "She pointed towards a pale shape above the buildings."
    m "You can see it already."
    mc "I always thought the moon was a night thing."
    m "It doesn't disappear just because the sun is brighter."
    "We leaned against the railing. Somewhere below us, a sports club was packing away its equipment."
    m "When I was younger, I wanted to know what the moon looked like from the other side."
    mc "And now?"
    m "Now I think I'd rather see what the Earth looks like from there."
    "She looked towards the school windows."
    m "I wonder which things I'd miss first."
    scene cg miyu_sunset
    with uwf_cg_soft
    $ uwf_unlock_cg("miyu_sunset")
    m "Ordinary things become extraordinary when you realise they won't last forever."
    m "I'd like to write a novel someday. Something that makes somebody feel less alone."
    menu:
        "Promise to read her first published novel.":
            $ uwf_record_choice("miyu_promise", "first_reader")
            $ uwf_record_relationship_event("miyu", "miyu_sunset_promise", 15)
            mc "Save me a signed copy. I'll be your first reader."
            m "Then I have a reason to finish it."
        "Encourage her to keep writing.":
            $ uwf_record_choice("miyu_promise", "encourage")
            $ uwf_record_relationship_event("miyu", "miyu_sunset_promise", 5)
            m "I'll do my best."
        "Admire the sunset together.":
            $ uwf_record_choice("miyu_promise", "silence")
            "We stayed until the last of the sunlight disappeared."
    "The wind caught a loose page in her notebook. I caught it against the railing."
    mc "Almost lost your next bestseller."
    m "That was my shopping list."
    mc "A compelling story about eggs and milk."
    "She laughed, then tucked the notebook safely into her bag."
    m "I'm glad you came up here with me."
    scene bg bedroom
    with fade
    $ uwf_set_scene("miyu_recurring_dream")
    stop ambience fadeout 1.0
    play music audio.night fadeout 1.0 fadein 1.0 if_changed
    "That night, I dreamed of the school."
    scene bg corridor_night
    with dissolve
    play sound audio.clock_tick
    "Every classroom was empty. The clock hands refused to move."
    if horror_effects_enabled and persistent.uwf_horror_effects:
        play sound audio.whisper volume 0.25
    "Someone called my name from the other end of the corridor."
    "I tried a classroom door. Behind it was another corridor, identical to the one I had just left."
    "A notebook lay beneath the clock. Its pages were blank except for a single sentence."
    "I had been here before."
    "When I looked up, the corridor seemed longer than it had been a moment ago."
    stop music fadeout 1.0
    stop sound fadeout 0.4
    if horror_effects_enabled and persistent.uwf_horror_effects:
        $ renpy.pause(0.8)
    "How many times are you going to make us do this?"
    scene bg bedroom_morning
    with fade
    "I woke before my alarm."
    scene bg clubroom
    with dissolve
    show miyu scared at sprite_center
    m "Did you dream about the school last night?"
    mc "How did you know?"
    m "The corridor. The clock. Someone calling your name."
    "She described the dream exactly as I remembered it."
    mc "Did you see a notebook?"
    show miyu shocked
    m "Under the clock?"
    "Neither of us spoke for a while."
    m "I thought telling you would make it sound less frightening."
    mc "Has it?"
    m "No. But I'm glad I told you."
    $ uwf_discover_memory("recurring_dream")
    $ uwf_trigger_horror_event("miyu_shared_dream", "strange_dream")
    $ uwf_add_character_awareness("miyu", 15)
    $ uwf_set_flag("chapter_07_completed", True)
    jump uwf_miyu_chapter_08

label uwf_miyu_chapter_08:
    $ uwf_set_chapter(8)
    $ uwf_set_day(249)
    $ uwf_set_scene("miyu_manuscript")
    $ uwf_set_phase("awareness")
    scene black
    with fade
    centered "Chapter 8\nSomething We Forgot"
    scene bg clubroom_sunset
    with dissolve
    play music audio.unease fadein 2.0 fadeout 1.0 if_changed
    show miyu neutral at sprite_center
    "December 11."
    "Miyu placed a thick manuscript on the table."
    m "I found pages I don't remember writing. Hundreds of them."
    m "The boy never graduates. Every time he reaches March, the story begins again."
    mc "Can I read it?"
    m "You already have. You just don't remember."
    "She opened a page describing this very conversation."
    "Three different passages followed, each beginning with a different reply from me."
    "The paper smelled faintly of dust. Some pages were yellow at the edges, others looked freshly printed."
    mc "Could you have written them in your sleep?"
    m "I thought so at first. Then I found a description of a conversation I hadn't had yet."
    "She showed me a passage about a cat on the noticeboard."
    m "I remember writing the story about the cat. I don't remember writing this."
    "The description included the little heart in the corner."
    "I turned back to the three passages."
    menu:
        "This is impossible.":
            $ uwf_record_choice("miyu_prediction", "impossible")
            mc "This is impossible."
            m "That's the first passage."
        "Who wrote these pages?":
            $ uwf_record_choice("miyu_prediction", "author")
            mc "Who wrote these pages?"
            m "That's the second passage."
        "What happens next?":
            $ uwf_record_choice("miyu_prediction", "next")
            mc "What happens next?"
            m "That's the third passage."
    if uwf_remember_previous_choice("miyu_prediction", "impossible"):
        m "There's an older version where you said it was impossible."
    elif uwf_remember_previous_choice("miyu_prediction", "author"):
        m "There's an older version where you asked who wrote it."
    elif uwf_remember_previous_choice("miyu_prediction", "next"):
        m "There's an older version where you asked what happened next."
    else:
        m "I don't know which version came first."
    if not persistent.uwf_true_ending_unlocked:
        if uwf_remember_previous_choice("miyu_prediction", "impossible") or uwf_remember_previous_choice("miyu_prediction", "author") or uwf_remember_previous_choice("miyu_prediction", "next"):
            m "The words are different, but the paragraph after them never changes."
            mc "Even when I choose something else?"
            m "Yes. As if the story is waiting for you to reach the same place."
            if horror_effects_enabled and persistent.uwf_horror_effects:
                call uwf_visual_distortion from _call_uwf_visual_distortion_8
            "I looked at the page. For a moment, I felt as though I was the one being read."
    scene cg miyu_revelation
    with uwf_cg_emotional
    $ uwf_unlock_cg("miyu_revelation")
    m "Some of these pages describe the school falling apart."
    m "Then the next page is always the same. April. The first morning."
    if uwf_remember_previous_route("hana"):
        m "One version describes you making a promise to Hana on the rooftop."
    if uwf_remember_previous_route("reina"):
        m "Another describes Reina trying to prove that the school records were wrong."
    if uwf_remember_previous_route("aiko"):
        m "There's a passage about Aiko asking you to take another photograph of her."
    m "I can't tell which memories belong to me anymore."
    "Between two pages was a drawing of six chairs around the clubroom table."
    mc "Who drew this?"
    m "I don't know. I recognise my handwriting underneath it, though."
    "The caption read: Leave a place for her."
    "Miyu pressed her palm against the paper."
    m "Sometimes I wake up missing someone. It feels like grief, but I can't tell you who I'm grieving for."
    mc "Do you remember anything else?"
    m "A voice. Someone asking me to read the next chapter."
    "She shut the manuscript gently, as if afraid of hurting whatever was inside."
    menu:
        "Tell her you believe her and will face this together.":
            $ uwf_record_choice("miyu_belief", "believe")
            $ uwf_record_relationship_event("miyu", "miyu_memory_reassurance", 10)
            mc "Whatever these pages mean, you're not facing them alone."
            m "Thank you for not treating me like a story."
        "Suggest investigating the manuscript together.":
            $ uwf_record_choice("miyu_belief", "investigate")
            $ uwf_record_relationship_event("miyu", "miyu_memory_reassurance", 5)
            m "Perhaps we can find where it began."
        "Dismiss it as a coincidence.":
            $ uwf_record_choice("miyu_belief", "dismiss")
            $ uwf_add_affection("miyu", -5)
            m "I wish I could believe that."
    $ uwf_discover_memory("previous_timeline")
    $ uwf_trigger_horror_event("miyu_manuscript_contradiction", "memory_contradiction")
    $ uwf_add_character_awareness("miyu", 35)
    $ uwf_set_flag("chapter_08_completed", True)
    jump uwf_miyu_chapter_09

label uwf_miyu_chapter_09:
    $ uwf_set_chapter(9)
    $ uwf_set_day(280)
    $ uwf_set_scene("miyu_confession")
    scene black
    with fade
    centered "Chapter 9\nBefore Tomorrow Comes"
    scene bg clubroom_sunset
    with dissolve
    play music audio.miyu_theme fadeout 1.0 fadein 1.0 if_changed
    show miyu sad at sprite_center
    "January 11."
    m "Sometimes I remember things that couldn't have happened in the same life."
    m "Different conversations. Different promises. Different people holding your hand."
    mc "Does that change how you feel now?"
    m "I've been asking myself that for weeks."
    m "I used to think that if I could write something down, I could keep it safe."
    m "But lately I can't even trust the things I've written."
    mc "What can you trust?"
    "She looked at me for a long time."
    m "The way I feel when you walk into the room."
    m "The way you wait when I can't find the words."
    m "I don't know whether those things have happened before. I know they're happening now."
    $ uwf_request_checkpoint()
    if uwf_can_confess("miyu"):
        if persistent.uwf_reduced_motion:
            show miyu sad at sprite_center, uwf_motion_still
        else:
            show miyu sad at sprite_center, uwf_romantic_approach
        pause 0.8
        if persistent.uwf_reduced_motion:
            scene cg miyu_confession at uwf_motion_still
        else:
            scene cg miyu_confession at uwf_cg_slow_zoom
        with uwf_cg_romantic
        $ uwf_unlock_cg("miyu_confession")
        play music audio.confession fadeout 1.0 fadein 1.0 if_changed
        m "I tried to write this conversation last night."
        m "Every version sounded like somebody else's words."
        m "So I left the page blank. I wanted this part to be mine."
        m "Right now, in this moment, I love you."
        m "Whatever happens tomorrow can't change that."
        menu:
            "Tell Miyu you love her too.":
                $ uwf_record_choice("miyu_confession", "accept")
                $ uwf_complete_confession("miyu")
                $ uwf_record_relationship_event("miyu", "miyu_romantic_decision", 20)
                mc "I love you too. This moment belongs to us."
                m "Then let me stay here a little longer."
                "She rested her head against my shoulder."
                "For once, neither of us reached for a book."
                mc "What should we do tomorrow?"
                m "Something ordinary. Perhaps the library."
                mc "The bookshop story?"
                m "You still haven't finished it."
                mc "I'm saving the dramatic roof chapter for a special occasion."
                "She laughed against my shoulder."
                m "Then tomorrow will be a special occasion."
                "Her hand found mine beneath the table. We stayed until the room grew cold."
            "Tell her you cannot return her feelings.":
                $ uwf_record_choice("miyu_confession", "reject")
                $ uwf_add_affection("miyu", -15)
                mc "I'm sorry. I can't promise you that."
                m "I understand. Thank you for being honest."
    else:
        $ uwf_set_flag("miyu_confession_unavailable", True)
        m "Whatever happens, I'm glad we became friends."
        mc "So am I."
    $ uwf_set_scene("miyu_false_awakening")
    stop music fadeout 1.0
    stop ambience fadeout 1.0
    scene black
    with fade
    play music audio.morning fadein 1.0 fadeout 1.0 if_changed
    "I wonder how many mornings I've forgotten."
    "Not the important ones. Birthdays, holidays, special occasions."
    "Just the ordinary mornings."
    scene bg bedroom_morning
    with dissolve
    "The ones that seemed too insignificant to remember."
    play sound audio.phone_notification
    "Monday, April 6."
    "The first day of my final year of high school."
    stop music fadeout 1.0
    if horror_effects_enabled and persistent.uwf_horror_effects:
        $ renpy.pause(0.7)
    "No."
    if horror_effects_enabled and persistent.uwf_horror_effects:
        scene bg bedroom_corrupted
        with dissolve
        play sound audio.glitch
    "The ones I've already lived."
    "This isn't the beginning. You know that, don't you?"
    "I reached for my phone, expecting a message from Miyu."
    "I couldn't remember why I expected it."
    "There was a book on my desk. I knew the ending, although I couldn't remember opening it."
    "I tried to picture the clubroom. For a moment, all I could remember was the empty chair."
    m "Haruto. Wake up."
    scene bg clubroom_sunset
    with fade
    show miyu scared at sprite_center
    mc "Miyu?"
    m "You stopped speaking. Just for a moment."
    mc "I thought I was back in April."
    m "But you're here. Hold on to that."
    $ uwf_trigger_horror_event("miyu_false_awakening", "visual_glitch")
    $ uwf_add_character_awareness("miyu", 20)
    $ uwf_set_phase("corruption")
    play music audio.dread fadein 2.0 fadeout 1.0 if_changed
    "Outside, the last light disappeared from the windows."
    m "I don't want to write another beginning."
    m "I want to know what happens after the ending."
    mc "What if there isn't another page?"
    m "Then we'll have to find out without one."
    "She put the manuscript into her bag."
    m "I don't think I want it to tell me what to do anymore."
    "We left the clubroom together. I could hear the clock ticking behind us, although the hands had stopped."
    $ uwf_set_flag("chapter_09_completed", True)
    $ uwf_set_flag("miyu_route_story_completed", True)
    stop music fadeout 2.0
    stop ambience fadeout 1.0
    scene black
    with fade
    if renpy.has_label("uwf_chapter_10"):
        jump expression "uwf_chapter_10"
    centered "End of Miyu's route — Chapters 5–9.\n\nThe story continues in Chapter 10."
    return
