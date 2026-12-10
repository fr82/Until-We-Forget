# Until We Forget — Reina route, Chapters 5–9.
label uwf_reina_route:
    $ uwf_set_chapter(5)
    $ uwf_set_day(124)
    $ uwf_set_scene("reina_summer")
    scene black
    with fade
    centered "Chapter 5\nCloser Than Yesterday"
    scene bg library
    with dissolve
    play music audio.reina_theme fadein 2.0 fadeout 1.0 if_changed
    play ambience audio.room_tone fadein 1.0 fadeout 0.8 if_changed
    "August 7. Friday."
    "Of all the ways to spend a summer afternoon, I hadn't expected to spend mine arguing about probability."
    show reina neutral at sprite_center, sprite_entrance
    r "You're four minutes early."
    mc "I thought you'd appreciate that."
    r "I do. I'm concerned about what motivated it."
    "She pushed a notebook across the table. Two drinks stood beside it."
    mc "You timed me?"
    r "There's a clock directly above your head. It would be difficult not to."
    mc "And here I thought you were counting the seconds until you saw me."
    if persistent.uwf_reduced_motion:
        show reina embarrassed at sprite_center, uwf_motion_still
    else:
        show reina embarrassed at sprite_center, uwf_hesitant_reaction
    with Dissolve(0.2)
    r "Your confidence is a fascinating statistical anomaly."
    "I sat down before she could find a way to quantify it."
    mc "Did you spend the whole holiday studying?"
    r "No. I repaired a clock."
    mc "For fun?"
    r "It was losing seven minutes a day. I found that offensive."
    mc "Did you fix it?"
    r "It now loses two. We are negotiating."
    mc "So this isn't a date?"
    show reina embarrassed
    r "Open your textbook."
    menu:
        "Challenge her to solve a problem together.":
            $ uwf_record_choice("reina_summer", "challenge")
            $ uwf_record_relationship_event("reina", "reina_academic_rivalry", 10)
            mc "One problem, two methods. Loser buys the next drinks."
            show reina happy
            r "Finally, an incentive to finish quickly."
        "Ask her to explain her method.":
            $ uwf_record_choice("reina_summer", "explain")
            $ uwf_record_relationship_event("reina", "reina_academic_rivalry", 5)
            r "Certainly. Start with the assumptions."
        "Suggest taking a break instead.":
            $ uwf_record_choice("reina_summer", "break")
            r "We've barely started. But fine, five minutes."
    "We filled three pages with calculations before discovering that we'd both misread the question."
    mc "We could agree never to speak of this."
    show reina laughing
    r "For once, an excellent suggestion."
    "We put the notebooks aside and opened our drinks."
    mc "What's the last thing you learned that wasn't going to be on an exam?"
    r "How a mechanical escapement works."
    mc "The clock again?"
    r "Yes. A little mechanism that lets the energy out one step at a time. Otherwise the whole thing would unwind at once."
    mc "Sounds like a useful invention for exam season."
    r "If you discover a human equivalent, please inform me."
    "She drew the mechanism on a napkin. The drawing was surprisingly neat."
    "I asked another question. Then another."
    "By the time we noticed the afternoon had gone, neither of us had opened a textbook for almost an hour."
    r "I suppose that was a rather unproductive study session."
    mc "I learned something."
    show reina happy
    with Dissolve(0.2)
    r "So did I."
    scene bg library
    with fade
    $ uwf_set_day(155)
    $ uwf_set_scene("reina_library_study")
    "September 7."
    "When school resumed, I found a bag occupying the seat beside Reina in the library."
    show reina neutral at sprite_center
    mc "Waiting for someone?"
    r "Apparently someone who needs an invitation to sit down."
    "She moved her bag."
    scene cg reina_library
    with uwf_cg_soft
    $ uwf_unlock_cg("reina_library")
    menu:
        "Make studying together a regular arrangement.":
            $ uwf_record_choice("reina_library", "regular")
            $ uwf_record_relationship_event("reina", "reina_library_study", 10)
            mc "Same time tomorrow? I like working with you."
            r "That would be... efficient. Yes."
        "Thank her for saving the seat.":
            $ uwf_record_choice("reina_library", "thanks")
            $ uwf_record_relationship_event("reina", "reina_library_study", 5)
            mc "Thanks for thinking of me."
            r "Don't mention it."
        "Focus on the assignment.":
            $ uwf_record_choice("reina_library", "assignment")
            mc "Which exercise are we doing?"
            r "Number twelve."
    "Aiko passed our table on her way to return a book."
    a "Oh! The academic power couple!"
    r "This is a library."
    a "The academic power couple, but quieter."
    "She whispered the last part with exaggerated care."
    mc "We have a very demanding publicist."
    r "We have a very demanding nuisance."
    "Aiko disappeared between the shelves, looking delighted with herself."
    r "For the record, I saved the seat because the light is better on this side."
    mc "Naturally."
    "There were three other empty seats with equally good light. I decided not to mention them."
    "Between assignments, Reina took out a folder of club paperwork."
    r "Do you remember when we registered the Memory Club?"
    mc "April, wasn't it?"
    r "That's what I thought. This form was signed in March."
    mc "Maybe someone prepared it early."
    r "Possibly. Although I don't remember signing it."
    $ uwf_trigger_horror_event("reina_early_registration", "deja_vu")
    "She slipped it back into the folder. Neither of us had a better explanation."
    $ uwf_set_flag("chapter_05_completed", True)
    jump uwf_reina_chapter_06

