# Until We Forget — Aiko route, Chapters 5–9.
default uwf_aiko_display_name = "Aiko"
define uwf_aiko_fading = Character("uwf_aiko_display_name", dynamic=True, color="#f49ac2", callback=dialogue_sound_callback)

label uwf_aiko_route:
    $ uwf_set_chapter(5)
    $ uwf_set_day(124)
    $ uwf_set_scene("aiko_summer")
    $ uwf_aiko_display_name = "Aiko"
    scene black
    with fade
    centered "Chapter 5\nCloser Than Yesterday"
    scene bg street
    with dissolve
    play music audio.aiko_theme fadein 2.0 fadeout 1.0 if_changed
    play ambience audio.city_ambience fadein 1.0 fadeout 0.8 if_changed
    "August 7. Friday."
    "Aiko had sent me a list of twenty things we absolutely had to do before summer ended."
    show aiko happy at sprite_center, sprite_entrance
    a "Number one! Find the best ice cream in town."
    mc "And number two?"
    a "Find someone willing to pay for it. Congratulations!"
    mc "I feel like I've been recruited under false pretences."
    if persistent.uwf_reduced_motion:
        show aiko laughing at sprite_center, uwf_motion_still
    else:
        show aiko laughing at sprite_center, sprite_bounce
    a "You signed up for the Memory Club. This is memory-making."
    menu:
        "Make a summer bucket list together.":
            $ uwf_record_choice("aiko_summer", "together")
            $ uwf_record_relationship_event("aiko", "aiko_summer_adventures", 10)
            mc "Let's add something neither of us has tried before."
            a "Yes! Finally, someone with vision."
        "Offer to buy the ice cream.":
            $ uwf_record_choice("aiko_summer", "ice_cream")
            $ uwf_record_relationship_event("aiko", "aiko_summer_adventures", 5)
            a "My favourite sponsor!"
        "Suggest a shorter outing.":
            $ uwf_record_choice("aiko_summer", "short")
            mc "Maybe just one thing today."
            a "Fine. Quality over quantity!"
    "We spent the afternoon wandering without much of a plan. She photographed a crooked sign, a sleeping cat and the remains of my ice cream."
    mc "Why that last one?"
    a "Evidence of a successful mission."
    show aiko laughing
    a "Next mission: find the ugliest souvenir in town."
    mc "What are we going to do with it?"
    a "Give it a loving home in the clubroom."
    "We settled on a ceramic cat with one enormous eye and a rather judgemental expression."
    mc "It looks like Reina when I forget my homework."
    a "Exactly! We'll call it Professor."
    "Aiko wrapped it carefully in newspaper."
    mc "You're surprisingly serious about this."
    a "Of course. Professor has a family now."
    "At the station, she checked the list again."
    a "We only did three things."
    mc "There are other Saturdays."
    show aiko happy
    with Dissolve(0.2)
    a "Then I'm reserving one. You can't escape."
    "She waved until the train doors closed. I found myself smiling at my reflection in the window."
    "Later that evening, she sent me a photograph of Professor sitting beside her dinner."
    "I sent back a picture of my empty plate."
    "Her reply arrived almost immediately: 'Terrible composition. Excellent commitment.'"
    scene bg courtyard
    with fade
    $ uwf_set_day(155)
    $ uwf_set_scene("aiko_courtyard_photography")
    stop ambience fadeout 1.0
    play ambience audio.school_ambience fadein 1.0 fadeout 0.8 if_changed
    "September 7."
    show aiko happy at sprite_center
    a "Smile!"
    play sound audio.camera_shutter
    mc "You could at least count to three."
    a "You look like a hostage when you know it's coming."
    scene cg aiko_courtyard
    with uwf_cg_soft
    $ uwf_unlock_cg("aiko_courtyard")
    a "Here. Your turn."
    menu:
        "Take a candid photograph of her smiling.":
            $ uwf_record_choice("aiko_courtyard", "candid")
            $ uwf_record_relationship_event("aiko", "aiko_courtyard_photography", 10)
            play sound audio.camera_shutter
            mc "That's a good one. You look like yourself."
            a "Hey! That's supposed to be my line."
        "Ask her to teach you about composition.":
            $ uwf_record_choice("aiko_courtyard", "learn")
            $ uwf_record_relationship_event("aiko", "aiko_courtyard_photography", 5)
            a "Okay, lesson one: don't cut off my head."
        "Hand the camera back.":
            $ uwf_record_choice("aiko_courtyard", "return")
            mc "I think you're better at this."
            a "Practice makes perfect, you know."
    scene bg courtyard
    with dissolve
    show aiko happy at sprite_center
    a "Here's a proper lesson. Pick something in the courtyard. Anything."
    mc "That drainpipe."
    a "An inspired choice. Now make me care about it."
    "I crouched until a small flower growing beside the pipe came into view."
    play sound audio.camera_shutter
    a "Oh! That's actually quite nice."
    mc "You sound disappointed."
    a "I'm worried about the competition."
    "She showed me how changing the angle removed the distracting windows behind it."
    mc "How long did it take you to learn all this?"
    a "Years of taking awful pictures. I still take loads of them."
    a "You only see the ones I like."
    mc "I'd like to see the awful ones too."
    show aiko embarrassed
    with Dissolve(0.2)
    a "Maybe when I trust you with my professional reputation."

    show aiko neutral at sprite_center
    with Dissolve(0.2)
    "While scrolling through the photographs, I noticed one of an empty chair in the clubroom."
    mc "What's this one for?"
    a "Huh. I don't remember taking that."
    "She shrugged and continued scrolling."
    $ uwf_trigger_horror_event("aiko_empty_chair_photo", "deja_vu")
    $ uwf_set_flag("chapter_05_completed", True)
    jump uwf_aiko_chapter_06

