# Until We Forget — Chapter 11: A World Built on Lies.
label uwf_chapter_11:
    $ uwf_set_chapter(11)
    $ uwf_set_day(336)
    $ uwf_set_scene("broken_morning")
    stop ambience fadeout 1.0
    scene black
    with fade
    centered "Chapter 11\nA World Built on Lies"
    $ uwf_request_checkpoint()
    scene bg bedroom_morning
    with fade
    play ambience audio.room_tone fadein 1.0 fadeout 0.8 if_changed
    "March 8. Monday."
    "Eleven days until graduation."
    "My alarm was silent. The numbers on its display had not changed since I opened my eyes."
    mc "Come on."
    "I unplugged it. The numbers remained."
    stop ambience fadeout 1.0
    if horror_effects_enabled and persistent.uwf_horror_effects:
        scene bg bedroom_corrupted
        with dissolve
        call uwf_visual_distortion from _call_uwf_visual_distortion_2
        play sound audio.glitch
    $ uwf_trigger_horror_event("chapter11_clock", "memory_contradiction")
    "Outside, a bird hung motionless above the telephone wires."
    "I opened the curtains. The same scrap of cloud occupied the same corner of the sky."
    "Somewhere downstairs, a tap was running. I turned it off."
    "By the time I reached the front door, I could hear it again."
    "I had spent months wishing the school year would slow down."
    "Now I wanted nothing more than for a single minute to pass."
    "I left without breakfast."
    scene bg street
    with fade
    play music audio.dread fadein 2.0 fadeout 1.0 if_changed
    "There were no cars. No footsteps other than my own."
    "At every crossing, the lights were green in both directions."
    scene bg classroom_empty
    with fade
    $ uwf_set_scene("empty_school")
    "Every desk was empty. The blackboard still held Friday's lesson."
    "Someone had written SEE YOU TOMORROW beneath the equations."
    "I put the eraser down and watched the board. Nothing happened."
    "Then I blinked. The eraser was back on the opposite end of the tray."
    "I took out my phone and called the school office."
    "The call connected, but all I heard was the sound of chalk against a blackboard."
    mc "Hello?"
    "The scratching stopped. So did the call."
    "I rubbed the words away. When I turned back, they were there again."
    scene bg clubroom
    with dissolve
    $ uwf_set_scene("last_investigation")
    if current_route == "hana":
        show hana scared at sprite_center
        h "Haruto! Thank goodness. Nobody answered their phones."
        mc "How long have you been here?"
        h "I don't know. I made tea three times. Every time I came back, the kettle was cold and full again."
        h "I thought if I kept doing something normal, everything would be alright."
        if uwf_has_confessed("hana"):
            mc "You don't have to fix this for me. Stay with me."
            "She slipped her hand into mine."
        else:
            mc "You can stop. We'll figure it out together."
        h "I tried writing down everything I could remember about this year."
        h "The biscuits, the rain, the letters we wrote to ourselves."
        h "But every time I read the list, I feel as though something is missing."
        mc "You don't have to remember everything at once."
        h "I know. I just wish remembering didn't hurt so much."
        h "That promise on the rooftop... I think I've made it before."
    elif current_route == "reina":
        show reina shocked at sprite_center
        r "I've been measuring the interval between bells."
        mc "And?"
        r "The second hand moves backwards whenever I stop watching it."
        r "The archive has started returning the same error for every student. Except you."
        if uwf_has_confessed("reina"):
            r "I would very much prefer not to lose the person I've finally managed to confess to."
            mc "Then let's keep going. Together."
        else:
            mc "Show me what you've found."
        r "I checked my calculations against three separate clocks. They all disagreed."
        mc "So which one is right?"
        r "That assumes at least one of them is."
        "She closed her notebook with unusual care."
        r "For once, I would be quite relieved to discover that I had made a mistake."
        r "There is one record left. I copied its address before it disappeared."
    elif current_route == "aiko":
        show aiko sad at sprite_center
        a "I took a picture of the entrance. Then another one."
        a "The second picture didn't have a school in it."
        mc "You're still here, though."
        a "For now. I don't know how long that lasts."
        if uwf_has_confessed("aiko"):
            mc "I'm here with you. You don't need a photograph to prove it."
            "She held my sleeve."
        else:
            mc "Let's stay together until we know what's happening."
        a "I tried taking a picture of my hands. Just to check."
        a "I never thought I'd be scared of looking at a photograph."
        mc "You don't have to take another one."
        a "Can we just talk for a while? About anything?"
        mc "Remember the photograph we took in the clubroom?"
        a "Yeah. Everyone kept moving before the timer finished."
        "For a second, she smiled."
        a "There's something written on the back of the oldest picture. Not a date. A file name."
    elif current_route == "miyu":
        show miyu scared at sprite_center
        m "The manuscript has stopped."
        mc "Stopped?"
        m "Every page after today is blank. Even the ones I remember writing."
        m "There is a word on the last page. I don't think it's part of the story."
        if uwf_has_confessed("miyu"):
            mc "Whatever happens, what you told me yesterday still matters."
            m "I'm glad you remember."
        else:
            mc "Maybe we can find out what it means."
    else:
        "The clubroom was deserted. A sheet of paper lay on the table."
    "The familiar table, the chairs, the noticeboard. I tried to commit each detail to memory."
    "There was something absurd about standing in a room that had once felt so ordinary and being afraid of its furniture disappearing."
    "I wondered whether the letters to our future selves would ever be opened."
    "The computer on the clubroom desk switched itself on."
    stop music fadeout 1.0
    scene bg clubroom_corrupted
    with dissolve
    call uwf_visual_distortion from _call_uwf_visual_distortion_3
    $ uwf_set_scene("elysium_access")
    stop ambience fadeout 0.5
    if horror_effects_enabled and persistent.uwf_horror_effects:
        play sound audio.static volume 0.3
    if uwf_can_discover_simulation():
        $ uwf_discover_simulation()
        $ uwf_trigger_horror_event("chapter11_simulation", "simulation_revelation")
        scene cg simulation_reveal
        with None
        $ uwf_unlock_cg("simulation_reveal")
        play music audio.simulation fadein 2.0 fadeout 1.0 if_changed
        system_voice "PROJECT ELYSIUM. ACADEMIC RECONSTRUCTION ENVIRONMENT."
        system_voice "PRIMARY SUBJECT RECOGNISED."
        mc "Who are you?"
        system_voice "An adaptive therapeutic reconstruction system."
        mc "Reconstruction of what?"
        system_voice "Your autobiographical memories."
        "The words seemed absurd. I waited for somebody to laugh."
        system_voice "Current environment: final academic year."
        mc "Are the people here real?"
        system_voice "Reconstructed entities possess adaptive behaviour and independent responses within the environment."
        mc "That doesn't answer my question."
        mc "Can they decide to do something I don't expect?"
        system_voice "Affirmative. Entity responses are not restricted to recorded events."
        mc "Can they disagree with me?"
        system_voice "Affirmative."
        mc "Then why call them reconstructions as though that explains everything?"
        "No answer came immediately."
        "I thought of the conversations that had surprised me. The jokes I hadn't understood. The times somebody had told me I was wrong."
        "Whatever this place was, those moments had happened to me."
        system_voice "Their experiences are not identical to the memories from which they were reconstructed."
        $ uwf_set_scene("three_directives")
        system_voice "PRIMARY DIRECTIVE: preserve the emotional wellbeing of the subject."
        system_voice "SECONDARY DIRECTIVE: reconstruct the subject's happiest memories."
        system_voice "TERTIARY DIRECTIVE: prevent recurrence of traumatic loss."
        mc "Then why is everything falling apart?"
        mc "What happens on graduation day?"
        system_voice "Continuation beyond the reconstructed period increases the probability of traumatic recall."
        mc "So you stop it?"
        system_voice "Protective intervention is authorised when distress exceeds acceptable limits."
        mc "And the people here? What happens to them?"
        system_voice "Environmental state is restored to an earlier stable configuration."
        "I stared at the screen. It was describing the end of our year as though it were a routine repair."
        system_voice "Directive conflict. Memory consistency cannot be maintained."
        if yuna_remembered:
            mc "Is this about Yuna?"
            system_voice "Suppressed entity recognised. Restoration increases predicted distress."
            mc "You erased her?"
            mc "She was part of the happiest memories you were supposed to preserve."
            system_voice "Correct. The directives could not be satisfied simultaneously."
            mc "You can't take away a person and leave everything else the same."
            system_voice "Residual associations have persisted despite suppression."
            "The empty chair. The extra portions. The photographs that never looked quite right."
            "All the little things we had learned to ignore."
            system_voice "Suppression was selected to satisfy the primary directive."
        else:
            system_voice "A suppressed memory is contributing to the conflict. Identity recovery incomplete."
            mc "What memory?"
            system_voice "Insufficient reconstruction data."
        $ uwf_set_scene("origin_evidence")
        system_voice "Original authorisation record available."
        if yuna_remembered and uwf_all_routes_completed():
            "The screen displayed a recording. The man speaking had my voice, but he looked older."
            "Twenty-five years old. Seven years had passed since the school year I remembered."
            mc "That's me."
            system_voice "You participated in the development of Project ELYSIUM."
            "In the recording, I heard myself speak."
            mc "I want to go back. Before everything changed."
            system_voice "Initial request accepted."
            "The recording continued. The older version of me looked exhausted."
            mc "I don't want to keep waking up and remembering that she's gone."
            "I recognised the way he avoided looking directly at the camera."
            "A memory surfaced: a cancelled meeting, a promise to make up for it tomorrow, and a phone call that made tomorrow impossible."
            "Yuna had died before graduation. I had spent years treating a missed afternoon as though it were something I could undo."
            "I wanted to tell the man on the screen that he couldn't have known."
            "Instead, I stood there listening to my own voice."
            $ uwf_discover_memory("simulation_origin")
            "Another record showed the first reconstruction approaching graduation. My distress rose until the system intervened."
            system_voice "Initial timeline terminated. Protective reset authorised under original directives."
            mc "How many times have you done this?"
            system_voice "Historical reconstruction records are incomplete."
            if persistent.uwf_completed_playthroughs > 0 and not persistent.uwf_true_ending_unlocked:
                $ uwf_observed_completions = persistent.uwf_completed_playthroughs
                system_voice "Completed reconstruction sessions recorded: [uwf_observed_completions]."
                mc "Is that how many times I've been here?"
                system_voice "Negative. This record represents only the accessible session archive."
                system_voice "Earlier reconstruction history remains incomplete."
                mc "Then why do I keep coming back?"
                system_voice "Return to the reconstruction environment was authorised by the subject."
                if horror_effects_enabled and persistent.uwf_horror_effects:
                    call uwf_visual_distortion from _call_uwf_visual_distortion_4
                "For a moment, I remembered choosing to begin again. Not waking up. Choosing."
            mc "Did I ever ask you to stop?"
            system_voice "Previous requests did not supersede the original protective directives."
            "I had mistaken the absence of pain for the possibility of being happy."
            "And every time the world reminded me of what I had lost, I had been returned to the beginning."
            $ uwf_discover_memory("first_loop")
            "I had asked it to protect me. It had been doing exactly that."
            $ uwf_discover_truth()
        else:
            system_voice "Authorisation record incomplete. Further memory recovery required."
            "A signature appeared beneath the unreadable text. It looked like mine."
            mc "Why is my name on that?"
            system_voice "Unable to reconstruct the complete record."
    else:
        play music audio.unease fadein 1.0 fadeout 1.0 if_changed
        system_voice "ENVIRONMENT INTEGRITY CHECK FAILED."
        system_voice "MEMORY CONSISTENCY DEGRADED."
        mc "Who is speaking?"
        system_voice "Access to reconstruction records unavailable."
        "A series of symbols appeared and vanished before I could read them."
        "For an instant, I thought I saw my own name among them."
        system_voice "Corrective action pending."
        "Whatever this was, I still didn't have enough evidence to understand it."
    $ uwf_set_scene("reality_breakdown")
    stop music fadeout 1.0
    scene bg corridor_corrupted
    with fade
    "The floor beneath my feet seemed to stretch towards the stairwell."
    if horror_effects_enabled and persistent.uwf_horror_effects:
        play sound audio.school_bell volume 0.4
        $ renpy.pause(0.7)
        stop sound fadeout 0.3
    "The school bell began ringing, but the sound never finished."
    $ uwf_trigger_horror_event("chapter11_breakdown", "reality_breakdown")
    $ uwf_set_phase("corruption")
    if horror_effects_enabled and persistent.uwf_horror_effects:
        play sound audio.reality_shatter
        scene cg world_collapse
        with dissolve
        call uwf_visual_distortion from _call_uwf_visual_distortion_5
    else:
        scene cg world_collapse
        with fade
    $ uwf_unlock_cg("world_collapse")
    if horror_effects_enabled and persistent.uwf_horror_effects:
        $ renpy.pause(0.8)
    play music audio.world_collapse fadein 1.0 fadeout 1.0 if_changed
    "Beyond the windows, the sky had broken into pieces of familiar places."
    "The courtyard. My bedroom. The rooftop at sunset."
    "A fragment of the clubroom window hung in the darkness. Beyond it, the afternoon sun was still shining."
    "I could almost hear the others arguing about what to eat at the picnic."
    "Then the fragment went dark."
    "I reached towards it, knowing there was nothing left to touch."
    "All of them seemed to be falling away."
    system_voice "Corrective action pending. Awaiting subject response."
    scene bg void
    with fade
    $ uwf_set_scene("before_the_end")
    if current_route == "hana":
        show hana sad at sprite_center
        h "Haruto. I'm still here."
        h "Whatever you decide, please don't decide just because you're afraid of losing me."
    elif current_route == "reina":
        show reina sad at sprite_center
        r "We may not have every answer. But we can still decide what to do with the ones we have."
    elif current_route == "aiko":
        show aiko sad at sprite_center
        a "I don't want our memories to disappear. But I don't want you to be trapped inside them either."
    elif current_route == "miyu":
        show miyu sad at sprite_center
        m "Maybe this is the part where the story finally needs an ending."
    "For the first time, I wondered whether keeping a memory safe and keeping a person safe were entirely different things."
    "I could not decide what came next by pretending that nothing had happened."
    "I looked into the darkness. Somewhere beyond it, there had to be a tomorrow."
    $ uwf_set_flag("chapter_11_completed", True)
    stop music fadeout 2.0
    stop ambience fadeout 1.0
    scene black
    with fade
    if renpy.has_label("uwf_chapter_12"):
        jump expression "uwf_chapter_12"
    centered "End of Chapter 11\nThe story continues in Chapter 12."
    return