label uwf_reina_chapter_06:
    $ uwf_set_chapter(6)
    $ uwf_set_day(182)
    $ uwf_set_scene("reina_exam_results")
    scene black
    with fade
    centered "Chapter 6\nBehind Your Smile"
    scene bg classroom_empty
    with dissolve
    play music audio.school_days fadeout 1.0 fadein 1.0 if_changed
    play ambience audio.school_ambience fadein 1.0 fadeout 0.8 if_changed
    "October 5."
    "Reina was still at her desk after everyone else had left. Her test paper lay face down."
    show reina sad at sprite_center
    mc "How did it go?"
    r "Eighty-two."
    mc "That's a good mark."
    r "Not for me."
    "She turned the paper over. Every lost mark had been circled in pencil."
    r "I knew the material. I just made mistakes."
    mc "Everyone makes mistakes."
    r "Everyone isn't expected to explain the answers to the entire class."
    r "At dinner yesterday, my father asked whether I'd come first in the practice examination."
    mc "What did you tell him?"
    r "That we hadn't received the results."
    "She rubbed an eraser mark on the corner of the paper."
    r "He wasn't angry. That's almost worse. He simply assumed I would."
    r "I know they want me to have opportunities. I know why they care."
    r "But sometimes I wish somebody would ask whether I enjoyed my day before asking what I achieved."
    stop music fadeout 1.5
    r "If I'm not good at this, then what exactly am I good for?"
    menu:
        "Tell her she is more than her grades.":
            $ uwf_record_choice("reina_support", "worth")
            $ uwf_record_relationship_event("reina", "reina_emotional_support", 15)
            mc "You're more than a number on a piece of paper."
            mc "I don't spend time with you because of your marks."
            show reina shocked
            r "Then why?"
            mc "Because I enjoy your company. Even when you correct my grammar."
            show reina embarrassed
            r "Especially then, surely."
        "Offer to study with her for the next test.":
            $ uwf_record_choice("reina_support", "study")
            $ uwf_record_relationship_event("reina", "reina_emotional_support", 10)
            mc "We can work through the mistakes together. You don't have to do everything alone."
            r "I'd appreciate that."
        "Tell her she is overreacting.":
            $ uwf_record_choice("reina_support", "dismiss")
            $ uwf_add_affection("reina", -5)
            mc "It's only one test. You're overthinking it."
            r "Perhaps. That doesn't make it easier."
    play music audio.sadness fadein 2.0 fadeout 1.0 if_changed
    "She folded the paper and put it away."
    "For a while we watched the sports clubs gathering outside the window."
    mc "What would you do with an afternoon that didn't have to be useful?"
    r "I don't know."
    mc "That's allowed, you know."
    r "You make uncertainty sound like a recreational activity."
    mc "I'm very experienced at it."
    "She gave a small, tired laugh."
    r "Perhaps I could start with reading something that isn't on a syllabus."
    scene bg library
    with fade
    $ uwf_set_day(189)
    $ uwf_set_scene("reina_past")
    show reina neutral at sprite_center
    "A week later, we found a board game in a cupboard while sorting club supplies."
    r "Someone used to insist on playing this with me. I was terrible at it."
    mc "You? Terrible at something?"
    r "A devastating revelation, I know."
    "Her smile softened."
    r "She never let me win. But she never made me feel stupid for losing either."
    mc "Who was she?"
    show reina sad
    with Dissolve(0.4)
    r "I... can't quite place her. Strange."
    menu:
        "Suggest playing without worrying about winning.":
            $ uwf_record_choice("reina_past", "play")
            $ uwf_record_relationship_event("reina", "reina_past_friend", 10)
            mc "Let's play. No scores, no rankings."
            r "That defeats the purpose of a game."
            mc "Then consider it an experiment."
            show reina happy
            r "Very well."
        "Tell her the friend sounds kind.":
            $ uwf_record_choice("reina_past", "kind")
            $ uwf_record_relationship_event("reina", "reina_past_friend", 5)
            r "Yes. I think she was."
        "Return to sorting the cupboard.":
            $ uwf_record_choice("reina_past", "sort")
            mc "We should finish these boxes before the others arrive."
            r "Right."
    if uwf_has_choice("reina_past", "play"):
        "Twenty minutes later, Reina was staring at the board in disbelief."
        r "That is an appalling move."
        mc "Is it legal?"
        r "Unfortunately."
        "She lost the next round too. On the third, she finally laughed before I did."
        r "I had forgotten how much fun being terrible at something could be."
        "She put the pieces away without asking for a rematch."
    else:
        "Reina kept the game on the shelf instead of returning it to the cupboard."
        r "Perhaps another day."
    "There was a faint rectangular mark on the lid where somebody had removed a label."
    "I couldn't remember ever seeing the label itself."
    $ uwf_set_flag("chapter_06_completed", True)
    jump uwf_reina_chapter_07