label uwf_aiko_chapter_06:
    $ uwf_set_chapter(6)
    $ uwf_set_day(182)
    $ uwf_set_scene("aiko_emotional_support")
    scene black
    with fade
    centered "Chapter 6\nBehind Your Smile"
    scene bg clubroom_sunset
    with dissolve
    play music audio.sunset fadeout 1.0 fadein 1.0 if_changed
    play ambience audio.room_tone fadein 1.0 fadeout 0.8 if_changed
    "October 5."
    "Everyone had gone home except Aiko. For once, she wasn't taking pictures."
    show aiko sad at sprite_center
    mc "Long day?"
    a "I'm just tired. Don't worry, I'll be funny again tomorrow."
    mc "You don't have to be funny."
    a "People like me when I'm fun. What happens when I'm not?"
    "She looked at the camera on the table without reaching for it."
    a "At lunch today I didn't really feel like talking. Someone asked if I was angry with them."
    a "So I made a joke. Then another one."
    mc "That sounds exhausting."
    a "It's easier than explaining that nothing's wrong. Or that I don't know what's wrong."
    "Outside, a sports team was packing away its equipment. We listened to the distant voices for a while."
    a "Sorry. This isn't much of an afternoon."
    menu:
        "You don't have to make me laugh for me to enjoy being with you.":
            $ uwf_record_choice("aiko_support", "accept")
            $ uwf_record_relationship_event("aiko", "aiko_emotional_support", 15)
            mc "You don't have to make me laugh for me to enjoy being with you."
            show aiko shocked
            a "Even when I'm like this?"
            mc "Especially when you need someone to listen."
            show aiko happy
            a "That's unfair. Now you're going to make me cry."
        "Offer to sit with her for a while.":
            $ uwf_record_choice("aiko_support", "sit")
            $ uwf_record_relationship_event("aiko", "aiko_emotional_support", 5)
            mc "We can just sit here. No pressure."
            a "Thanks. That sounds nice."
        "Tell her to cheer up.":
            $ uwf_record_choice("aiko_support", "cheer_up")
            $ uwf_add_affection("aiko", -5)
            mc "Come on, tomorrow will be better."
            a "Yeah. Probably."
    "She turned the camera strap around her wrist."
    a "I used to have friends who promised we'd always keep in touch. Then we moved schools."
    a "Eventually I stopped getting replies."
    a "At first I sent pictures of everything. My new classroom, my lunch, the ridiculous uniform."
    a "Then I started checking whether they'd seen the messages instead of enjoying the things I was photographing."
    "She rubbed a frayed edge of the strap."
    a "I don't blame them. They had new lives too."
    a "But I wish I'd known which afternoon was the last one."
    a "Pictures don't forget people. That's why I like them."
    mc "Where did you get that strap?"
    a "A friend gave it to me. My first proper camera strap."
    show aiko neutral
    a "Funny. I can remember the wrapping paper, but not her face."
    menu:
        "Ask about the memories she wants to keep.":
            $ uwf_record_choice("aiko_past", "memories")
            $ uwf_record_relationship_event("aiko", "aiko_past_trust", 10)
            mc "What would you want to remember about today?"
            a "That someone stayed."
        "Compliment the camera strap.":
            $ uwf_record_choice("aiko_past", "strap")
            $ uwf_record_relationship_event("aiko", "aiko_past_trust", 5)
            a "It's a little worn, but I like it."
        "Change the subject.":
            $ uwf_record_choice("aiko_past", "change")
            mc "Should we lock up?"
            a "Yeah, let's go."
    scene bg clubroom
    with fade
    show aiko neutral at sprite_center
    "A few days later, Aiko came to the club without her camera."
    a "Forgot it at home. Apparently the world hasn't ended."
    mc "Professor will have to survive without his portrait."
    show aiko laughing
    a "He'll be devastated."
    "We spent the afternoon sorting the club's letters to the future. Aiko drew a tiny cat on her envelope."
    "When the conversation died down, she didn't rush to fill the silence."
    "It was a small thing. I was glad she felt comfortable enough to do it."
    $ uwf_set_flag("chapter_06_completed", True)
    jump uwf_aiko_chapter_07

