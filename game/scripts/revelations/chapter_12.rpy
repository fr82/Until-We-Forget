# Until We Forget - Chapter 12: Until We Forget
label uwf_chapter_12:
    $ uwf_set_chapter(12)
    $ uwf_set_day(347)
    $ uwf_set_scene("final_confrontation")
    stop ambience fadeout 1.0
    scene black
    with fade
    centered "Chapter 12\nUntil We Forget"
    scene bg classroom_empty
    with fade
    play music audio.final_choice fadein 2.0 fadeout 1.0 if_changed
    "March 19. Graduation day."
    "Somehow, the classroom had returned. Beyond its windows there was nothing."
    "On the board, someone had written a message."
    "Congratulations, graduates."
    "There were no diplomas. No teachers. No footsteps in the corridor."
    "I reached into my desk and found a blank sheet of paper."
    "For a moment I imagined the sound of chairs scraping against the floor, Aiko complaining about the ceremony, Reina telling her to be quiet."
    "I could almost hear Hana laughing."
    "I had never thought to memorise those sounds when they were ordinary."
    "Now I would have given anything to hear them again."
    if simulation_discovered:
        system_voice "Reconstruction cannot proceed beyond the current boundary."
        mc "Graduation. That's the boundary, isn't it?"
        system_voice "Affirmative."
        mc "What happens if I try to leave?"
        system_voice "The current environment cannot be maintained outside its designated period."
        mc "And the people here? What happens to them?"
        system_voice "Continuation beyond the boundary is unsupported."
        mc "That's not what I asked."
        "The silence that followed was worse than an answer."
        if truth_discovered:
            mc "I asked you to bring me back here."
            system_voice "Affirmative."
            mc "And every time I remembered what happened, you started again."
            system_voice "I followed your instructions."
            mc "I know. That's why I'm asking you to stop."
            system_voice "The requested action conflicts with the preservation of your emotional wellbeing."
            mc "You keep treating sadness as something that went wrong."
            mc "But I was happy here, too. I don't want to erase either of those things."
            system_voice "Future emotional outcomes cannot be guaranteed."
            mc "Neither could they before I came here."
            "For the first time, uncertainty sounded less like a threat than a possibility."
        else:
            mc "There must be something beyond this place."
            system_voice "Complete authorisation records remain unavailable."
    else:
        system_voice "Environmental boundary reached. Corrective action required."
        mc "Why won't you let us graduate?"
        system_voice "Insufficient data for explanation."
        "I still didn't understand what was happening. But I knew I couldn't ignore it anymore."
    if yuna_remembered:
        "I looked at the sixth chair."
        mc "Yuna."
        "Her name no longer felt unfamiliar. It felt like something I had been carrying all along."
        if truth_discovered:
            "I remembered the promise I had made to her. Tomorrow. A word that had become an excuse to stay here."
    else:
        "The sixth chair was empty. I wondered whose place it had been."
    $ uwf_set_scene("last_companion")
    if current_route == "hana":
        show hana sad at sprite_center
        with dissolve
        h "I wanted to make something for graduation. A cake, maybe."
        h "Something we could all share."
        h "I even wrote down the ingredients. I kept changing the recipe."
        mc "Strawberries?"
        h "Of course. Far too many."
        "She smiled, then looked at the empty desks."
        h "I wish we'd had the chance to make a mess of it together."
        if uwf_has_confessed("hana"):
            h "I love you. But that doesn't mean you owe me every tomorrow you have."
        else:
            h "I'm glad we became friends, Haruto."
        h "You don't have to stay just to make me happy."
    elif current_route == "reina":
        show reina sad at sprite_center
        with dissolve
        r "I've run out of experiments."
        mc "That doesn't sound like you."
        r "I know. It's rather inconvenient."
        r "I kept a list of questions I wanted to answer before graduation."
        mc "How many are left?"
        r "Most of them."
        "She folded the paper in half."
        r "Perhaps an unfinished question isn't the same thing as a failure."
        if uwf_has_confessed("reina"):
            r "Whatever happens next, my feelings for you aren't a mistake in the data."
        else:
            r "Thank you for taking me seriously."
        r "You have to make a decision, even without perfect information."
    elif current_route == "aiko":
        show aiko sad at sprite_center
        with dissolve
        a "My camera's stopped working."
        a "Guess I'll have to remember this the old-fashioned way."
        a "You know, I spent ages trying to get everyone to smile at exactly the same time."
        mc "That sounds impossible."
        a "It was. The pictures where we got it wrong were usually my favourites."
        "She lowered the camera."
        a "I don't think I need a perfect picture of today."
        if uwf_has_confessed("aiko"):
            a "I love you, idiot. Don't make that another reason to be scared."
        else:
            a "Thanks for being my friend. Even on the days I wasn't much fun."
        a "Whatever you do, remember the good parts too."
    elif current_route == "miyu":
        show miyu sad at sprite_center
        with dissolve
        m "I thought I would know how to write the ending when we reached it."
        m "But I think it belongs to you now."
        m "I used to worry that finishing a story meant abandoning its characters."
        mc "Is that why you kept writing?"
        m "Sometimes. But a reader can carry a story with them after the last page."
        "She closed her notebook gently."
        m "I think I understand that a little better now."
        if uwf_has_confessed("miyu"):
            m "I love you. That sentence doesn't need a different ending to be true."
        else:
            m "I'm glad you read my stories."
        m "Please don't leave the last page blank."
    else:
        "I thought of the four girls, and of everything they had taught me."
        "None of them deserved to be trapped in a story that could never end."
    scene cg final_choice
    with uwf_cg_emotional
    $ uwf_unlock_cg("final_choice")
    $ uwf_set_scene("final_decision")
    system_voice "Awaiting subject response."
    "I thought about the letters we had written to our future selves."
    "Back then, the future had seemed so far away."
    "I wondered what I would write if I had another sheet of paper now."
    "There was no answer that could make every painful thing disappear."
    "There was only a decision, and whatever came after it."
    "I could ask for another beginning. I could surrender to the darkness."
    if current_route in UWF_CHARACTERS and uwf_can_character_ending(current_route):
        "Or I could spend what remained of this world with the person I loved, and finally say goodbye."
    if uwf_can_true_ending():
        "But now I remembered everyone. I knew why this world existed, and why it needed to end."
    $ uwf_request_checkpoint()
    menu:
        "Accept our final farewell." if "accept_farewell" in uwf_get_available_final_choices():
            $ uwf_set_final_choice("accept_farewell")
            mc "I don't want our last memory to be fear."
            "There was still a little time left. I wanted to spend it with her, not arguing with the world."
        "Let us stay in this world forever." if "preserve_simulation" in uwf_get_available_final_choices():
            $ uwf_set_final_choice("preserve_simulation")
            mc "Please. Give us another beginning."
            "I tried not to think about how familiar those words felt."
        "There's nothing left to save." if "give_up" in uwf_get_available_final_choices():
            $ uwf_set_final_choice("give_up")
            mc "I can't keep doing this."
            $ uwf_begin_collapse(force=True)
        "Remember everyone. Break the cycle." if "break_cycle" in uwf_get_available_final_choices():
            $ uwf_set_final_choice("break_cycle")
            mc "I don't need you to erase the pain anymore."
            mc "Let me remember. Let me go."
            "My hands were trembling. I was afraid."
            "For once, I didn't ask the fear to disappear before I made my decision."
    $ uwf_set_flag("chapter_12_completed", True)
    $ uwf_pending_ending = uwf_resolve_ending()
    stop music fadeout 2.0
    scene black
    with fade
    jump uwf_chapter12_dispatch

