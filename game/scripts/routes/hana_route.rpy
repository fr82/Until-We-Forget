# Until We Forget — Hana route, Chapters 5–9.
label uwf_hana_route:
    $ uwf_set_chapter(5)
    $ uwf_set_day(124)
    $ uwf_set_scene("hana_summer")
    scene black
    with fade
    centered "Chapter 5\nCloser Than Yesterday"
    scene bg street
    with dissolve
    play music audio.hana_theme fadein 2.0 fadeout 1.0 if_changed
    play ambience audio.city_ambience fadein 1.0 fadeout 0.8 if_changed
    "August 7. Friday."
    "Hana had suggested meeting near the little bakery on our way to school. Without uniforms and timetables, it felt strangely like meeting her for the first time."
    show hana happy at sprite_center, sprite_entrance
    h "You're early!"
    mc "I thought I'd try being reliable for a change."
    h "Oh dear. What happened to Haruto?"
    "She held up a paper bag containing two pastries. One was slightly crushed."
    h "I bought your favourite. Unfortunately, I sat on it."
    mc "A limited edition, then."
    show hana laughing
    h "Very limited."
    menu:
        "Suggest making this a regular outing.":
            $ uwf_record_choice("hana_summer", "regular")
            $ uwf_record_relationship_event("hana", "hana_summer_together", 10)
            mc "We should do this more often. Just the two of us."
            show hana blushing
            h "I'd really like that."
        "Thank her for remembering your favourite.":
            $ uwf_record_choice("hana_summer", "thanks")
            $ uwf_record_relationship_event("hana", "hana_summer_together", 5)
            mc "You remembered. Thanks, Hana."
            h "Of course!"
        "Ask about the others' holidays.":
            $ uwf_record_choice("hana_summer", "group")
            h "Aiko keeps sending me pictures of ice cream. I think she's having fun."
    "We spent the afternoon talking about everything except school. Hana told me about a flowerpot she'd rescued from her neighbour's rubbish, and I told her about my spectacular failure to cook rice."
    h "You know, I could teach you."
    mc "Only if you have good insurance."
    show hana laughing
    h "First lesson. You have to stop treating the kitchen like a laboratory."
    mc "Reina would disagree."
    h "Reina would measure the rice with a ruler."
    "We found a bench in the shade and divided the remaining pastry between us."
    "Hana produced a little notebook from her bag. The pages were covered in recipes, some crossed out so thoroughly that they were impossible to read."
    mc "Is that your secret cookbook?"
    show hana embarrassed
    with Dissolve(0.2)
    h "It's more of a record of disasters."
    mc "Then I could contribute an entire chapter."
    h "You can contribute by tasting things."
    mc "A position of enormous responsibility."
    "She turned to a page with a drawing of a strawberry cake."
    h "Remember what we talked about before the holidays? Making something just because I wanted to?"
    mc "The strawberries?"
    h "Exactly. I finally tried it. It leaned to one side, but it tasted wonderful."
    mc "And you actually ate some?"
    h "Two slices."
    mc "I'm impressed."
    h "Three, technically."
    "She smiled with a little more pride than embarrassment."
    "We watched the people passing the bakery. A father carried a sleeping child, and a cyclist stopped to let an elderly woman cross the road."
    h "I like days like this. Nothing important has to happen."
    mc "Then we're doing exceptionally well."
    h "You know what I mean."
    "I did. There was something comforting about not having to fill every silence."
    if uwf_has_choice("hana_summer", "regular"):
        h "Next time, you choose where we go."
        mc "Even if it's somewhere terribly boring?"
        h "Especially then. I want to know what you like."
    else:
        h "We should invite everyone out before school starts again."
        mc "Aiko will insist on documenting every minute."
        h "That's half the fun."
    "When we finally stood up, the shadows had stretched across the pavement."
    h "Thanks for today, Haruto."
    mc "Thank you for the structurally compromised pastry."
    h "I'll never hear the end of that, will I?"
    mc "Absolutely not."
    scene bg bedroom
    with fade
    play music audio.morning fadeout 1.0 fadein 1.0 if_changed
    stop ambience fadeout 1.0
    $ uwf_set_day(139)
    $ uwf_set_scene("hana_summer_messages")
    "August 22."
    "Our messages had become a small ritual. A picture of breakfast. A complaint about the heat. A photograph of the moon that never looked quite like the real thing."
    play sound audio.phone_notification
    h "I tried making those biscuits you liked!"
    mc "How many survived?"
    h "Four. Please don't ask how many I started with."
    "I laughed. It was becoming difficult to imagine a day without hearing from her."
    "A few minutes later, another message arrived."
    h "Are you busy?"
    mc "Currently negotiating with a saucepan."
    h "Send me a picture."
    "I did. Her reply arrived almost immediately."
    h "Haruto. That's a frying pan."
    mc "Negotiations have broken down."
    "She talked me through the recipe one step at a time. By the end, I had something that resembled dinner."
    mc "Your student has survived."
    h "I'm proud of you!"
    "I took a photograph of the plate. It wasn't particularly impressive, but I saved it anyway."
    "Later that evening, she sent me a picture of the strawberry plant on her windowsill."
    h "First new leaf!"
    mc "Congratulations to the leaf."
    h "I'll pass that on."
    "There were no grand declarations in our conversation. Just little pieces of two ordinary days, exchanged across a screen."
    scene bg street
    with fade
    $ uwf_set_day(155)
    $ uwf_set_scene("hana_walk_home")
    play music audio.sunset fadeout 1.0 fadein 1.0 if_changed
    play ambience audio.wind_ambience fadein 1.0 fadeout 0.8 if_changed
    "September 7. School had started again."
    show hana neutral at sprite_center
    "Hana and I walked past the turning towards her house."
    mc "Didn't you miss your street?"
    show hana embarrassed
    with Dissolve(0.2)
    h "I know."
    mc "Is there somewhere else you need to go?"
    h "Not really. I just thought... the longer way might be nice."
    scene cg hana_walk_home
    with uwf_cg_soft
    $ uwf_unlock_cg("hana_walk_home")
    menu:
        "Tell her you want the walk to last longer too.":
            $ uwf_record_choice("hana_walk_home", "together")
            $ uwf_record_relationship_event("hana", "hana_walk_home", 10)
            mc "I was hoping you wouldn't turn off yet."
            h "Really?"
            mc "Really."
            h "Then let's take the long way tomorrow too."
        "Offer to walk her home.":
            $ uwf_record_choice("hana_walk_home", "escort")
            $ uwf_record_relationship_event("hana", "hana_walk_home", 5)
            mc "I'll walk you back when you're ready."
            h "Thank you."
        "Remind her it will get dark soon.":
            $ uwf_record_choice("hana_walk_home", "late")
            h "You're right. I shouldn't keep you."
    "We passed a vending machine humming quietly beside a wall."
    h "Do you remember when we used to save our coins for a drink after school?"
    mc "You always chose the same one."
    h "And you always said you wanted to try something different."
    mc "Then chose the same one."
    h "Exactly."
    "She laughed. I remembered the coins in my pocket, the heat of the pavement, the sound of someone running to catch up with us."
    "That last detail was oddly indistinct. I couldn't remember who had been running."
    h "What are you thinking about?"
    mc "How little we've changed."
    h "I think we've changed quite a lot, actually."
    "She looked at me for a moment before turning back towards the road."
    h "But I'm glad some things stayed the same."
    mc "At this rate, we'll end up walking all the way to—"
    h "The river."
    "I stopped."
    mc "That's exactly what I was going to say."
    h "Was it? I suppose I know you pretty well."
    $ uwf_trigger_horror_event("hana_finished_sentence", "deja_vu")
    "She laughed, and I decided not to think about it."
    $ uwf_set_flag("chapter_05_completed", True)
    jump uwf_hana_chapter_06