label uwf_aiko_chapter_07:
    $ uwf_set_chapter(7)
    $ uwf_set_day(215)
    $ uwf_set_scene("aiko_first_date")
    scene black
    with fade
    centered "Chapter 7\nA Promise Between Us"
    scene bg street
    with dissolve
    play music audio.aiko_theme fadeout 1.0 fadein 1.0 if_changed
    play ambience audio.city_ambience fadein 1.0 fadeout 0.8 if_changed
    "November 7. Saturday."
    show aiko happy at sprite_center
    a "No schoolwork. No club paperwork. Just us today."
    mc "Is this a date?"
    show aiko blushing
    with Dissolve(0.35)
    a "Maybe. Depends on how good you are at winning arcade prizes."
    "We visited a little arcade, browsed shops and stopped for drinks. I lost spectacularly at a rhythm game."
    a "I promise not to upload that video. Probably."
    mc "I demand a rematch. Preferably at something requiring no rhythm."
    a "Claw machine?"
    "Three attempts later, the machine had swallowed most of my coins."
    a "You're aiming for the head. Try the tag."
    "On the next attempt, a small pink rabbit dropped into the prize chute."
    mc "Our combined scientific expertise has prevailed."
    show aiko happy
    with Dissolve(0.2)
    a "Reina would be proud. Or horrified."
    "I offered her the rabbit."
    if persistent.uwf_reduced_motion:
        show aiko blushing at sprite_center, uwf_motion_still
    else:
        show aiko blushing at sprite_center, uwf_romantic_approach
    with Dissolve(0.35)
    a "For me?"
    mc "Unless you think Professor needs company."
    a "Nope. This one's mine."
    "She clipped it to her bag before we left the arcade."
    "At the next crossing, she caught my sleeve so we wouldn't get separated in the crowd."
    "She didn't immediately let go when we reached the other side."
    scene cg aiko_date
    with uwf_cg_soft
    $ uwf_unlock_cg("aiko_date")
    a "You know, I was actually nervous about today."
    mc "You? Nervous?"
    a "Don't sound so surprised!"
    a "I changed my outfit three times. Then I nearly missed the train."
    mc "I spent ten minutes deciding whether to bring an umbrella."
    a "That's your version of romance, isn't it? Weather preparedness."
    mc "It's a valuable skill."
    a "Well, I'm glad you came."
    "She looked down at her drink, smiling without making another joke."
    a "I didn't really care which shops we went to."
    menu:
        "Tell her you want to remember this day together.":
            $ uwf_record_choice("aiko_date", "promise")
            $ uwf_record_relationship_event("aiko", "aiko_first_date", 15)
            mc "Let's remember today, even when we're old and terrible at arcade games."
            a "Deal. Although you're already terrible."
        "Suggest another outing sometime.":
            $ uwf_record_choice("aiko_date", "again")
            $ uwf_record_relationship_event("aiko", "aiko_first_date", 10)
            a "I'll start planning!"
        "Thank her for a fun afternoon.":
            $ uwf_record_choice("aiko_date", "thanks")
            mc "Today was fun. Thanks."
            a "You're welcome."
    scene bg street_night
    with fade
    show aiko neutral at sprite_center
    a "Look, I found an old picture from spring."
    "There were five of us, with a gap beside Aiko. Her arm was raised as though resting on someone's shoulder."
    mc "Was somebody standing there?"
    show aiko shocked
    a "I thought..."
    "She zoomed in. There was nothing but the background."
    stop music fadeout 1.0
    a "That's weird. I could've sworn there was someone."
    mc "Maybe it was taken with a timer and someone moved."
    a "But look at my hand. I'm holding something."
    "Her fingers curved around empty air."
    a "I remember laughing because someone complained I was pulling their hair."
    mc "Who?"
    "She opened her mouth, then closed it."
    a "I don't know. I can remember the joke better than the person."
    "She checked the photographs immediately before and after it. The same gap appeared in both."
    a "Let's go home."
    $ uwf_discover_memory("missing_photograph")
    $ uwf_trigger_horror_event("aiko_missing_photo", "memory_contradiction")
    $ uwf_set_phase("awareness")
    "She put the camera away. For the first time that day, she didn't ask for another photograph."
    $ uwf_set_flag("chapter_07_completed", True)
    jump uwf_aiko_chapter_08

