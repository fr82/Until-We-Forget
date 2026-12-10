# Until We Forget — Chapter 10.
label uwf_chapter_10:
    $ uwf_set_chapter(10)
    $ uwf_set_day(308)
    $ uwf_set_scene("february_awakening")
    scene black
    with fade
    centered "Chapter 10\nThe Girl Who Never Was"
    $ uwf_request_checkpoint()
    scene bg bedroom_morning
    with dissolve
    play music audio.unease fadein 2.0 fadeout 1.0 if_changed
    play ambience audio.room_tone fadein 1.0 fadeout 0.8 if_changed
    "February 8. Monday."
    "There were forty days until the graduation ceremony."
    "I had written that number on a piece of paper beside my bed. Underneath it, in handwriting that looked like mine, someone had written: Don't count."
    "I folded the paper and put it in my pocket."
    "I opened the drawer where I kept the letters we had written to our future selves."
    "Mine was still sealed. I could remember the question inside it."
    "Are you still friends with everyone?"
    "For some reason, the word everyone bothered me more than the question itself."
    "I counted the names I knew. Then I counted them again."
    "I put the envelope back without opening it."
    scene bg corridor
    with fade
    play ambience audio.school_ambience fadein 1.0 fadeout 0.8 if_changed
    "The school bell rang twice. Nobody seemed to notice the second bell."
    "At the end of the corridor, the clubroom door stood open."
    scene bg clubroom
    with dissolve
    $ uwf_set_scene("sixth_chair_investigation")
    "Six chairs. Five names. I counted them again."
    if current_route == "hana":
        show hana sad at sprite_center
        h "I brought an extra cup again."
        mc "Who was it for?"
        h "I don't know. I even remembered how much sugar to put in it."
        "She set the cup beside the empty chair."
        h "What if I've been waiting for someone who isn't coming?"
        mc "Then we should find out who."
        h "Will you stay while we look?"
        if uwf_has_confessed("hana"):
            mc "Of course. You're not doing this alone."
            show hana happy
            "She took my hand, holding it a little tighter than usual."
        else:
            mc "We're friends. I'll help."
        h "The rooftop promise felt like a goodbye. Maybe it wasn't the first one."
        h "I found a recipe in my notebook yesterday. Six portions."
        h "There was a little star beside one of them. I think it meant no strawberries."
        mc "Do any of us dislike strawberries?"
        h "No. That's why I can't stop thinking about it."
        "She turned the extra cup until its handle faced the empty chair."
        h "I wish I could remember what she liked instead."
    elif current_route == "reina":
        show reina neutral at sprite_center
        r "I've stopped trusting the digital register."
        "She laid six slips of paper on the table. Five had names."
        r "The sixth entry keeps disappearing. So I wrote the entries down by hand."
        mc "And the blank one?"
        r "It was not blank when I started."
        if uwf_has_confessed("reina"):
            r "I also wrote down what I told you in January. I refuse to let that disappear."
            mc "You don't need a record of that. I remember."
            show reina blushing
        else:
            mc "We'll keep a second copy of everything."
        r "Whatever is happening, we need evidence that survives it."
        "She placed her pencil across the blank slip."
        r "I can remember the pressure of writing something here. Even the length of the name."
        mc "But not the letters?"
        r "Correct. It is like remembering the answer to a calculation without remembering the calculation itself."
        "For once, she didn't reach for another sheet of paper."
        r "I am beginning to think that losing the evidence is not the worst part."
    elif current_route == "aiko":
        show aiko sad at sprite_center
        a "I printed the pictures. Actual paper. No deleting them by accident."
        "She spread the photographs across the table."
        a "Look at my arm. I'm leaning on somebody. Who leans on thin air?"
        mc "Do you remember taking it?"
        a "I remember laughing. I remember someone complaining about the camera."
        if uwf_has_confessed("aiko"):
            a "And I remember you saying you loved me. That one's staying right here."
            "She tapped her chest."
        else:
            mc "Let's see what else you remember."
        a "I don't want anybody else to disappear."
        "She turned over a photograph. On the back were six small tally marks."
        a "I used to count everyone before taking a group picture."
        mc "So nobody would be left out?"
        a "Exactly. I hated being the person who wasn't in the picture."
        "Her thumb rested on the sixth mark."
        a "What if somebody was counting me, too?"
    elif current_route == "miyu":
        show miyu sad at sprite_center
        m "There's a character missing from my manuscript."
        mc "The boy?"
        m "No. Someone who was always beside him."
        "She opened a page. There was a gap between two lines of dialogue."
        m "I remember her laughing at the ending. She said I should write a happier one."
        if uwf_has_confessed("miyu"):
            mc "Whatever happens, our story matters too."
            show miyu happy
            m "Thank you for remembering that."
        else:
            mc "Maybe we can work out what happened to her."
        m "I think the missing pages are trying to tell us something."
        "She showed me the dedication on the first page."
        "For the person who read my stories before anyone else."
        mc "Do you remember writing that?"
        m "I remember being nervous about showing her."
        m "And I remember that she didn't laugh at me."
        "Miyu closed the book carefully, as though someone might still be reading it."
    else:
        "Someone had left a notebook on the empty chair. Its first page had been torn out."
    $ uwf_set_scene("corrupted_group_photo")
    stop music fadeout 1.0
    stop ambience fadeout 1.0
    "I opened the photograph we had taken in June."
    scene cg group_photo
    with uwf_cg_soft
    "There we were. The afternoon I thought I remembered perfectly."
    "But the space between us suddenly seemed too wide."
    "I remembered Aiko insisting that we take another picture at graduation."
    "The same room. The same people."
    "At the time, I had thought it was a wonderfully simple promise."
    "Now I found myself studying the edges of the photograph instead of the faces."
    "Why had I left so much room beside me?"
    "My hand had been raised slightly, as if someone had just pulled away from it."
    scene cg group_photo_corrupted
    with dissolve
    call uwf_visual_distortion from _call_uwf_visual_distortion
    $ uwf_unlock_cg("group_photo_corrupted")
    $ uwf_trigger_horror_event("chapter10_photo_contradiction", "memory_contradiction")
    play music audio.dread fadein 2.0 fadeout 1.0 if_changed
    "An outline. A place where someone should have been."
    "I could almost remember moving aside to make room for her."
    "I blinked. The outline remained."
    "I tried to remember the sound of the shutter, the jokes, the exact moment we had all stopped moving."
    "There was laughter I could not assign to anyone."
    "The harder I concentrated, the more familiar it became."
    "I was not discovering a stranger. I was failing to recognise a friend."
    if current_route == "hana":
        h "I know that feeling. Like missing somebody before they've even left."
    elif current_route == "reina":
        r "The photograph is different, but its date hasn't changed."
    elif current_route == "aiko":
        a "That's her. The person I was trying to fit into the frame."
    elif current_route == "miyu":
        m "I've seen this picture in a dream. She was standing there."
    $ uwf_set_scene("connecting_memories")
    scene bg clubroom
    with dissolve
    "I tried to arrange everything I remembered into something that made sense."
    if uwf_has_memory("forgotten_promise") and uwf_has_memory("repeated_farewell"):
        "A promise on the rooftop. The unbearable familiarity of saying goodbye. Perhaps the pain belonged to more than one afternoon."
    if uwf_has_memory("impossible_records") and uwf_has_memory("system_anomaly"):
        "Six entries in the records, five remaining. Something had deliberately removed the last one."
    if uwf_has_memory("missing_photograph") and uwf_has_memory("forgotten_voice"):
        "The missing shoulder in Aiko's photograph. The girl laughing in the recording. Both belonged to someone who had been here."
    if uwf_has_memory("recurring_dream") and uwf_has_memory("previous_timeline"):
        "The manuscript and the dreams suggested that these fragments might belong to years I had already lived."
    menu:
        "Try to remember the missing person.":
            $ uwf_record_choice("chapter10_response", "remember")
            mc "I don't want to pretend that empty chair means nothing."
        "Ask what we can prove.":
            $ uwf_record_choice("chapter10_response", "evidence")
            mc "Let's start with the things that haven't disappeared."
        "Admit that I'm frightened.":
            $ uwf_record_choice("chapter10_response", "fear")
            mc "I'm afraid of what we'll find. But I need to know."
    if uwf_can_discover_yuna():
        $ uwf_set_scene("yuna_name")
        "The voice in the recording returned to me. Not the words this time. The person behind them."
        "A name surfaced before I could stop it."
        mc "Yuna."
        $ uwf_discover_yuna()
        $ uwf_trigger_horror_event("chapter10_yuna_name", "yuna_revelation")
        stop music fadeout 1.0
        if current_route == "hana":
            h "Yuna... I think I used to make tea for her."
        elif current_route == "reina":
            r "Amamiya. Yuna Amamiya. Why do I know that?"
        elif current_route == "aiko":
            a "Yuna! That's who was behind the camera!"
        elif current_route == "miyu":
            m "That's the name that was missing from my story."
        $ uwf_set_scene("yuna_memory")
        scene cg yuna_memory
        if horror_effects_enabled and persistent.uwf_horror_effects and persistent.uwf_flashing_effects:
            with uwf_cg_memory
        else:
            with uwf_cg_emotional
        play music audio.yuna_theme fadein 2.0 fadeout 1.0 if_changed
        $ uwf_unlock_cg("yuna_memory")
        "For a moment, the clubroom was gone."
        "A familiar smile. Cherry blossoms caught in the wind. Someone walking beside me as though she had always belonged there."
        y "You're going to be late again, Haruto."
        mc "You could have gone ahead."
        y "And miss the opportunity to complain about you? Never."
        "I remembered laughing. I remembered her waiting."
        y "Did you bring your notebook?"
        mc "Which one?"
        y "The one for the club. You promised to write something today."
        mc "Nothing interesting happened yesterday."
        y "Then write that down. Not every memory has to be exciting."
        "She walked backwards for a few steps, grinning at me."
        y "One day you'll miss being bored at school. Just you wait."
        mc "That sounds extremely unlikely."
        y "I'll remind you when we're old."
        "Another fragment surfaced: the clubroom, six chairs, a notebook passed around the table."
        "She had been the one who insisted that everyone write something."
        "I remembered her leaning over Miyu's manuscript, arguing with Reina about a game, and laughing when Aiko pointed a camera at her."
        "I remembered how easily she made room for people."
        "And then the memory returned to the street, to the girl walking beside me."
        y "See you tomorrow!"
        "The memory ended before I could answer."
        $ uwf_remember_yuna()
        scene bg clubroom
        with fade
        "Yuna Amamiya. I knew her name now. But I still couldn't remember why she was gone."
        "I said her name again, quietly, to make sure I could still say it."
        "There was a strange ache in my chest. I wanted to tell her about the club, about the photographs, about everything she had missed."
        "But I couldn't remember the last time I had seen her."
        "Every time I reached for that memory, I found myself thinking about something else."
        "I looked at the empty chair. For the first time, leaving it empty felt wrong."
    else:
        "I tried to give the face a name. Nothing came."
        "I could feel the shape of the memory, but not the person inside it."
        "I tried to picture the missing person's handwriting, or the way they might have laughed."
        "Nothing stayed long enough for me to recognise it."
        "I wondered how many ordinary days I had lost without even noticing."
        if current_route == "hana":
            h "It's alright. We don't have to remember everything today."
        elif current_route == "reina":
            r "We are missing evidence. Guessing won't bring it back."
        elif current_route == "aiko":
            a "Then we'll keep looking. I won't throw these pictures away."
        elif current_route == "miyu":
            m "Maybe another part of the story is still waiting to be read."
    $ uwf_set_scene("world_outside")
    scene bg corridor
    with fade
    stop music fadeout 1.0
    "The bell rang again. The corridor was empty."
    "Beyond the windows, the clouds had stopped moving."
    "I waited for footsteps, for a teacher to ask why we were still here."
    "There was only the hum of the lights."
    "I looked at the clock, then at the window, then back at the clock."
    "The second hand had not moved."
    "Somewhere behind me, the bell began again."
    if horror_effects_enabled and persistent.uwf_horror_effects:
        play sound audio.school_bell
    "I counted the intervals between the notes."
    "The last note never came."
    stop sound fadeout 0.4
    stop ambience fadeout 0.5
    if horror_effects_enabled and persistent.uwf_horror_effects:
        $ renpy.pause(1.0)
    "I waited until I could no longer tell whether the silence had lasted seconds or minutes."
    if horror_effects_enabled and persistent.uwf_horror_effects:
        scene bg corridor_corrupted
        with dissolve
        call uwf_visual_distortion from _call_uwf_visual_distortion_1
        play sound audio.glitch
    "For a moment, the far end of the corridor looked like a photograph that had failed to load."
    $ uwf_trigger_horror_event("chapter10_corridor_anomaly", "visual_glitch")
    $ uwf_set_phase("corruption")
    play music audio.dread fadein 1.0 fadeout 1.0 if_changed
    "Something was trying to keep the school exactly as it had been."
    "And for the first time, I wondered whether it was trying to keep me here too."
    $ uwf_set_flag("chapter_10_completed", True)
    stop music fadeout 2.0
    scene black
    with fade
    if renpy.has_label("uwf_chapter_11"):
        jump expression "uwf_chapter_11"
    centered "End of Chapter 10\nThe story continues in Chapter 11."
    return