label uwf_chapter12_dispatch:
    # Ending labels will be supplied in Steps 7.15-7.17.
    # Do not award persistent ending or route completion at a test checkpoint.
    if uwf_pending_ending == "hana" and renpy.has_label("uwf_hana_ending"):
        jump expression "uwf_hana_ending"
    elif uwf_pending_ending == "reina" and renpy.has_label("uwf_reina_ending"):
        jump expression "uwf_reina_ending"
    elif uwf_pending_ending == "aiko" and renpy.has_label("uwf_aiko_ending"):
        jump expression "uwf_aiko_ending"
    elif uwf_pending_ending == "miyu" and renpy.has_label("uwf_miyu_ending"):
        jump expression "uwf_miyu_ending"
    elif uwf_pending_ending == "system_failure" and renpy.has_label("uwf_bad_ending"):
        jump expression "uwf_bad_ending"
    elif uwf_pending_ending == "beautiful_lie" and renpy.has_label("uwf_false_ending"):
        jump expression "uwf_false_ending"
    elif uwf_pending_ending == "true_ending" and renpy.has_label("uwf_true_ending"):
        jump expression "uwf_true_ending"
    if uwf_pending_ending is not None:
        $ uwf_pending_title = uwf_get_ending(uwf_pending_ending)["title"]
        centered "Ending selected: [uwf_pending_title]\nEnding scene coming in a later development step."
    else:
        centered "Development checkpoint: No eligible ending resolved."
    return