label uwf_hana_chapter_06:
    $ uwf_set_chapter(6)
    $ uwf_set_day(182)
    $ uwf_set_scene("hana_overworked")
    scene black
    with fade
    centered "Chapter 6\nBehind Your Smile"
    scene bg clubroom
    with dissolve
    play music audio.clubroom fadeout 1.0 fadein 1.0 if_changed
    play ambience audio.school_ambience fadein 1.0 fadeout 0.8 if_changed
    "October 5. Monday."
    show hana happy at sprite_left
    show aiko neutral at sprite_right
    a "Hana, have you seen my spare memory card?"
    h "In the blue box. I labelled it for you."
    a "You're a lifesaver!"
    hide aiko
    show reina neutral at sprite_right
    r "Did the teacher return our club forms?"
    h "I collected them at lunch. They're in your folder."
    r "Thank you."
    hide reina
    "Hana picked up another pile of papers. Her own homework was still untouched."
    show miyu neutral at sprite_right
    m "Hana, I can put the books away."
    h "It's alright. I know where they go."
    m "So do I. You showed me last week."
    "Miyu held out her hands until Hana reluctantly surrendered the books."
    hide miyu
    "Aiko had left a little packet of sweets beside Hana's bag. Hana picked it up, smiled, and put it away without opening it."
    "I wondered how often she postponed the small things she enjoyed."
    mc "Have you eaten today?"
    show hana embarrassed
    with Dissolve(0.2)
    h "I'll get something later."
    "By the time everyone left, she had volunteered to clean the room as well."
    scene bg classroom_empty
    with fade
    $ uwf_set_scene("hana_emotional_support")
    play music audio.sadness fadeout 1.5 fadein 1.5 if_changed
    show hana sad at sprite_center
    "I found her sitting alone in our classroom, staring at a half-finished worksheet."
    mc "Hana?"
    h "Sorry. I'll be ready in a minute."
    mc "I'm not waiting for anything."
    "I sat beside her. She tried to smile, but her hands were trembling."
    h "It's silly. Everyone has things to do. I shouldn't complain."
    mc "You can complain to me."
    h "If I stop helping everyone... what if they stop needing me?"
    menu:
        "Tell her she doesn't have to earn love.":
            $ uwf_record_choice("hana_support", "unconditional")
            $ uwf_record_relationship_event("hana", "hana_emotional_support", 15)
            mc "You don't have to earn the right to be loved."
            mc "I'd still want to spend time with you if you never did another favour for me."
            show hana crying
            h "I wish I knew how to believe that."
            mc "We can start small. Let me carry those papers."
        "Encourage her to take a break.":
            $ uwf_record_choice("hana_support", "rest")
            $ uwf_record_relationship_event("hana", "hana_emotional_support", 5)
            mc "You need some rest. The work can wait until tomorrow."
            h "Maybe you're right."
        "Tell her everyone gets tired sometimes.":
            $ uwf_record_choice("hana_support", "dismiss")
            $ uwf_add_affection("hana", -5)
            mc "Everyone gets tired. It'll pass."
            h "Right. Sorry."
    "For a while, neither of us spoke."
    "Outside, someone was practising a musical instrument. The same difficult passage began again and again, each attempt a little better than the last."
    h "I don't know how to explain it properly."
    mc "You don't have to explain everything today."
    h "When somebody asks me for something, I know exactly what I'm supposed to do."
    h "When nobody needs anything, I don't really know what to do with myself."
    "She folded the corner of her worksheet, then carefully flattened it again."
    h "Sometimes I make plans for a whole afternoon. Then someone asks for help and I forget the plans ever existed."
    mc "Do you get angry about that?"
    h "Sometimes. Then I feel awful for being angry."
    "I hadn't realised how much effort went into the smile I saw every morning."
    $ uwf_set_scene("hana_past")
    h "My parents work late a lot. When I was little, I used to make dinner before they came home."
    h "They were always so happy when I did. I think I started confusing being helpful with being wanted."
    h "They never asked me to do all of that. I know they love me."
    h "But I remember waiting for the sound of the front door. If dinner was ready, there was something nice to talk about when they came home."
    "She looked down at her hands."
    h "I got very good at finding things to do while I waited."
    mc "That sounds lonely."
    h "It was sometimes."
    "She said it without trying to laugh it off."
    h "There was someone who used to tell me off for that. She'd make me sit down and eat first."
    mc "An old friend?"
    show hana neutral
    h "I think so. That's strange. I can't picture her face."
    menu:
        "Listen and let Hana decide what she needs.":
            $ uwf_record_choice("hana_past", "listen")
            $ uwf_record_relationship_event("hana", "hana_shared_past", 10)
            mc "What would you like to do now? Not what you think you should do."
            h "I'd like to go home. With you, if that's okay."
            mc "Of course."
        "Offer to help with the worksheet.":
            $ uwf_record_choice("hana_past", "worksheet")
            $ uwf_record_relationship_event("hana", "hana_shared_past", 5)
            mc "We could finish this together."
            h "That would help."
        "Change the subject.":
            $ uwf_record_choice("hana_past", "change")
            mc "It's getting late. Shall we go?"
            h "Okay."
    "She left the remaining papers on the desk. It was a tiny decision, but I could tell how much it cost her."
    scene bg corridor
    with dissolve
    show hana neutral at sprite_center
    "At the shoe lockers, Hana stopped and took out her phone."
    h "I'm going to tell everyone I can't organise the next meeting on my own."
    "She typed, deleted the message, and typed it again."
    h "Does this sound rude?"
    mc "Asking people to share the work isn't rude."
    "She sent it before she could change her mind."
    play sound audio.phone_notification
    h "Aiko says she'll bring snacks."
    play sound audio.phone_notification
    h "Reina says she'll prepare the schedule."
    "A third message arrived. Miyu had offered to open the room early."
    show hana happy
    with Dissolve(0.2)
    h "Oh."
    "She stared at the screen for a long moment."
    h "That was easier than I thought."
    "We left the school together. For once, Hana didn't turn back to check whether she'd forgotten a chore."
    $ uwf_set_flag("chapter_06_completed", True)
    jump uwf_hana_chapter_07