label uwf_aiko_chapter_08:
    $ uwf_set_chapter(8)
    $ uwf_set_day(249)
    $ uwf_set_scene("aiko_forgotten_voice")
    scene black
    with fade
    centered "Chapter 8\nSomething We Forgot"
    scene bg clubroom
    with dissolve
    play music audio.unease fadein 2.0 fadeout 1.0 if_changed
    play ambience audio.room_tone fadein 1.0 fadeout 0.8 if_changed
    "December 11."
    show aiko scared at sprite_center
    a "Haruto, listen to this. I found an old recording."
    "She pressed play. A girl's voice came from the speaker."
    "Unknown girl" "Aiko! Stop filming me!"
    a "Never! This is going in our graduation video!"
    "Unknown girl" "You're impossible."
    mc "Who was that?"
    a "I don't know. Listen again."
    "She replayed it. This time, only Aiko's voice remained."
    stop music fadeout 1.0
    a "No. No, it was right there."
    $ uwf_discover_memory("forgotten_voice")
    $ uwf_trigger_horror_event("aiko_voice_erased", "memory_contradiction")
    $ uwf_add_character_awareness("aiko", 20)
    "Aiko copied the recording to her phone and played it again."
    "The silence where the other voice belonged was exactly the same length."
    a "It isn't just missing. There's still a space for it."
    mc "Could the microphone have cut out?"
    a "Then why did we both hear her?"
    "She opened the file information. The recording had been modified today."
    a "I haven't edited it. I haven't even opened it since summer."
    "She placed the phone face down on the desk."
    a "Can we talk about something else for a minute?"
    mc "Of course."
    "Neither of us could think of anything to say."
    scene bg classroom
    with fade
    $ uwf_set_scene("aiko_missing_register")
    show hana neutral at sprite_left
    show reina neutral at sprite_right
    mc "Has anyone seen Aiko?"
    h "Sorry, who?"
    r "Is that someone from another class?"
    mc "Our friend. She's in the Memory Club."
    h "There are four of us, Haruto."
    "I looked at the register. Her name wasn't there."
    $ uwf_trigger_horror_event("aiko_missing_register", "missing_character")
    scene bg classroom
    with dissolve
    show aiko happy at sprite_center
    a "Morning! Did I miss anything?"
    h "Oh, Aiko! We were just talking about you."
    "I stared at Hana. She smiled as though nothing had happened."
    mc "Hana, what did you just ask me?"
    h "About Aiko, wasn't it?"
    a "Ooh, gossip about me?"
    "I looked at the register again. Aiko's name was back."
    "The spacing between the names looked perfectly ordinary."
    a "Haruto?"
    mc "Sorry. I thought I'd lost something."
    "Aiko's smile faltered. She waited until we were alone before asking me what I meant."
    scene bg courtyard_sunset
    with fade
    show aiko scared at sprite_center
    play music audio.dread fadein 2.0 fadeout 1.0 if_changed
    a "Can you take another picture of me?"
    mc "Of course."
    play sound audio.camera_shutter
    a "Another one. Please."
    play sound audio.camera_shutter
    a "I just want to make sure I'm still there."
    "She studied each image for longer than the last."
    a "Yesterday I couldn't find the picture of us at the arcade."
    a "I know we went. I still have the rabbit."
    "She held up the little charm on her bag."
    a "But what if one day you look at this and don't remember giving it to me?"
    "The camera hung between us. For once, I wished there was a way to answer without words."
    menu:
        "Reassure her that she matters beyond the photographs.":
            $ uwf_record_choice("aiko_reassurance", "remember")
            $ uwf_record_relationship_event("aiko", "aiko_identity_reassurance", 10)
            mc "You're here with me. A photograph isn't what makes you real to me."
            a "Promise you won't forget that?"
            mc "I promise."
        "Offer to keep copies of the photographs.":
            $ uwf_record_choice("aiko_reassurance", "copies")
            $ uwf_record_relationship_event("aiko", "aiko_identity_reassurance", 5)
            a "Okay. That makes me feel a little better."
        "Tell her she's worrying too much.":
            $ uwf_record_choice("aiko_reassurance", "dismiss")
            $ uwf_add_affection("aiko", -5)
            a "I wish I could stop."
    $ uwf_set_flag("chapter_08_completed", True)
    jump uwf_aiko_chapter_09

