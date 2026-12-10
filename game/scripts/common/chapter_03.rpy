# Until We Forget — Chapter 3: Moments Worth Keeping
label uwf_chapter_03:
    $ uwf_set_chapter(3)
    $ uwf_set_day(64)
    $ uwf_set_scene("ch03_rain")
    scene black
    with fade
    centered "Chapter 3\nMoments Worth Keeping"
    scene bg street
    with dissolve
    play music audio.hana_theme fadein 1.5 fadeout 1.0 if_changed
    play ambience audio.rain_ambience fadein 1.0 fadeout 0.8 if_changed
    "June 8. Monday."
    "The rainy season had arrived with impressive punctuality. My umbrella, unfortunately, had not."
    "I stood beneath the awning of a closed shop, calculating how wet I would get if I ran to school."
    show hana shocked at sprite_center, sprite_entrance
    h "Haruto? What are you doing there?"
    mc "Conducting an experiment in poor decision-making."
    show hana laughing
    h "You forgot your umbrella again, didn't you?"
    mc "I prefer to think of it as optimism."
    show hana happy
    with Dissolve(0.2)
    h "Come on. Mine is big enough for two."
    "She held the umbrella between us. Rainwater trickled from its edge onto her shoulder."
    menu:
        "Take the umbrella and make sure Hana stays dry.":
            $ uwf_record_choice("ch03_hana_umbrella", "protect")
            $ uwf_add_affection("hana", 15)
            mc "Here, let me hold it. You're getting soaked."
            show hana blushing
            h "Oh... thank you."
            "I moved closer so neither of us had to walk in the rain."
            h "You're quite warm, you know."
            mc "Is that a compliment?"
            h "Maybe."
        "Offer to carry her bag.":
            $ uwf_record_choice("ch03_hana_umbrella", "bag")
            $ uwf_add_affection("hana", 10)
            mc "At least let me carry something."
            show hana happy
            h "Alright. But don't complain about all the books."
        "Thank her for sharing.":
            $ uwf_record_choice("ch03_hana_umbrella", "thanks")
            $ uwf_add_affection("hana", 5)
            mc "You're a lifesaver."
            h "Just remember your umbrella tomorrow!"
    h "Do you remember the puddle outside our primary school?"
    mc "The one you insisted was a lake?"
    show hana laughing
    h "It was enormous!"
    mc "You tried to build a bridge out of sticks."
    h "And you stood on it before I finished."
    mc "An important structural test."
    h "Your socks were wet for the entire day."
    "She laughed so hard that we had to stop walking."
    show hana happy
    with Dissolve(0.2)
    h "I haven't thought about that in years."
    mc "Funny what comes back when it rains."
    h "We should write it down for the club."
    mc "My engineering failures are not going in the archive."
    h "Too late. I'm making a list."
    "At the crossing, we waited for a car to pass."
    h "Sometimes I wish the walk to school was a little longer."
    mc "Even in this weather?"
    h "Especially when we have something to talk about."
    "We walked slowly, listening to the rain against the fabric."
    h "I used to hate rainy mornings."
    mc "What changed?"
    h "I suppose they're nicer when you have someone to walk with."
    "She smiled at the pavement. I found myself hoping the rain would last a little longer."
    stop ambience fadeout 1.0
    scene bg classroom
    with fade
    play ambience audio.school_ambience fadein 1.0 fadeout 0.8 if_changed
    play music audio.comedy fadeout 1.0 fadein 1.0 if_changed
    $ uwf_set_scene("ch03_repetition")
    show reina neutral at sprite_left
    show aiko laughing at sprite_right
    a "Haruto! Look at this masterpiece."
    "Aiko held up her camera. Reina looked as though she was reconsidering every friendship she'd ever made."
    r "Delete it."
    a "But the lighting is perfect!"
    stop music fadeout 0.7
    "Something about the exchange made me stop."
    "I knew what Reina was going to say next. Not approximately. Word for word."
    r "So is my ability to confiscate your camera."
    "A strange chill ran down my back."
    $ uwf_discover_memory("repeated_conversation")
    $ uwf_trigger_horror_event("ch03_repeated_exchange", "repeated_dialogue")
    mc "Didn't we already do this?"
    show aiko happy
    with Dissolve(0.2)
    a "Do what?"
    mc "This conversation. The photograph. The threat."
    show reina happy
    with Dissolve(0.2)
    r "She takes embarrassing photographs of me on a regular basis. I have a limited supply of threats."
    play music audio.school_days fadein 1.5 fadeout 1.0 if_changed
    a "It's a completely different photograph! Look, she's awake in this one."
    "I looked at the screen. Reina was indeed awake."
    mc "Right. Sorry."
    "It was a perfectly reasonable explanation. I wished it felt like one."
    a "Anyway, I need a title for this photograph."
    r "Evidence for the prosecution."
    a "That's actually pretty good."
    mc "You two should start a business."
    r "I would prefer a business partner who respects intellectual property."
    a "I'll pay you in compliments."
    r "Then I shall remain insolvent."
    "Aiko laughed. I tried to join in."
    "For a moment I considered asking Reina to repeat the sentence from earlier."
    "But what would that prove?"
    "I opened my notebook instead."
    play sound audio.school_bell
    scene bg library
    with fade
    play music audio.reina_theme fadeout 1.0 fadein 1.0 if_changed
    play ambience audio.room_tone fadein 1.0 fadeout 0.8 if_changed
    $ uwf_set_scene("ch03_reina_challenge")
    show reina neutral at sprite_center, sprite_entrance
    r "I have a proposition."
    mc "That sounds ominous."
    r "Ten questions. Fifteen minutes. Whoever scores higher gets to choose the other's punishment."
    mc "Define punishment."
    show reina happy
    with Dissolve(0.2)
    r "A drink from the vending machine. I'm not a monster."
    "She slid a sheet across the table. Several questions looked suspiciously difficult."
    menu:
        "Accept, and suggest explaining the answers to each other afterwards.":
            $ uwf_record_choice("ch03_reina_challenge", "learn_together")
            $ uwf_add_affection("reina", 15)
            mc "Deal. But afterwards we explain anything the other got wrong."
            r "Turning a competition into a study session? Clever."
            "We finished within seconds of each other. Reina won by one mark."
            mc "I demand a recount."
            r "Denied. Now show me how you solved question seven. Your method was shorter than mine."
            "For once, I got to teach her something. She listened without interrupting."
        "Accept the competition.":
            $ uwf_record_choice("ch03_reina_challenge", "compete")
            $ uwf_add_affection("reina", 10)
            mc "You're on."
            "Fifteen minutes later, I owed her a drink."
            r "A respectable attempt. Same time next week?"
        "Ask to work through the questions together instead.":
            $ uwf_record_choice("ch03_reina_challenge", "practice")
            $ uwf_add_affection("reina", 5)
            mc "How about we just practise?"
            r "Less entertaining, but probably more productive. Very well."
    "Reina turned the sheet over and drew a small diagram in the margin."
    r "There is another way to approach this one."
    mc "You already finished the questions."
    r "That doesn't mean the interesting part is over."
    "She explained her alternative solution, then paused."
    r "Actually, that assumption isn't necessary."
    mc "Did I just witness Reina Shirogane change her mind?"
    show reina happy
    r "I do it whenever the evidence warrants it. You should try it."
    mc "Devastating."
    "We spent another few minutes comparing methods."
    r "The nice thing about a problem like this is that it doesn't care who solves it."
    mc "Unlike our exam rankings."
    r "Precisely."
    show reina neutral
    with Dissolve(0.2)
    r "You know, most people either expect me to know everything or want me to do their work for them."
    mc "That sounds tiring."
    r "It is. This is different, though."
    show reina embarrassed
    with Dissolve(0.2)
    r "Don't let that go to your head."
    "I promised nothing."
    scene bg courtyard
    with fade
    play music audio.aiko_theme fadeout 1.0 fadein 1.0 if_changed
    play ambience audio.wind_ambience fadein 1.0 fadeout 0.8 if_changed
    $ uwf_set_scene("ch03_aiko_photos")
    show aiko happy at sprite_center, sprite_entrance
    a "The rain stopped! Emergency photography expedition!"
    mc "Is everything an emergency with you?"
    a "Only the important things. Come on!"
    "She led me around the courtyard, pointing out reflections in puddles and droplets clinging to leaves."
    a "See that? The whole school is upside down in that puddle."
    mc "That's surprisingly pretty."
    a "Surprisingly? Excuse me?"
    menu:
        "Take a photograph of Aiko enjoying the afternoon.":
            $ uwf_record_choice("ch03_aiko_photos", "portrait")
            $ uwf_add_affection("aiko", 15)
            play sound audio.camera_shutter
            show aiko shocked
            a "Hey! I wasn't ready!"
            mc "You said the best photographs happen naturally."
            show aiko blushing
            a "Using my own advice against me... that's unfair."
            "She studied the picture for a long moment."
            a "Send me that one, okay?"
        "Try photographing the reflections together.":
            $ uwf_record_choice("ch03_aiko_photos", "reflections")
            $ uwf_add_affection("aiko", 10)
            play sound audio.camera_shutter
            a "Nice! You're getting the hang of this."
        "Let Aiko lead the expedition.":
            $ uwf_record_choice("ch03_aiko_photos", "follow")
            $ uwf_add_affection("aiko", 5)
            mc "Lead the way, professional."
            a "Finally, some recognition!"
    a "Okay, next challenge. Find something beautiful without moving your feet."
    mc "That's a very specific challenge."
    a "You have ten seconds."
    "I looked at the wet benches, the trees and the windows above us."
    mc "That little patch of sunlight on the wall."
    show aiko happy
    a "See? You can do it!"
    mc "Do I get a certificate?"
    a "You get the honour of being my assistant."
    mc "Is it paid?"
    a "In invaluable experience."
    "She crouched to frame a reflection, waiting patiently for the ripples to settle."
    "For someone who seemed to be in a permanent hurry, she could be remarkably still."
    a "There. That's the one."
    play sound audio.camera_shutter
    mc "Worth the wait?"
    a "Always."
    show aiko neutral
    with Dissolve(0.2)
    a "Sometimes I think the best part of taking pictures is noticing things I would've walked straight past."
    mc "Like puddles?"
    show aiko happy
    with Dissolve(0.2)
    a "Like puddles. And people. And people standing in puddles."
    "I looked down. My shoes were soaked."
    mc "Please don't photograph this."
    play sound audio.camera_shutter
    a "Too late!"
    scene bg clubroom
    with fade
    play ambience audio.room_tone fadein 1.0 fadeout 0.8 if_changed
    play music audio.miyu_theme fadeout 1.0 fadein 1.0 if_changed
    $ uwf_set_scene("ch03_miyu_story")
    show miyu neutral at sprite_center, sprite_entrance
    "Miyu was alone in the clubroom, staring at a page covered in crossed-out sentences."
    mc "Writer's block?"
    m "Something like that. I know how the story begins, but I can't decide how it should end."
    mc "What's it about?"
    m "Two friends who spend a summer together. One of them is leaving when autumn comes."
    menu:
        "Ask what the characters themselves would want.":
            $ uwf_record_choice("ch03_miyu_story", "characters")
            $ uwf_add_affection("miyu", 15)
            mc "Maybe you don't need to decide for them. What would they want to say to each other?"
            show miyu happy
            m "That's... actually a very helpful question."
            "She turned to a clean page and began writing."
            m "Would you mind staying while I try something?"
            mc "Of course not."
            "We sat together until she finished the paragraph."
        "Suggest an optimistic ending.":
            $ uwf_record_choice("ch03_miyu_story", "hope")
            $ uwf_add_affection("miyu", 10)
            mc "Maybe they make plans to meet again."
            show miyu happy
            m "A little hope. I think I like that."
        "Offer to read the story when it is finished.":
            $ uwf_record_choice("ch03_miyu_story", "read_later")
            $ uwf_add_affection("miyu", 5)
            mc "I'd like to read it when you're ready."
            show miyu happy
            m "Thank you. I'll remember that."
    "Miyu rested her pen against the notebook."
    m "Do you ever reread a book you already know the ending of?"
    mc "Sometimes. Usually when I can't find anything new."
    m "I like noticing the things I missed the first time."
    mc "Like clues?"
    m "Not necessarily. Sometimes just a small kindness that seemed unimportant before."
    "She looked down at the crossed-out sentences."
    m "I want to write characters who feel like people you could miss."
    mc "Even after closing the book?"
    show miyu happy
    m "Especially then."
    mc "Well, you've already got one reader."
    "She hid a small smile behind her notebook."
    show miyu neutral
    with Dissolve(0.2)
    m "I don't think an ending has to be happy for the story to have been worth telling."
    mc "That's a rather serious thought for a Monday."
    show miyu happy
    with Dissolve(0.2)
    m "Sorry. I have a lot of those."
    mc "I don't mind."
    play sound audio.door_open
    scene bg clubroom
    with dissolve
    play music audio.clubroom fadeout 1.0 fadein 1.0 if_changed
    $ uwf_set_scene("ch03_group_photo")
    show hana happy at sprite_four_1
    show reina neutral at sprite_four_2
    show aiko happy at sprite_four_3
    show miyu neutral at sprite_four_4
    a "Attention, Memory Club! We have a serious problem."
    r "You've run out of storage again."
    a "No! Well, nearly. But that's not the problem."
    h "What is it?"
    a "We don't have a proper group photograph! We have pictures of everyone separately, but none of us together."
    mc "A remarkable oversight for our resident photographer."
    h "Wait, shouldn't we tidy the room first?"
    r "If this is supposed to document our lives, the mess is historically accurate."
    a "Exactly! Authenticity!"
    mc "That's a convenient excuse for not cleaning."
    show hana laughing
    h "At least move the biscuit wrappers."
    "We cleared a corner of the table together."
    "Aiko found the envelope containing our letters to the future and carefully moved it away from a cup of tea."
    a "Imagine opening these at graduation."
    r "I expect to be embarrassed by my handwriting."
    m "I think I'd like to remember what we were worried about today."
    h "And what made us happy."
    mc "We should take another picture when we open them."
    a "Deal! Same people, same room, same terrible jokes."
    r "I make no promises regarding the jokes."
    "For once, nobody seemed in a hurry to leave."
    a "Which is why we're fixing it right now."
    "She set her camera on the desk and adjusted the timer."
    h "Should we move the chairs?"
    r "Just stand close together. It will be quicker."
    a "Everyone squeeze together! Haruto, stop looking like you're attending a funeral."
    mc "This is my natural expression."
    show hana laughing
    show reina happy
    show miyu happy
    m "Shouldn't we wait for..."
    "Miyu stopped."
    mc "Wait for who?"
    show miyu embarrassed
    with Dissolve(0.2)
    m "Nobody. Sorry."
    a "Three! Two! One!"
    play sound audio.camera_shutter
    scene cg group_photo
    if horror_effects_enabled and persistent.uwf_horror_effects and persistent.uwf_flashing_effects:
        with uwf_cg_photo
    else:
        with uwf_cg_soft
    $ uwf_unlock_cg("group_photo")
    "For once, everyone managed to smile at the same time."
    "Even Reina."
    a "Perfect! This one's going on the first page of the archive."
    h "Can I have a copy?"
    a "Everyone gets one. No exceptions."
    "Aiko began listing all the places we should take photographs before the year ended."
    a "The rooftop, the courtyard, somewhere with cherry blossoms..."
    h "And our picnic!"
    r "You are aware that we have examinations between now and graduation?"
    a "Yes, and I'm choosing to be brave about it."
    m "We could put a little note beside each photograph. Something we want to remember."
    mc "What should we write beside this one?"
    h "Our first proper group photograph."
    r "June eighth. No casualties."
    a "Apart from Haruto's dignity."
    mc "That was gone long before today."
    "I could hear everyone laughing, even as I studied their still faces on the screen."
    "I looked at the photograph for a while. There was something reassuring about seeing us together."
    "And yet, I couldn't shake the feeling that the picture wasn't quite complete."
    scene bg clubroom_sunset
    with dissolve
    $ uwf_set_scene("ch03_missing_person")
    show miyu neutral at sprite_center
    stop music fadeout 1.5
    "The others began packing their bags. Miyu remained beside the table."
    mc "Earlier, when you said we should wait... did you mean someone else was coming?"
    m "I don't know."
    mc "You don't know?"
    show miyu sad
    with Dissolve(0.4)
    m "For a second, I thought someone was late. It felt so obvious that I nearly said their name."
    mc "Whose name?"
    m "I can't remember."
    "My eyes drifted towards the spare chair."
    "Six chairs. Five of us."
    "It was such a small thing. Why did it bother me so much?"
    $ uwf_discover_memory("missing_person")
    $ uwf_set_flag("ch03_missing_member_noticed", True)
    $ uwf_trigger_horror_event("ch03_missing_member", "deja_vu")
    mc "Maybe we were expecting a visitor."
    show miyu neutral
    with Dissolve(0.2)
    m "Maybe."
    play music audio.sunset fadein 2.0 fadeout 1.0 if_changed
    "Miyu closed her notebook, then opened it again."
    m "It's strange. I can remember wanting to say something, but not what it was."
    mc "Like forgetting a word halfway through a sentence?"
    m "A little. Except it felt important."
    "I glanced at the chair again. There was nothing unusual about it."
    "A spare chair in a school clubroom was hardly a mystery."
    mc "If you remember, tell me tomorrow."
    m "I will."
    "She slipped the notebook into her bag."
    "I waited for her to say something else, though I couldn't have explained why."
    "Neither of us sounded convinced."
    scene bg street
    with fade
    play ambience audio.city_ambience fadein 1.0 fadeout 0.8 if_changed
    $ uwf_set_scene("ch03_homeward")
    play sound audio.phone_notification
    "Aiko sent the photograph to our group chat before I'd even reached the end of the street."
    "Hana replied with a heart. Reina requested the original resolution. Miyu said she liked it."
    "Aiko then sent a second message reminding us that smiling was compulsory in all future club photographs."
    "Reina replied that she would consult the school regulations."
    "Hana sent a laughing face. Miyu sent a picture of a cat hiding behind a book."
    "I typed a reply, deleted it, and typed another."
    "Thanks for today, everyone."
    "Four replies arrived before I reached the crossing."
    "I smiled at the screen. It was a good day. Nothing extraordinary had happened, and perhaps that was why I wanted to keep it."
    "I saved it to my phone."
    "One day, perhaps years from now, I would look at it and remember the rain, the laughter, the afternoon in the clubroom."
    "I wondered whether I would remember everything."
    "I wondered whether anyone would be missing."
    "Then I put my phone away and headed home."
    $ uwf_set_flag("chapter_03_completed", True)
    stop ambience fadeout 1.0
    stop music fadeout 2.0
    scene black
    with fade
    jump uwf_chapter_04