label uwf_hana_chapter_07:
    $ uwf_set_chapter(7)
    $ uwf_set_day(224)
    $ uwf_set_scene("hana_rooftop_promise")
    scene black
    with fade
    centered "Chapter 7\nA Promise Between Us"
    scene bg rooftop_sunset
    with dissolve
    play music audio.romance fadeout 1.5 fadein 1.5 if_changed
    play ambience audio.wind_ambience fadein 1.0 fadeout 0.8 if_changed
    "November 16."
    show hana happy at sprite_center
    h "I brought tea. And before you ask, I made some for myself too."
    mc "Progress."
    h "I'm learning."
    "She handed me a warm cup. Below us, the school grounds were turning gold."
    h "I tried a different blend today. Tell me what you think."
    mc "It tastes like tea."
    show hana laughing
    h "An extraordinary review."
    mc "Warm tea. With excellent structural integrity."
    h "You're impossible."
    "She sat beside me, close enough that our shoulders almost touched."
    "From here, we could see the courtyard where Aiko liked to take photographs and the windows of the clubroom."
    h "Do you remember the letters we wrote to ourselves?"
    mc "Mine was mostly a question."
    h "I keep wondering what I'll think when I open mine."
    mc "Hopefully you'll be pleased with yourself."
    h "I hope so."
    "She took a slow sip of tea."
    h "I've started saying no to things sometimes. It still feels strange."
    mc "How's that going?"
    h "Nobody has stopped talking to me."
    mc "A promising result."
    "She smiled, and this time she didn't immediately look away."
    h "I applied for that teaching course."
    mc "The one you told us about in May?"
    h "Mhm. I was worried I wouldn't be good enough. But I think I'd regret not trying."
    mc "I'm proud of you."
    if persistent.uwf_reduced_motion:
        show hana blushing at sprite_center, uwf_motion_still
    else:
        show hana blushing at sprite_center, uwf_gentle_reaction
    with Dissolve(0.35)
    h "You can't just say things like that without warning."
    "She looked towards the horizon."
    h "After graduation, everything will change, won't it?"
    mc "Probably."
    h "Could we come back here? Even just once?"
    h "Not because we have to keep everything the same."
    h "I want to hear about your new life. I want to tell you about mine."
    "She traced a little circle on the lid of her cup."
    h "Maybe we'll have terrible haircuts by then. Or jobs we complain about."
    mc "Speak for yourself. My future haircut will be magnificent."
    show hana laughing
    h "Then I'll look forward to seeing it."
    "The wind lifted the ends of her ribbon. For a moment, the future felt close enough to touch."
    scene cg hana_rooftop
    with uwf_cg_soft
    $ uwf_unlock_cg("hana_rooftop")
    menu:
        "Promise to meet here after graduation.":
            $ uwf_record_choice("hana_promise", "promise")
            $ uwf_record_relationship_event("hana", "hana_rooftop_promise", 15)
            mc "Let's meet here after graduation. Just us. I promise."
            h "I'll remember that."
        "Tell her you'll try to make time.":
            $ uwf_record_choice("hana_promise", "try")
            $ uwf_record_relationship_event("hana", "hana_rooftop_promise", 5)
            mc "I'll try. I'd like to see this place again with you."
            h "I'd like that too."
        "Avoid making a promise you might not keep.":
            $ uwf_record_choice("hana_promise", "uncertain")
            mc "I don't know what things will be like then."
            h "Of course. I understand."
    stop music fadeout 2.0
    "A tear slipped down her cheek."
    mc "Hana?"
    h "Oh. That's embarrassing."
    h "I don't know why I'm crying. Nothing bad happened."
    "She wiped her eyes, then looked at the empty space beside us."
    h "It feels like I've been waiting here for someone for a very long time."
    $ uwf_discover_memory("forgotten_promise")
    $ uwf_trigger_horror_event("hana_rooftop_memory", "memory_contradiction")
    play music audio.sunset fadein 2.0 fadeout 1.0 if_changed
    mc "We don't have to leave yet."
    h "Thank you."
    "We stayed until the tea went cold."
    h "Can I ask you something strange?"
    mc "Go ahead."
    h "Have you ever missed something while it was still happening?"
    "I looked at the fading light over the school."
    mc "I think I know what you mean."
    h "I don't want to spend the whole year worrying about the end of it."
    mc "Then let's just worry about getting downstairs before they lock the door."
    h "Oh! Right!"
    "She gathered the cups in a hurry. The moment passed, but her question stayed with me."
    $ uwf_set_flag("chapter_07_completed", True)
    jump uwf_hana_chapter_08