label uwf_aiko_chapter_09:
    $ uwf_set_chapter(9)
    $ uwf_set_day(280)
    $ uwf_set_scene("aiko_confession")
    scene black
    with fade
    centered "Chapter 9\nBefore Tomorrow Comes"
    scene bg courtyard_sunset
    with dissolve
    play music audio.aiko_theme fadeout 1.0 fadein 1.0 if_changed
    show aiko sad at sprite_center
    "January 11."
    a "I wanted to tell you something before I lose my nerve."
    $ uwf_request_checkpoint()
    if uwf_can_confess("aiko"):
        if persistent.uwf_reduced_motion:
            show aiko sad at sprite_center, uwf_motion_still
        else:
            show aiko sad at sprite_center, uwf_romantic_approach
        pause 0.8
        if persistent.uwf_reduced_motion:
            scene cg aiko_confession at uwf_motion_still
        else:
            scene cg aiko_confession at uwf_cg_slow_zoom
        with uwf_cg_romantic
        $ uwf_unlock_cg("aiko_confession")
        play music audio.confession fadeout 1.0 fadein 1.0 if_changed
        a "I'm scared of disappearing. I'm scared you'll forget me."
        a "But I don't want being scared to be the reason I never say this."
        a "Remember when we bought that stupid cat?"
        a "I spent the whole train ride home thinking about the next time I'd see you."
        a "And at the arcade, I wanted to hold your hand. I pretended the crowd was the reason."
        a "I used to think I had to give people a reason to keep me around."
        a "With you, sometimes I can just sit there. I don't have to be interesting every second."
        a "I want more days like that. Not just more pictures of them."
        a "So... I love you, Haruto."
        menu:
            "Tell Aiko you love her too.":
                $ uwf_record_choice("aiko_confession", "accept")
                $ uwf_complete_confession("aiko")
                $ uwf_record_relationship_event("aiko", "aiko_romantic_decision", 20)
                mc "I love you too, Aiko. Not just the smiling version of you. All of you."
                a "You really know how to ruin my makeup."
                "She laughed through her tears and took my hand."
                a "So I can officially steal your chips now?"
                mc "Within reasonable limits."
                a "Terrible boyfriend."
                "She squeezed my hand, still smiling."
                a "Can we stay here a little longer?"
                mc "As long as you like."
                "For once, neither of us reached for the camera."
            "Tell her you cannot return her feelings.":
                $ uwf_record_choice("aiko_confession", "reject")
                $ uwf_add_affection("aiko", -15)
                mc "I'm sorry. I don't feel the same way."
                a "Okay. Thanks for telling me the truth."
                "She took a moment to steady her breathing."
                a "I might need a little time. Is that okay?"
                mc "Of course."
                "I didn't try to turn her disappointment into a joke."
    else:
        a "Thanks for being my friend. I don't think I say that enough."
        mc "You don't have to thank me."
        $ uwf_set_flag("aiko_confession_unavailable", True)
    scene bg courtyard
    with fade
    $ uwf_set_day(291)
    $ uwf_set_scene("aiko_identity_suppression")
    show aiko neutral at sprite_center
    if uwf_has_confessed("aiko"):
        "For a few days, we tried to enjoy being together without thinking about the strange photographs."
        "We had shared lunches, walked to the station and argued over which photograph deserved a place in the club archive."
        a "Hana says we're disgustingly cute."
        mc "An objective assessment?"
        a "Obviously. She's a qualified expert."
        "She showed me the rabbit charm, now accompanied by a tiny paper heart."
        a "I made that during maths. Don't tell Reina."
        mc "Your secret is safe."
        "She leaned against my shoulder and raised the camera."
        a "Our first picture as a couple. Ready?"
    else:
        a "One more picture for the club archive?"
    play sound audio.camera_shutter
    stop music fadeout 1.0
    stop ambience fadeout 0.8
    if horror_effects_enabled and persistent.uwf_horror_effects:
        play sound audio.heartbeat volume 0.35
    a "Wait. Why can't I see myself?"
    $ uwf_trigger_horror_event("aiko_entity_suppression", "character_corruption")
    $ uwf_add_character_awareness("aiko", 30)
    if uwf_is_aware():
        system_voice "MEMORY CONTRADICTION DETECTED"
        system_voice "SOURCE: ENTITY_AIKO"
        system_voice "EMOTIONAL DISTRESS THRESHOLD EXCEEDED"
        system_voice "CORRECTIVE ACTION: ENTITY SUPPRESSION"
    if horror_effects_enabled and persistent.uwf_horror_effects:
        show aiko corrupted at sprite_center
        with dissolve
        call uwf_visual_distortion from _call_uwf_visual_distortion_6
    $ uwf_aiko_display_name = "Ai_o"
    uwf_aiko_fading "Haruto? Can you hear me?"
    mc "I'm right here."
    if horror_effects_enabled and persistent.uwf_horror_effects:
        show aiko corrupted2 at sprite_center
        with dissolve
        call uwf_visual_distortion from _call_uwf_visual_distortion_7
    $ uwf_aiko_display_name = "A___"
    uwf_aiko_fading "Please don't look away."
    $ uwf_aiko_display_name = "???"
    uwf_aiko_fading "I don't want to disappear."
    hide aiko
    with dissolve
    $ uwf_aiko_display_name = ""
    uwf_aiko_fading "Haruto..."
    "For a moment, I was standing alone."
    "The camera was still warm in my hand."
    "I tried to say her name. The first syllable came easily. The second seemed to slip away before I could finish it."
    "I looked at the little rabbit lying on the ground."
    "The arcade. The prize chute. Her laughter."
    mc "Aiko."
    "I repeated it, afraid of what would happen if I stopped."
    stop sound fadeout 0.5
    show aiko scared at sprite_center
    with dissolve
    $ uwf_aiko_display_name = "Aiko"
    a "What happened?"
    mc "Aiko!"
    a "Why are you looking at me like that?"
    "I held on to her hand. I couldn't explain why I was so afraid to let go."
    play music audio.dread fadein 2.0 fadeout 1.0 if_changed
    $ uwf_set_phase("corruption")
    $ uwf_set_flag("chapter_09_completed", True)
    $ uwf_set_flag("aiko_route_story_completed", True)
    stop music fadeout 2.0
    stop ambience fadeout 1.0
    scene black
    with fade
    if renpy.has_label("uwf_chapter_10"):
        jump expression "uwf_chapter_10"
    centered "End of Aiko's route — Chapters 5–9.\n\nThe story continues in Chapter 10."
    return