label uwf_reina_chapter_07:
    $ uwf_set_chapter(7)
    $ uwf_set_day(217)
    $ uwf_set_scene("reina_research")
    scene black
    with fade
    centered "Chapter 7\nA Promise Between Us"
    scene bg clubroom_sunset
    with dissolve
    play music audio.reina_theme fadeout 1.0 fadein 1.0 if_changed
    play ambience audio.room_tone fadein 1.0 fadeout 0.8 if_changed
    "November 9."
    show reina neutral at sprite_center
    r "I need a second opinion. Preferably one that disagrees with me."
    mc "You've come to the right person."
    "She laid out copies of club records and attendance sheets."
    scene cg reina_research
    with uwf_cg_soft
    $ uwf_unlock_cg("reina_research")
    r "Two different student records have the same identification number. The club inventory lists six members."
    mc "There are five of us."
    r "Exactly. And look at the date on the annual summary. March 19."
    mc "The one we found in July?"
    r "I thought it was a template. It isn't. It contains details of meetings we haven't held yet."
    "One entry described an investigation into discrepancies in the club archive. It listed Reina and me as participants."
    stop music fadeout 1.0
    r "I only started investigating last week."
    menu:
        "Promise to investigate alongside her.":
            $ uwf_record_choice("reina_research", "trust")
            $ uwf_record_relationship_event("reina", "reina_research_partnership", 15)
            mc "Whatever we find, we'll work it out together."
            r "Even if it turns out I've made a ridiculous mistake?"
            mc "Especially then."
            r "Thank you, Haruto."
        "Suggest checking the original records.":
            $ uwf_record_choice("reina_research", "verify")
            $ uwf_record_relationship_event("reina", "reina_research_partnership", 10)
            mc "Let's compare these with the originals before drawing conclusions."
            r "Good. That's precisely what I need."
        "Suggest a clerical error.":
            $ uwf_record_choice("reina_research", "clerical")
            mc "It could still be a mistake."
            r "It could. I intend to find out."
    "We separated the papers into three piles: confirmed, uncertain and unexplained."
    r "We should write down what would convince us we're mistaken. Otherwise we'll only notice evidence that agrees with us."
    mc "You're making a very convincing case for not trusting our own investigation."
    r "That's precisely the point."
    "She handed me a pencil. Our fingers touched, and she looked down at the table."
    r "You can keep that one."
    mc "A promotion?"
    r "A pencil, Haruto."
    "For a moment, the paperwork felt less important than the smile she was trying to hide."
    "Then I noticed that the future entry described two people sitting in this very room."
    $ uwf_discover_memory("impossible_records")
    $ uwf_trigger_horror_event("reina_future_investigation", "memory_contradiction")
    $ uwf_add_character_awareness("reina", 15)
    play music audio.unease fadein 2.0 fadeout 1.0 if_changed
    "There was another line beneath the entry. The name field was blank, but the membership number was six."
    r "Someone is missing from these records."
    "Outside, the last of the sunlight disappeared."
    $ uwf_set_flag("chapter_07_completed", True)
    jump uwf_reina_chapter_08

