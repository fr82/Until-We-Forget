# Until We Forget — Chapter 2: Ordinary Happiness
label uwf_chapter_02:
    $ uwf_set_chapter(2)
    $ uwf_set_day(36)
    $ uwf_set_scene("ch02_morning")
    scene black
    with fade
    centered "Chapter 2\nOrdinary Happiness"
    scene bg bedroom_morning
    with dissolve
    play music audio.morning fadein 1.5 fadeout 1.0 if_changed
    play ambience audio.room_tone fadein 1.0 fadeout 0.8 if_changed
    "May 11. Monday."
    "A month had passed since the start of term. My alarm rang, and I reached for my phone before opening my eyes."
    "Three messages from Aiko, two from Hana, and a photograph of a worksheet from Reina."
    "Being in a club apparently meant never having a quiet morning again."
    "Aiko had apparently discovered that sending three separate messages was more effective than sending one coherent sentence."
    "The first asked whether I was awake. The second was a picture of a cat. The third asked whether I'd seen the cat."
    mc "Very important club business."
    "I sent her a thumbs-up and opened Reina's worksheet."
    "She had circled a mistake in my solution and written a surprisingly detailed explanation underneath."
    "A month ago, I would have spent the morning wondering how to fill the hours after school."
    "Now I was wondering how to keep up with everyone."
    play sound audio.phone_notification
    "Hana: Don't forget your lunch today!"
    "Before I read the message, I somehow knew exactly what it would say. Even the exclamation mark felt familiar."
    "Perhaps she'd sent something similar last week."
    $ uwf_discover_memory("familiar_morning")
    $ uwf_trigger_horror_event("ch02_familiar_message", "deja_vu")
    mc "Right. Lunch."
    "I grabbed my bag and hurried out."
    scene bg classroom
    with fade
    play music audio.comedy fadeout 1.0 fadein 1.0 if_changed
    play ambience audio.school_ambience fadein 1.0 fadeout 0.8 if_changed
    $ uwf_set_scene("ch02_photo")
    show reina neutral at sprite_left
    show aiko laughing at sprite_right
    a "Haruto! Look at this masterpiece."
    "Aiko held up a photograph of Reina asleep over a textbook, with a pencil balanced on her cheek."
    mc "Is this what academic excellence looks like?"
    show reina angry
    r "Delete it."
    a "But the lighting is perfect!"
    r "So is my ability to confiscate your camera."
    mc "I'd recommend negotiating a peaceful settlement."
    show aiko happy
    with Dissolve(0.2)
    a "Fine. One pudding from the cafeteria and the evidence disappears."
    r "That's extortion."
    a "That's business."
    "Reina sighed, but I caught the corner of her mouth twitching."
    show reina happy
    with Dissolve(0.2)
    r "You two are exhausting."
    mc "What happens if I refuse to subscribe?"
    a "You get the free version. All the embarrassing pictures, none of the flattering ones."
    r "An excellent reason to avoid the service entirely."
    a "You say that, but who took your nice picture for the club archive?"
    r "You took seventeen pictures before producing one acceptable result."
    a "That's called dedication."
    mc "I thought it was called running out of storage."
    show aiko laughing
    a "Haruto! You're supposed to be on my side!"
    "Reina quietly slid a pudding coupon across the desk. Aiko accepted it with the solemnity of a diplomat signing a treaty."
    play sound audio.school_bell
    "Our teacher entered just as Aiko began explaining her proposed photography subscription service."
    scene bg courtyard
    with fade
    play music audio.hana_theme fadeout 1.0 fadein 1.0 if_changed
    $ uwf_set_scene("ch02_hana_lunch")
    show hana happy at sprite_center, sprite_entrance
    h "Haruto! Over here."
    "Hana had spread a cloth across the bench. Two lunch boxes sat beside her bag."
    mc "Are we expecting a guest?"
    h "No. I made too much again. Would you like some?"
    "Inside were rice, vegetables and neatly rolled omelettes. My own lunch suddenly looked rather disappointing."
    mc "You made all of this before school?"
    show hana embarrassed
    with Dissolve(0.2)
    h "I woke up a little early. It's nothing special."
    menu:
        "Thank her and offer to make lunch for her next time.":
            $ uwf_record_choice("ch02_hana_lunch", "reciprocate")
            $ uwf_add_affection("hana", 10)
            mc "It's really good. Next time, let me make something for you."
            show hana shocked
            h "You would?"
            mc "No promises about presentation, though."
            show hana happy
            h "I'd like that."
        "Compliment her cooking.":
            $ uwf_record_choice("ch02_hana_lunch", "compliment")
            $ uwf_add_affection("hana", 5)
            mc "You could sell these, you know."
            show hana laughing
            h "I'd rather just share them."
        "Eat together and talk about class.":
            $ uwf_record_choice("ch02_hana_lunch", "casual")
            mc "Did you understand the homework?"
            h "Most of it. We can ask Reina later."
    mc "How did you learn to make the omelettes like that?"
    h "Practice. My first attempt looked like scrambled eggs that had given up."
    mc "So there's hope for me yet."
    show hana laughing
    h "Of course! You just need a little patience."
    mc "And possibly a fire extinguisher."
    h "Please don't start with anything that needs one."
    "We watched a pair of students trying to retrieve a ball from beneath a bench."
    mc "Do you ever make something just because you want it?"
    show hana neutral
    with Dissolve(0.2)
    h "Sometimes. Strawberry cake, mostly."
    mc "Then strawberry cake should be on the club's picnic list."
    show hana happy
    with Dissolve(0.2)
    h "Really? Everyone might prefer something else."
    mc "Everyone includes you."
    "She considered that for a moment, then smiled."
    h "I'll remember that."
    "She carefully closed the empty lunch box."
    h "My mum used to leave little notes in my lunch when I was younger. I always looked forward to them."
    mc "What did they say?"
    h "Usually something silly. Good luck, or don't forget your umbrella."
    show hana neutral
    with Dissolve(0.2)
    h "She's busy these days. But I still remember how nice it felt."
    "For a moment I understood why Hana put so much effort into small things."
    scene bg library
    with fade
    play music audio.reina_theme fadeout 1.0 fadein 1.0 if_changed
    $ uwf_set_scene("ch02_reina_study")
    show reina neutral at sprite_center, sprite_entrance
    r "You have twelve minutes before the next lesson."
    mc "And here I thought you invited me for the company."
    r "I need a second opinion on our assignment."
    "She slid a sheet across the desk. There were two possible approaches, both covered in corrections."
    menu:
        "Compare both solutions with her.":
            $ uwf_record_choice("ch02_reina_study", "collaborate")
            $ uwf_add_affection("reina", 10)
            mc "Your second approach is shorter, but the first explains why it works. Could we combine them?"
            show reina happy
            r "That's actually a good suggestion."
            mc "Actually?"
            r "Don't make me retract it."
        "Turn it into a friendly competition.":
            $ uwf_record_choice("ch02_reina_study", "compete")
            $ uwf_add_affection("reina", 5)
            mc "First one to finish buys the other a drink."
            r "You mean the loser buys the drink."
            mc "Worth a try."
        "Ask to borrow her notes later.":
            $ uwf_record_choice("ch02_reina_study", "notes")
            mc "Could I look at those after class?"
            r "Certainly. Don't lose them."
    "A notebook beneath her assignment caught my attention. It contained sketches of bridges and little diagrams of forces."
    mc "Is that for another class?"
    r "No. I was curious about why some structures are more efficient than others."
    mc "You do homework that nobody assigned?"
    r "It isn't homework if I chose to do it."
    mc "Fair point."
    r "Besides, there is something satisfying about finding an answer that you weren't expected to find."
    "She turned the notebook towards me and explained one of the diagrams."
    "I asked a question that must have sounded painfully obvious. Instead of correcting me, she drew another diagram."
    mc "You're quite good at explaining things when you're not threatening people."
    show reina happy
    r "Then perhaps you should stop giving me reasons to threaten you."
    mc "I'll add it to my revision schedule."
    "For once, she didn't seem particularly interested in how quickly we finished."
    "Reina checked the clock and packed her books."
    r "I prefer working here. Nobody expects me to answer every question in the library."
    mc "Sounds peaceful."
    r "It is. Usually."
    show reina happy
    r "Present company notwithstanding."
    scene bg courtyard
    with fade
    play music audio.aiko_theme fadeout 1.0 fadein 1.0 if_changed
    $ uwf_set_scene("ch02_aiko_camera")
    show aiko happy at sprite_center, sprite_entrance
    a "Stop! Don't move."
    play sound audio.camera_shutter
    mc "Do I get a say in any of these photographs?"
    a "Of course! You can say cheese."
    "She showed me a series of pictures: a fallen leaf, sunlight on the windows, a pair of abandoned shoes near the sports field."
    mc "You photograph some strange things."
    a "Everyone photographs the big stuff. I like the little things people walk past."
    menu:
        "Ask her to teach you how she takes photographs.":
            $ uwf_record_choice("ch02_aiko_camera", "learn")
            $ uwf_add_affection("aiko", 10)
            mc "Teach me how to see things like that."
            show aiko shocked
            a "Wait, seriously?"
            show aiko happy
            a "Okay! First rule: stop looking at the camera and start looking at the world."
        "Offer to pose for another picture.":
            $ uwf_record_choice("ch02_aiko_camera", "pose")
            $ uwf_add_affection("aiko", 5)
            mc "Fine. One more. Make me look heroic."
            a "I'll need a miracle."
            play sound audio.camera_shutter
        "Tell her the pictures look nice.":
            $ uwf_record_choice("ch02_aiko_camera", "praise")
            mc "They're nice. You have a good eye."
            a "Thanks!"
    "Aiko stopped beside a puddle left by the morning rain."
    a "Look down."
    mc "It's a puddle."
    a "Excellent observation. Now look at what's in it."
    "The school windows were reflected in the water, broken into little squares by the ripples."
    mc "Oh. That's actually quite pretty."
    show aiko happy
    a "See? You're learning already."
    "She crouched to take a picture, then waited for the wind to settle."
    "It was strange seeing someone who rarely stood still become so patient."
    mc "Do you ever get tired of taking pictures?"
    a "Sometimes. Especially when I feel like I have to take a good one."
    a "But then I find something like this. Nobody asked me to photograph it. I just wanted to."
    mc "That's a good reason."
    a "The best reason!"
    "She tucked the camera against her chest."
    a "Imagine looking at these in ten years. Even a boring Monday might seem pretty special."
    mc "Ten years is a long time."
    a "Exactly! That's why we need evidence."
    scene bg clubroom
    with fade
    play music audio.miyu_theme fadeout 1.0 fadein 1.0 if_changed
    $ uwf_set_scene("ch02_miyu_book")
    show miyu neutral at sprite_center, sprite_entrance
    "Miyu was already in the clubroom, reading beside the window."
    mc "Am I early?"
    m "A little. You can sit here if you want."
    "She moved a stack of books from the neighbouring chair."
    mc "What's that one about?"
    m "Someone who returns to their hometown after a long time. Everything is familiar, but nothing feels quite the same."
    menu:
        "Ask what she likes about the story.":
            $ uwf_record_choice("ch02_miyu_book", "discuss")
            $ uwf_add_affection("miyu", 10)
            mc "What makes that interesting to you?"
            show miyu happy
            m "The way places remember people. Or rather, the way people remember themselves through places."
            mc "I hadn't thought about it like that."
            m "I could lend it to you when I'm finished."
        "Ask for a book recommendation.":
            $ uwf_record_choice("ch02_miyu_book", "recommendation")
            $ uwf_add_affection("miyu", 5)
            mc "Do you have anything you'd recommend to a terrible reader?"
            show miyu happy
            m "You're probably not as terrible as you think."
        "Keep her company while she reads.":
            $ uwf_record_choice("ch02_miyu_book", "quiet")
            "I sat beside her and opened my own notebook. The silence was surprisingly comfortable."
    "A small notebook rested beneath her novel. Its corners were worn from use."
    mc "Is that your own writing?"
    show miyu embarrassed
    m "Just ideas. Nothing finished."
    mc "What sort of ideas?"
    m "Sometimes a sentence comes to me on the train, or when I'm waiting for the kettle. I write it down before it disappears."
    mc "I usually forget what I went into the kitchen for."
    show miyu happy
    with Dissolve(0.2)
    m "Then perhaps you should carry a notebook too."
    mc "Chapter one: the missing cup of tea."
    m "I'd read that."
    "She said it so seriously that I couldn't help laughing."
    "We spent a few minutes discussing whether a story needed an exciting beginning. Miyu thought a small, interesting detail could be enough."
    m "Sometimes I just want to know what a person will do next."
    m "It's nice having someone here before everyone arrives."
    mc "Even if I don't say much?"
    m "Especially then, sometimes."
    $ uwf_set_scene("ch02_future_plans")
    play music audio.clubroom fadeout 1.0 fadein 1.0 if_changed
    show miyu neutral at sprite_four_4
    show hana happy at sprite_four_1
    show reina neutral at sprite_four_2
    show aiko happy at sprite_four_3
    with dissolve
    h "Sorry we're late! We brought snacks."
    a "And an important question. What are we doing after graduation?"
    r "Applying to university, presumably."
    a "No, I mean the club! We should make a time capsule."
    h "We could write letters to our future selves."
    mc "Dear future Haruto: please tell me you've learned to cook."
    show hana laughing
    h "I'll help you before then!"
    r "I'd like to do research. Somewhere I can work on problems that don't have answers in the back of a textbook."
    a "I'll be a photographer. Obviously. And Hana can teach tiny children to make adorable lunches."
    h "That's not exactly the curriculum."
    mc "What about you, Miyu?"
    show miyu neutral
    with Dissolve(0.2)
    m "I'd like to finish a novel."
    a "Then we'll all buy copies!"
    a "Okay, future letters. Everyone gets one sheet. No reading anyone else's!"
    r "That rule is primarily for you."
    a "I am deeply offended by how accurate that is."
    "Hana distributed paper from the cupboard. Reina immediately asked how the letters would be stored."
    h "We could put them in a box and open them at our first reunion."
    mc "Imagine explaining to future me why I spent half my letter complaining about homework."
    a "He'll probably complain about taxes instead."
    r "An inspiring vision of adulthood."
    "I wrote a few words, crossed them out, and started again."
    "I didn't know what I wanted to tell my future self. Eventually I settled on a question."
    "Are you still friends with everyone?"
    "Across the table, Miyu had stopped writing."
    m "What if we don't graduate?"
    stop music fadeout 1.0
    "Nobody spoke for a moment."
    r "Unless you've been hiding some spectacularly poor grades, I don't see why we wouldn't."
    show miyu embarrassed
    with Dissolve(0.2)
    m "Sorry. I meant... what if our plans change?"
    h "Then we'll make new ones. Together, if we can."
    play music audio.clubroom fadein 1.5 fadeout 1.0 if_changed
    "Aiko opened the snacks, and the conversation moved on."
    "Still, something about the question stayed with me."
    "We agreed to bring envelopes next week. Aiko volunteered to decorate the box, and Reina insisted on keeping a record of where it would be stored."
    h "And we still need to organise that picnic."
    a "Strawberry cake!"
    "Hana looked pleasantly surprised."
    h "I'd love to make one."
    mc "I'll bring something that doesn't require cooking."
    r "A sensible precaution."
    "The room filled with laughter again."
    $ uwf_set_flag("ch02_graduation_question", True)
    $ uwf_set_scene("ch02_after_school")
    "When the meeting ended, everyone had something left to do. I had enough time to help one of them before heading home."
    menu:
        "Help Hana tidy the clubroom.":
            $ uwf_record_choice("ch02_after_school", "hana")
            $ uwf_add_affection("hana", 10)
            scene bg clubroom_sunset
            with dissolve
            show hana happy at sprite_center
            play music audio.hana_theme fadeout 1.0 fadein 1.0 if_changed
            h "You don't have to stay, you know."
            mc "I know. That's why I'm staying."
            show hana blushing
            with Dissolve(0.35)
            "We stacked the cups and wiped the table. Hana hummed while she worked."
            h "Things are more fun when you're here."
            mc "Even cleaning?"
            h "Even cleaning."
            mc "Next week, leave some of this for the rest of us."
            h "But I don't mind doing it."
            mc "Neither do I. That's the point."
            "She handed me the cloth instead of reaching for it herself."
            h "Alright. I'll hold you to that."
        "Help Reina sort the club records.":
            $ uwf_record_choice("ch02_after_school", "reina")
            $ uwf_add_affection("reina", 10)
            scene bg library
            with dissolve
            show reina neutral at sprite_center
            play music audio.reina_theme fadeout 1.0 fadein 1.0 if_changed
            r "Alphabetical order or chronological order?"
            mc "Chronological. We're recording a year, after all."
            show reina happy
            with Dissolve(0.2)
            r "Agreed. I was hoping you'd say that."
            "We worked until the last folder was labelled."
            r "Thank you. It's easier when someone else takes it seriously."
            mc "We should leave space for things we haven't done yet."
            r "Already accounted for."
            "She showed me a row of empty folders, one for each remaining month."
            mc "You're frighteningly organised."
            r "I'll interpret that as a compliment."
        "Join Aiko for a few more photographs.":
            $ uwf_record_choice("ch02_after_school", "aiko")
            $ uwf_add_affection("aiko", 10)
            scene bg courtyard_sunset
            with dissolve
            show aiko happy at sprite_center
            play music audio.aiko_theme fadeout 1.0 fadein 1.0 if_changed
            a "Golden hour! Quick, before the light changes."
            mc "You're making me run after school?"
            a "Art requires sacrifice!"
            play sound audio.camera_shutter
            "She handed me the camera and stood beneath the trees."
            mc "There. Your turn to be in the archive."
            show aiko embarrassed
            with Dissolve(0.2)
            a "Hey... that's actually a really nice picture."
            mc "I'll charge you one pudding for the original."
            show aiko laughing
            a "My own business model! Betrayal!"
            "She checked the photograph again."
            a "Send me that one later, okay?"
            mc "Deal. No pudding necessary."
        "Stay with Miyu and work on the journal.":
            $ uwf_record_choice("ch02_after_school", "miyu")
            $ uwf_add_affection("miyu", 10)
            scene bg clubroom_sunset
            with dissolve
            show miyu happy at sprite_center
            play music audio.miyu_theme fadeout 1.0 fadein 1.0 if_changed
            m "How would you describe today?"
            mc "Ordinary, I suppose. In a good way."
            m "Ordinary happiness."
            "She wrote the words at the top of a fresh page."
            mc "That sounds like a chapter title."
            m "Maybe it is."
            mc "Should we include the argument about the pudding?"
            m "Especially the argument about the pudding."
            "She passed me the pen and let me write the next sentence."
            mc "My handwriting is going to ruin your beautiful journal."
            m "It wouldn't be our journal if only I wrote in it."
    scene bg street
    with fade
    play ambience audio.city_ambience fadein 1.0 fadeout 0.8 if_changed
    play music audio.sunset fadeout 1.0 fadein 1.0 if_changed
    $ uwf_set_scene("ch02_homeward")
    "On the way home, I thought about our plans. A teacher, a researcher, a photographer, a novelist."
    "I still hadn't decided what I wanted to become."
    "But for now, I had somewhere to go after class, people to share lunch with, and a reason to look forward to Monday."
    "I stopped at a shop window and looked at the notebooks on display."
    "Perhaps I could start keeping a few memories of my own."
    "Not an impressive record of achievements. Just little things: a ridiculous photograph, a shared lunch, a conversation that made the afternoon go faster."
    "I took out my phone and wrote a short note about today."
    "For once, I didn't feel the need to plan what came next."
    "That seemed like enough."
    "Tomorrow would be another ordinary day."
    "I hoped it would be just like this one."
    $ uwf_set_flag("chapter_02_completed", True)
    stop ambience fadeout 1.0
    stop music fadeout 2.0
    scene black
    with fade
    jump uwf_chapter_03