label uwf_hana_chapter_08:
    $ uwf_set_chapter(8)
    $ uwf_set_day(245)
    $ uwf_set_scene("hana_repeated_greeting")
    scene black
    with fade
    centered "Chapter 8\nSomething We Forgot"
    scene bg street
    with dissolve
    play music audio.school_days fadeout 1.0 fadein 1.0 if_changed
    "December 7. Monday."
    show hana happy at sprite_center
    h "You're early!"
    mc "I thought I'd try being reliable for a change."
    h "Oh dear. What happened to Haruto?"
    "I stared at her."
    mc "We said that before."
    h "Said what?"
    mc "Never mind."
    $ uwf_trigger_horror_event("hana_repeated_greeting", "repeated_dialogue")
    "I tried to recall where I'd heard the exchange. The bakery, perhaps."
    "Even the little pause before her joke had been the same."
    mc "What did you have for breakfast?"
    h "Toast. Why?"
    mc "No reason."
    "That answer was new. I felt absurdly relieved."
    h "You're acting funny today."
    mc "More than usual?"
    h "A little."
    "She adjusted her bag and continued walking. I listened to the rhythm of our footsteps, waiting for something else to repeat. Nothing did."
    scene bg clubroom
    with fade
    $ uwf_set_scene("hana_empty_chair")
    show hana neutral at sprite_center
    "The sixth chair was still there. Hana had placed a cup in front of it."
    mc "Who's that for?"
    h "I..."
    show hana sad
    with Dissolve(0.4)
    h "I must have counted wrong."
    "She took the cup away."
    "There were five names on the list of refreshments. I counted them twice."
    mc "Maybe we used to have another member."
    h "Wouldn't we remember that?"
    "I didn't answer."
    "Hana opened the cupboard and put the spare cup on the shelf. A faint circular mark on the table remained where it had stood."
    h "I keep doing little things like that lately."
    mc "Like what?"
    h "Buying an extra snack. Leaving room on the bench."
    h "I suppose I'm distracted."
    "She tried to laugh. Neither of us joined in."
    scene bg bedroom
    with fade
    $ uwf_set_day(249)
    $ uwf_set_scene("hana_night_message")
    play music audio.night fadeout 1.0 fadein 1.0 if_changed
    play ambience audio.room_tone fadein 1.0 fadeout 0.8 if_changed
    "December 11. 23:48."
    play sound audio.phone_notification
    h "Please don't leave me again."
    h "I don't want to start over."
    stop music fadeout 1.0
    mc "Hana? Are you alright?"
    "The message remained unread. I called her twice. No answer."
    "I typed a third message, then erased it. I didn't want to frighten her if she'd simply fallen asleep."
    "The screen dimmed. I touched it to keep the conversation visible."
    "Again."
    "That was the word I couldn't stop looking at."
    "I tried to remember the last time I'd left her somewhere. The end of a school day, the bakery, the rooftop. None of those memories explained the message."
    "I decided to take a screenshot."
    "Before I could, the clock at the top of the screen changed."
    "At midnight, both messages disappeared from the conversation."
    $ uwf_trigger_horror_event("hana_impossible_message", "memory_contradiction")
    scene bg street
    with fade
    $ uwf_set_day(250)
    $ uwf_set_scene("hana_reassurance")
    show hana happy at sprite_center
    play music audio.unease fadein 2.0 fadeout 1.0 if_changed
    mc "Did you send me something last night?"
    h "Last night? I fell asleep at ten."
    mc "You said you didn't want to start over."
    show hana scared
    h "Why would I say that?"
    "Her expression seemed to slip, as if two different faces occupied the same space."
    if horror_effects_enabled and persistent.uwf_horror_effects:
        show hana corrupted
        pause 0.35
    show hana sad
    $ uwf_trigger_horror_event("hana_first_visual_glitch", "visual_glitch")
    h "Haruto, you're frightening me."
    menu:
        "Reassure her that she isn't alone.":
            $ uwf_record_choice("hana_reassurance", "stay")
            $ uwf_record_relationship_event("hana", "hana_reassurance", 10)
            mc "I'm sorry. Whatever happened, you don't have to deal with it alone."
            h "Can we just walk for a little while?"
            mc "Of course."
        "Suggest it was a misunderstanding.":
            $ uwf_record_choice("hana_reassurance", "misunderstanding")
            $ uwf_record_relationship_event("hana", "hana_reassurance", 5)
            mc "Maybe my phone was acting up. Let's forget about it."
            h "Okay."
        "Insist she explain the message.":
            $ uwf_record_choice("hana_reassurance", "insist")
            $ uwf_add_affection("hana", -5)
            mc "There has to be an explanation."
            h "I wish I had one."
    "We walked in silence. For the first time, the familiar road felt unfamiliar."
    "At the crossing, Hana stopped even though the light was green."
    h "I thought someone called my name."
    "We listened. A car passed. Somewhere, a door closed."
    mc "I didn't hear anyone."
    h "Maybe it was nothing."
    "She waited for the next green light. I waited with her."
    "Neither of us mentioned the messages again that morning."
    $ uwf_set_flag("chapter_08_completed", True)
    jump uwf_hana_chapter_09