label uwf_reina_chapter_08:
    $ uwf_set_chapter(8)
    $ uwf_set_day(245)
    $ uwf_set_scene("reina_experiments")
    scene black
    with fade
    centered "Chapter 8\nSomething We Forgot"
    scene bg library
    with dissolve
    play music audio.unease fadein 1.5 fadeout 1.0 if_changed
    play ambience audio.room_tone fadein 1.0 fadeout 0.8 if_changed
    "December 7."
    show reina neutral at sprite_center
    r "I've been testing whether the discrepancies are reproducible."
    "She showed me two photographs of the same attendance sheet, taken minutes apart. One contained six rows. The other contained five."
    mc "Did someone edit the sheet?"
    r "It was on the table in front of me the entire time."
    "She played a recording of a club meeting. Between Aiko's laughter and the sound of a chair scraping, a voice spoke."
    unknown "Don't forget to leave room for me."
    "Reina replayed it. This time there was only silence."
    show reina scared
    r "You heard that, didn't you?"
    mc "Yes."
    "She placed the recorder between us and opened her notebook."
    r "Tell me what you heard. Don't look at what I wrote."
    mc "Someone asking us to leave room for her."
    "Reina turned the notebook around. The same sentence was written there."
    r "Two independent observations."
    mc "Can we save a copy?"
    r "I already did. Three copies. All silent."
    "She pressed play once more. Aiko laughed. A chair scraped."
    "The pause seemed longer than it should have been."
    r "I used to think a recording was better evidence than a memory."
    mc "And now?"
    r "Now I'm not sure what either of them is worth."
    $ uwf_trigger_horror_event("reina_changed_recording", "memory_contradiction")
    scene bg clubroom_night
    with fade
    $ uwf_set_day(249)
    $ uwf_set_scene("reina_discovery")
    "December 11."
    "Reina had found an unfamiliar diagnostics page linked from the school archive. She asked me to stay while she examined it."
    scene cg reina_discovery
    with uwf_cg_emotional
    $ uwf_unlock_cg("reina_discovery")
    play music audio.dread fadeout 1.0 fadein 1.0 if_changed
    "The screen displayed a list of entries that looked nothing like school records."
    system_voice "ENVIRONMENT: ACADEMIC_RECONSTRUCTION"
    system_voice "SUBJECT COUNT: 06"
    system_voice "ACTIVE ENTITIES: 05"
    system_voice "MEMORY CONSISTENCY: DEGRADED"
    system_voice "ENTITY_06: SUPPRESSED"
    r "Subject count? What does that mean?"
    "A list of archived sessions scrolled past. Each began in April. Each ended before the following school year."
    r "These dates... they repeat. There are so many of them."
    "Reina stopped scrolling."
    r "Look at the final column. Every session has the same termination date."
    mc "March nineteenth."
    "She tried to open one of the entries. The cursor stopped moving."
    "A new line appeared, then vanished before I could finish reading it."
    r "Did you touch anything?"
    mc "No."
    "The clock in the corner of the screen was no longer advancing."
    system_voice "UNAUTHORISED ACCESS DETECTED"
    play sound audio.error
    system_voice "RESTORING ENVIRONMENT"
    scene bg clubroom_night
    with dissolve
    show reina shocked at sprite_center
    "The page vanished. The archive returned to its ordinary login screen."
    $ uwf_discover_memory("system_anomaly")
    $ uwf_trigger_horror_event("reina_diagnostics", "visual_glitch")
    $ uwf_add_character_awareness("reina", 25)
    r "I've spent three days trying to prove that I'm wrong."
    mc "About what?"
    r "About whether either of us should exist."
    menu:
        "Reassure her that their experiences still matter.":
            $ uwf_record_choice("reina_reassurance", "real")
            $ uwf_record_relationship_event("reina", "reina_identity_reassurance", 10)
            mc "I don't know what those records mean. But I know you're here, and I know what we've shared matters to me."
            show reina sad
            r "I wish that were something I could measure."
            mc "Not everything has to be."
        "Promise to keep looking for answers.":
            $ uwf_record_choice("reina_reassurance", "answers")
            $ uwf_record_relationship_event("reina", "reina_identity_reassurance", 5)
            mc "We don't have enough evidence yet. We'll keep looking."
            r "Right. One question at a time."
        "Insist it was just a software error.":
            $ uwf_record_choice("reina_reassurance", "deny")
            $ uwf_add_affection("reina", -5)
            mc "It was probably just a bug."
            r "I hope you're right."
    "We packed our things in silence."
    "At the door, Reina stopped and looked back at the table."
    r "If I forget this conversation, will you tell me about it?"
    mc "I'll try."
    r "Even if I tell you that you're being ridiculous?"
    mc "Especially then."
    "She nodded, but didn't move for another few seconds."
    "For once, she seemed reluctant to be the first person to leave."
    $ uwf_set_phase("awareness")
    $ uwf_set_flag("chapter_08_completed", True)
    jump uwf_reina_chapter_09