label uwf_hana_chapter_09:
    $ uwf_set_chapter(9)
    $ uwf_set_day(287)
    $ uwf_set_scene("hana_confession")
    scene black
    with fade
    centered "Chapter 9\nBefore Tomorrow Comes"
    scene bg rooftop_sunset
    with dissolve
    play music audio.hana_theme fadeout 1.5 fadein 1.5 if_changed
    play ambience audio.wind_ambience fadein 1.0 fadeout 0.8 if_changed
    "January 18."
    show hana neutral at sprite_center
    h "I've been practising something all morning."
    mc "A speech?"
    h "Sort of. I keep getting the first sentence wrong."
    "She held a folded piece of paper, its edges worn soft."
    mc "Do you want me to read it?"
    h "No!"
    show hana embarrassed
    with Dissolve(0.2)
    h "Sorry. Not yet."
    "She tucked it into her pocket."
    h "I've been thinking about the person I was at the beginning of the year."
    h "I think she would have been too worried about saying the wrong thing to come up here today."
    mc "And now?"
    h "I'm still worried. I'm just here anyway."
    "I waited. The wind stirred her ribbon, and she pressed it down with one hand."
    "She took a deep breath."
    $ uwf_request_checkpoint()
    if uwf_can_confess("hana"):
        if persistent.uwf_reduced_motion:
            show hana embarrassed at sprite_center, uwf_motion_still
        else:
            show hana embarrassed at sprite_center, uwf_romantic_approach
        pause 0.8
        if persistent.uwf_reduced_motion:
            scene cg hana_confession at uwf_motion_still
        else:
            scene cg hana_confession at uwf_cg_slow_zoom
        with uwf_cg_romantic
        $ uwf_unlock_cg("hana_confession")
        play music audio.confession fadeout 1.0 fadein 1.0 if_changed
        h "When I'm with you, I don't feel like I have to be useful all the time."
        h "I can be tired. I can be silly. I can just be me."
        h "And somewhere between all those walks and ridiculous messages, I started looking forward to seeing you for a different reason."
        h "Not because I had something to give you. Not because you needed my help."
        h "I just wanted to be beside you."
        "She looked directly at me."
        h "I don't want you to say anything just to make me happy. I want to know how you really feel."
        h "I love you, Haruto."
        menu:
            "Tell Hana you love her too.":
                $ uwf_record_choice("hana_confession", "accept")
                $ uwf_complete_confession("hana")
                $ uwf_record_relationship_event("hana", "hana_romantic_decision", 20)
                mc "I love you too."
                "She laughed through her tears. I reached for her hand, and she held mine tightly."
                h "I've wanted to hear that for so long."
                mc "You could have warned me. I didn't prepare a speech."
                h "That's okay. I think yours was better than mine."
                mc "It was three words."
                h "Exactly the three I wanted."
                "We stayed there, holding hands, until she finally laughed at how neither of us knew what to say next."
                h "Can we take the long way home?"
                mc "As long as you like."
            "Tell her you cannot return her feelings.":
                $ uwf_record_choice("hana_confession", "reject")
                $ uwf_add_affection("hana", -15)
                mc "I'm sorry. I care about you, but I can't say that I feel the same way."
                h "Thank you for telling me the truth."
                "She took a moment to steady herself."
                h "I might need a little time. Is that alright?"
                mc "Of course."
                "I didn't try to fill the silence with promises I couldn't keep."
    else:
        h "I wanted to thank you for spending time with me this year."
        h "I'm glad we're friends."
        mc "So am I."
        $ uwf_set_flag("hana_confession_unavailable", True)
    scene bg street
    with fade
    $ uwf_set_day(291)
    $ uwf_set_scene("hana_after_confession")
    show hana happy at sprite_center
    if uwf_has_confessed("hana"):
        play music audio.romance fadeout 1.0 fadein 1.0 if_changed
        "For the next few days, we found excuses to spend every spare moment together."
        h "Is it strange that walking home feels different now?"
        mc "Good different?"
        h "Very good different."
        "She slipped her hand into mine."
        h "I told Aiko."
        mc "How long did it take her to start celebrating?"
        h "She screamed before I finished the sentence."
        mc "That sounds about right."
        "Hana laughed and squeezed my hand."
        h "Reina told her to be quiet. Then she congratulated me when Aiko wasn't looking."
        mc "And Miyu?"
        h "She said she was happy for us."
        "We stopped outside the bakery where we'd spent that summer afternoon."
        h "Your turn to choose."
        mc "Two pastries. Preferably undamaged."
        h "I'll try my best."
        "We bought them and found the same bench. This time she chose her own favourite first."
        h "Do you think we'll still do this when we're older?"
        mc "I hope so."
        "She leaned her head against my shoulder."
        h "I hope so too."
        "For a little while, there was nothing else I wanted."
    else:
        "We still walked home together sometimes, though something between us had become quieter."
        h "I'm glad we can still talk."
    stop music fadeout 1.0
    show hana scared
    h "Wait."
    mc "What is it?"
    h "I've been here before. Not just yesterday."
    h "I remember the rooftop. I remember saying something important. And then you were gone."
    if uwf_has_confessed("hana"):
        h "Every time I tell you I love you, something happens."
    else:
        h "Every time I try to tell you how I feel, something happens."
    mc "What happens?"
    show hana crying
    h "I don't know. I just remember having to say goodbye. Again and again."
    h "Sometimes you're standing on the rooftop. Sometimes I can't see you at all."
    h "I remember trying to find the right words, because I thought if I said them differently, you might stay."
    "Her fingers tightened around the strap of her bag."
    mc "You don't have to find the right words."
    h "But what if I forget this too?"
    "I wanted to promise that she wouldn't. The words caught in my throat."
    "A memory of the summer bench came to me, clear and warm. Then, inexplicably, I remembered it covered in fallen leaves."
    "I couldn't tell which image belonged to a day I'd actually lived."
    $ uwf_discover_memory("repeated_farewell")
    $ uwf_record_relationship_event("hana", "hana_remembered_farewell", 0)
    $ uwf_trigger_horror_event("hana_repeated_farewell", "memory_contradiction")
    $ uwf_add_character_awareness("hana", 35)
    play music audio.dread fadein 2.0 fadeout 1.0 if_changed
    mc "I'm here now."
    h "I know. That's why I'm scared."
    "The streetlights flickered. For an instant, I couldn't remember where the road was supposed to end."
    $ uwf_set_phase("corruption")
    $ uwf_set_flag("chapter_09_completed", True)
    $ uwf_set_flag("hana_route_story_completed", True)
    stop music fadeout 2.0
    stop ambience fadeout 1.0
    scene black
    with fade
    if renpy.has_label("uwf_chapter_10"):
        jump expression "uwf_chapter_10"
    centered "End of Hana's route — Chapters 5–9.\n\nThe story continues in Chapter 10."
    return