label uwf_reina_chapter_09:
    $ uwf_set_chapter(9)
    $ uwf_set_day(287)
    $ uwf_set_scene("reina_confession")
    scene black
    with fade
    centered "Chapter 9\nBefore Tomorrow Comes"
    scene bg library
    with dissolve
    play music audio.reina_theme fadeout 1.0 fadein 1.0 if_changed
    play ambience audio.room_tone fadein 1.0 fadeout 0.8 if_changed
    "January 18."
    show reina sad at sprite_center
    "Reina had stopped bringing lunch to the library. Her notebooks were filled with dates instead of equations."
    mc "When did you last sleep properly?"
    r "That's irrelevant."
    mc "Not to me."
    "I closed the folder in front of her. She looked ready to argue, then sighed."
    r "I keep thinking that if I find the right explanation, I'll stop being afraid."
    mc "You can take a break without giving up."
    mc "It's your birthday, isn't it?"
    r "You remembered."
    mc "I was going to get you a clock, but I thought you'd spend the evening taking it apart."
    "I placed a small bookmark on the table instead."
    r "You didn't need to get me anything."
    mc "I know."
    "She examined the bookmark, then tucked it carefully into her notebook."
    r "Thank you."
    "For the first time that afternoon, she closed the archive without being asked."
    $ uwf_request_checkpoint()
    if uwf_can_confess("reina"):
        if persistent.uwf_reduced_motion:
            show reina sad at sprite_center, uwf_motion_still
        else:
            show reina sad at sprite_center, uwf_romantic_approach
        pause 0.8
        if persistent.uwf_reduced_motion:
            scene cg reina_confession at uwf_motion_still
        else:
            scene cg reina_confession at uwf_cg_slow_zoom
        with uwf_cg_romantic
        $ uwf_unlock_cg("reina_confession")
        play music audio.confession fadeout 1.0 fadein 1.0 if_changed
        r "There's another problem. I've been trying to ignore it for months."
        r "It's distracting. Irrational. Extremely inconvenient."
        mc "Sounds serious."
        r "I started saving you a seat before I had a sensible reason to."
        r "Then I began choosing books because I thought you might enjoy arguing about them."
        r "And when something frightened me, you were the first person I wanted to tell."
        r "I kept waiting for a more convincing explanation."
        "She looked at me, her expression unusually unguarded."
        r "I think I'm in love with you. Actually, no. I know I am."
        menu:
            "Tell Reina you love her too.":
                $ uwf_record_choice("reina_confession", "accept")
                $ uwf_complete_confession("reina")
                $ uwf_record_relationship_event("reina", "reina_romantic_decision", 20)
                mc "I love you too."
                r "Even after all of this?"
                mc "Because you're the most stubborn person I've ever met. And because I wouldn't change that."
                r "That's a remarkably poor argument."
                "She reached for my hand anyway."
                "Her fingers were cold. She held on a little tighter."
                r "I had prepared several possible responses to this conversation."
                mc "And?"
                r "None of them included being this happy."
                "We stayed there until the librarian reminded us that the building was closing."
            "Tell her you cannot return her feelings.":
                $ uwf_record_choice("reina_confession", "reject")
                $ uwf_add_affection("reina", -15)
                mc "I'm sorry. I don't feel the same way."
                r "I understand. Thank you for being clear."
    else:
        r "I'm grateful you've been willing to listen. I don't say that often enough."
        mc "Any time, Reina."
        $ uwf_set_flag("reina_confession_unavailable", True)
    scene bg library
    with fade
    $ uwf_set_day(291)
    $ uwf_set_scene("reina_memory_interference")
    show reina neutral at sprite_center
    if uwf_has_confessed("reina"):
        play music audio.romance fadeout 1.0 fadein 1.0 if_changed
        "For a few days, our study sessions became excuses to sit closer together."
        "We started exchanging books instead of assignments. Reina left tiny notes between the pages of mine."
        "Most were objections to the author's reasoning. One simply said that a passage reminded her of me."
        mc "Is this your idea of a love letter?"
        show reina embarrassed
        r "It's an annotation."
        mc "A very affectionate annotation."
        r "Read the book."
        "She leaned against my shoulder while I did."
        r "What if what I feel for you was decided before we met?"
        mc "Would that make what you feel now any less important?"
        r "No. I don't think it would."
    else:
        "We returned to our investigation, a little more carefully than before."
        r "I don't want these questions to ruin everything else."
    stop music fadeout 1.0
    r "I found something else in the archive. If the dates are correct, then we were never supposed to—{nw}"
    $ uwf_trigger_horror_event("reina_interrupted_memory", "memory_contradiction")
    $ uwf_add_character_awareness("reina", 20)
    if horror_effects_enabled and persistent.uwf_horror_effects:
        show reina corrupted at sprite_center
        with dissolve
        pause 0.4
    show reina neutral at sprite_center
    with dissolve
    r "Have you finished your mathematics assignment?"
    mc "What?"
    r "The assignment. It's due tomorrow."
    mc "Reina, what were you just telling me?"
    show reina neutral
    r "I was asking about your homework. Are you feeling alright?"
    "The folder between us was empty."
    play music audio.dread fadein 2.0 fadeout 1.0 if_changed
    "I remembered what she had said. I remembered every word. Why didn't she?"
    $ uwf_set_phase("corruption")
    $ uwf_set_flag("chapter_09_completed", True)
    $ uwf_set_flag("reina_route_story_completed", True)
    stop music fadeout 2.0
    stop ambience fadeout 1.0
    scene black
    with fade
    if renpy.has_label("uwf_chapter_10"):
        jump expression "uwf_chapter_10"
    centered "End of Reina's route — Chapters 5–9.\n\nThe story continues in Chapter 10."
    return
