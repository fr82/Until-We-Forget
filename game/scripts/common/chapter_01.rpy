# Until We Forget — Chapter 1: A New Beginning
label uwf_chapter_01:
    $ uwf_set_chapter(1)
    $ uwf_set_day(1)
    $ uwf_set_scene("chapter_01_classroom")
    scene black
    with fade
    centered "Chapter 1\nA New Beginning"
    scene bg classroom
    with dissolve
    play music audio.school_days fadein 1.5 fadeout 1.0 if_changed
    play ambience audio.school_ambience fadein 1.0 fadeout 0.8 if_changed
    "The classroom smelled faintly of chalk and freshly cleaned desks. Someone had opened the windows, letting the spring breeze scatter a pile of worksheets."
    "Hana waved to a group near the door while I searched for my seat."
    "Second row from the window. Not close enough to be accused of daydreaming, but close enough to actually do it."
    show reina neutral at sprite_center, sprite_entrance
    r "You're sitting there?"
    mc "Good morning to you too, Shirogane."
    r "I was hoping for a quiet year."
    mc "And I was hoping for a year without mathematics. We all have dreams."
    show reina happy
    with Dissolve(0.2)
    r "Some of us have realistic ones."
    "Reina Shirogane had been near the top of our year for as long as I could remember. She approached everything from examinations to choosing lunch with an alarming degree of precision."
    mc "Did you actually enjoy the holidays?"
    r "Of course. I finished two novels."
    mc "Please tell me they weren't textbooks."
    r "Mystery novels, actually. Although the second one was disappointing."
    mc "Bad ending?"
    r "The detective ignored the most obvious clue for two hundred pages."
    mc "Maybe he was enjoying the suspense."
    r "He was wasting everyone's time."
    "She said it with such conviction that I couldn't help laughing."
    show reina happy
    r "What?"
    mc "Nothing. Remind me never to commit a fictional crime around you."
    show reina neutral
    with Dissolve(0.2)
    r "Did you finish the revision exercises over the holidays?"
    mc "They were optional."
    r "That wasn't my question."
    mc "Then I respectfully decline to answer."
    "She placed a notebook on my desk. Every page was organised into neat sections."
    r "Question twelve. I found two solutions. The textbook only gives one."
    "I studied the page. There was a small mistake in the second method, but the idea itself was clever."
    menu:
        "Work through the problem with Reina.":
            $ uwf_record_choice("ch01_reina_intro", "collaborate")
            $ uwf_add_affection("reina", 10)
            mc "What if we substitute this expression first?"
            r "That would eliminate the extra term..."
            show reina shocked
            r "Oh. Of course."
            mc "We make a decent team, apparently."
            show reina happy
            r "Apparently. Don't let it go to your head."
        "Challenge her to beat your next test score.":
            $ uwf_record_choice("ch01_reina_intro", "challenge")
            $ uwf_add_affection("reina", 5)
            mc "Save it for the next test. I'll beat you this time."
            show reina happy
            r "I'll look forward to your attempt."
        "Put the notebook aside for later.":
            $ uwf_record_choice("ch01_reina_intro", "later")
            mc "My brain hasn't started working yet. Ask me after lunch."
            r "A remarkably honest assessment."
    "Reina closed her notebook as the classroom began filling up."
    r "Have you decided what you're doing after graduation?"
    mc "I was hoping to survive Monday first."
    r "A modest ambition."
    mc "What about you?"
    r "Research, eventually. I'd like to work on problems nobody has solved yet."
    mc "That sounds difficult."
    r "That's rather the point."
    "For a moment she looked genuinely excited, rather than simply determined to get a better mark."
    mc "I think you'd be good at that."
    show reina happy
    r "Thank you. Now try not to fall asleep during registration."
    play sound audio.school_bell
    hide reina
    with dissolve
    "Our teacher arrived with a stack of forms and a speech about responsibility."
    "By the third mention of university applications, I was already missing the holidays."
    "We introduced ourselves, received our timetables and spent twenty minutes discussing rules that hadn't changed since last year."
    "When the teacher finally dismissed us for a short break, I stretched my arms above my head."
    $ uwf_set_scene("chapter_01_aiko_photo")
    play sound audio.camera_shutter
    if persistent.uwf_reduced_motion:
        show aiko laughing at sprite_center, uwf_motion_still
    else:
        show aiko laughing at sprite_center, sprite_slide_right
    a "Perfect!"
    mc "What was that?"
    a "Your first official photograph of the year."
    mc "Delete it."
    show aiko happy
    with Dissolve(0.2)
    a "But you look so majestic! Like a cat waking up from a twelve-hour nap."
    "Aiko held her camera just beyond my reach. Her pink hair bounced as she stepped backwards."
    mc "You're going to get yourself banned from the classroom."
    a "Art requires sacrifice."
    show reina neutral at sprite_right
    show aiko happy at sprite_left
    with dissolve
    r "Preferably your own sacrifice."
    a "Reina! Smile!"
    r "No."
    play sound audio.camera_shutter
    show reina angry
    a "Beautiful. Very natural."
    r "Delete that."
    mc "Welcome to the club."
    hide reina
    show aiko happy at sprite_center
    with dissolve
    a "Seriously though, I'm making a collection this year. Not just posed photos. Actual moments."
    a "Imagine looking at them in ten years and remembering exactly what today felt like."
    menu:
        "Offer to help her take photographs.":
            $ uwf_record_choice("ch01_aiko_intro", "help")
            $ uwf_add_affection("aiko", 10)
            mc "You should be in some of them too. I'll take a few for you."
            show aiko shocked
            a "Wait, really?"
            show aiko happy
            a "Congratulations. You've just become my assistant photographer."
            mc "Is there a salary?"
            a "Unlimited exposure!"
            mc "That's what I was afraid of."
        "Pose dramatically for another picture.":
            $ uwf_record_choice("ch01_aiko_intro", "pose")
            $ uwf_add_affection("aiko", 5)
            mc "Fine. At least get my good side."
            play sound audio.camera_shutter
            show aiko laughing
            a "Oh, this one's going in the collection."
        "Ask her not to photograph you without warning.":
            $ uwf_record_choice("ch01_aiko_intro", "boundary")
            mc "Just ask me first next time, okay?"
            show aiko neutral
            a "Okay. Sorry, Haruto."
            show aiko happy
            with Dissolve(0.2)
            a "I'll give you three seconds to prepare your masterpiece face."
    a "Actually, can I show you something?"
    "She scrolled through her camera until she found a photograph of rain on a shop window."
    mc "You took that?"
    a "Yep! I missed my bus because of it."
    mc "A costly masterpiece."
    a "Worth it. Look at the lights reflected in the glass."
    "I leaned closer. The ordinary street looked almost unfamiliar in the photograph."
    mc "It's really good."
    show aiko embarrassed
    a "Oh. Thanks."
    "For once, she didn't immediately follow a compliment with a joke."
    a "I'd love to do this for a living someday."
    mc "Missing buses?"
    show aiko laughing
    a "Photography, idiot!"
    hide aiko
    with dissolve
    "The rest of the morning passed in a blur of timetables and introductions. By lunchtime, I was more than ready to escape."
    $ uwf_set_scene("chapter_01_lunch")
    scene bg courtyard
    with fade
    play music audio.comedy fadeout 1.0 fadein 1.0 if_changed
    show hana happy at sprite_three_left
    show reina neutral at sprite_three_center
    show aiko happy at sprite_three_right
    with dissolve
    h "I saved you a place!"
    mc "You're a lifesaver."
    a "And I saved you absolutely nothing."
    r "She ate the snack she was going to offer you."
    show aiko embarrassed
    a "It was a difficult decision."
    "I sat beside them and opened my lunch. Hana had brought a carefully packed meal, Reina was reading a university prospectus, and Aiko was attempting to photograph a cherry blossom that refused to stay still."
    h "Can we have one lunch without talking about university?"
    r "I'm reading, not talking."
    a "That counts as thinking loudly."
    mc "A serious offence."
    show reina happy
    r "I'll inform the authorities."
    "Hana laughed. Aiko nearly dropped her camera."
    show hana happy
    h "Does anyone want some of my lunch? I made too much again."
    a "I volunteer as tribute."
    r "You have already eaten yours."
    a "And yet my dedication remains undiminished."
    "Hana divided the remaining food between us."
    mc "We should probably bring something for you next time."
    h "You don't have to."
    r "That doesn't mean we shouldn't."
    show hana embarrassed
    with Dissolve(0.2)
    h "Well... thank you."
    a "I'll bring dessert!"
    r "Something you haven't eaten on the way, preferably."
    "Aiko solemnly raised her hand as if taking an oath."
    a "I make no promises."
    h "Actually, I wanted to ask you something, Haruto. Are you doing anything after school?"
    mc "Not unless avoiding homework counts."
    h "Come to our clubroom. We're starting something new this year."
    a "Technically, we're restarting something."
    show aiko neutral
    with Dissolve(0.2)
    a "Or... well, we've been talking about it for ages."
    r "We have permission to use the room. That's the important part."
    mc "What kind of club?"
    h "You'll see!"
    "I had the impression that refusing wasn't really an option. Not that I particularly wanted to."
    hide hana
    hide reina
    hide aiko
    with dissolve
    "We finished lunch as the bell rang."
    play sound audio.school_bell
    $ uwf_set_scene("chapter_01_invitation")
    scene bg corridor
    with fade
    play music audio.school_days fadeout 1.0 fadein 1.0 if_changed
    "By the end of the afternoon, my bag was considerably heavier and my enthusiasm for education considerably lighter."
    show hana happy at sprite_center, sprite_entrance
    h "Ready?"
    mc "Do I need to sign anything? A waiver, perhaps?"
    h "It's a club, Haruto. Not an extreme sport."
    mc "With Aiko involved, I'm not convinced."
    show hana laughing
    h "Come on. There's someone I want you to meet properly."
    "We walked to the quieter end of the corridor. Hana stopped in front of a door with a small handwritten sign."
    "Memory Club."
    play sound audio.door_open
    $ uwf_set_scene("chapter_01_miyu_intro")
    scene bg clubroom
    with dissolve
    stop ambience fadeout 1.0
    play ambience audio.room_tone fadein 1.0 fadeout 0.8 if_changed
    play music audio.clubroom fadeout 1.0 fadein 1.0 if_changed
    "The room was smaller than I'd expected. Books lined the shelves, and a noticeboard stood beside a long table."
    "A girl with dark purple hair sat near the window, reading a book with a folded piece of paper tucked inside."
    if persistent.uwf_reduced_motion:
        show miyu neutral at sprite_center, uwf_motion_still
    else:
        show miyu neutral at sprite_center, sprite_slide_left
    m "Oh... hello."
    mc "Hi. Sorry, am I interrupting?"
    m "No. I was just finishing a page."
    "She closed the book carefully, keeping her finger between the pages."
    mc "You're Miyu, right?"
    show miyu happy
    with Dissolve(0.2)
    m "Yes. We were in the same literature class last year."
    mc "I remember. Your essay about the train station was really good."
    show miyu embarrassed
    with Dissolve(0.2)
    m "You remember that?"
    mc "It was more interesting than mine. Mine was mostly about missing the train."
    show miyu happy
    with Dissolve(0.2)
    m "That could be interesting too. Depending on where the train was going."
    mc "Do you always read in here?"
    m "Sometimes. The library is nice, but people tend to walk past my table."
    mc "And here?"
    m "Here I can hear the wind through the window."
    "I listened. Outside, branches brushed against one another."
    mc "It's surprisingly peaceful."
    show miyu happy
    m "Yes. You can sit here whenever you like."
    "She moved a stack of books away from the neighbouring seat."
    mc "Thanks. Though I should warn you, I'm a very slow reader."
    m "That's fine. Books don't mind waiting."
    "I noticed a notebook beside her book. A few handwritten lines were visible, but I looked away before reading them."
    menu:
        "Ask what she enjoys writing about.":
            $ uwf_record_choice("ch01_miyu_intro", "writing")
            $ uwf_add_affection("miyu", 10)
            mc "What sort of things do you write? If you don't mind me asking."
            m "Mostly ordinary people. Things that happen between the important parts of their lives."
            mc "I'd like to read something sometime, if you're comfortable sharing it."
            show miyu blushing
            m "Maybe... when I've finished something."
        "Ask about the book she's reading.":
            $ uwf_record_choice("ch01_miyu_intro", "book")
            $ uwf_add_affection("miyu", 5)
            mc "Is that book any good?"
            show miyu happy
            m "I think so. It's about a person returning to a town they used to live in."
            mc "Sounds peaceful."
            m "Sometimes."
        "Give her some space to finish reading.":
            $ uwf_record_choice("ch01_miyu_intro", "space")
            mc "I'll let you finish your page. Nice to meet you properly."
            show miyu happy
            m "You too."
    hide miyu
    with dissolve
    $ uwf_set_scene("chapter_01_club_foundation")
    show hana happy at sprite_four_1
    show reina neutral at sprite_four_2
    show aiko happy at sprite_four_3
    show miyu neutral at sprite_four_4
    with dissolve
    h "Okay! Everyone's here."
    a "Our first official meeting! Should I make a speech?"
    r "Please don't."
    a "My fellow citizens..."
    show hana laughing
    h "Aiko!"
    "I pulled out a chair and sat down."
    mc "So what exactly does the Memory Club do?"
    show hana happy
    with Dissolve(0.2)
    h "We want to document our final year. Photos, stories, little events. Anything we might want to remember after graduation."
    r "I've prepared a folder for the records. We should keep dates and descriptions so the archive is actually useful."
    a "I'll handle photography. Obviously."
    show miyu happy
    m "I thought I could keep a journal. Everyone could contribute something, if they wanted."
    mc "And Hana?"
    h "Activities, snacks, making sure everyone actually turns up..."
    r "A surprisingly demanding role."
    mc "What does that leave me with?"
    a "Carrying heavy things."
    h "Helping organise everything!"
    mc "A diplomatic way of saying carrying heavy things."
    show aiko laughing
    a "He's learning already!"
    "Reina slid a sheet of paper towards me. There were spaces for our names and responsibilities."
    r "Membership is voluntary. We meet when everyone's available. No pointless formalities."
    h "Except birthdays. Birthdays are mandatory."
    r "That's not what mandatory means."
    a "We need a club motto. Something dramatic."
    r "We need a functioning pen. This one has run out."
    h "What about making every day count?"
    a "Too motivational-poster-ish."
    m "Perhaps we don't need to make every day special."
    mc "What do you mean?"
    m "We could just notice the days that are already special. Even if they don't seem that way at first."
    "Aiko lowered her camera."
    a "That's actually pretty good."
    r "Agreed. Though I still need a pen."
    "I handed her mine."
    h "Then it's settled! No pressure to do anything extraordinary."
    a "Except on my birthday. I expect fireworks."
    r "Denied."
    "I looked around the table. It sounded like a ridiculous amount of effort for something that wouldn't improve my grades."
    "But somehow, I liked the idea."
    menu:
        "Help Hana organise the club's first activity.":
            $ uwf_record_choice("ch01_club_role", "hana")
            $ uwf_add_affection("hana", 10)
            h "Really? We could plan something for next week!"
            mc "As long as there's a budget for snacks."
        "Help Reina organise the archive.":
            $ uwf_record_choice("ch01_club_role", "reina")
            $ uwf_add_affection("reina", 10)
            r "Good. Someone else who appreciates a sensible filing system."
            mc "Let's not get carried away."
        "Help Aiko plan a photography project.":
            $ uwf_record_choice("ch01_club_role", "aiko")
            $ uwf_add_affection("aiko", 10)
            a "Yes! Our first assignment: make Reina smile voluntarily."
            r "An impossible project."
        "Help Miyu put together the club journal.":
            $ uwf_record_choice("ch01_club_role", "miyu")
            $ uwf_add_affection("miyu", 10)
            m "I'd appreciate that. I wasn't sure how to begin."
            mc "We can figure it out together."
    $ uwf_set_flag("memory_club_joined", True)
    "We spent the next half hour discussing ideas. Aiko wanted a summer festival outing. Hana suggested a picnic. Reina insisted that examinations came first."
    "Miyu quietly wrote everything down, including several ideas that had already been rejected."
    mc "What's the point of recording those?"
    m "Sometimes the things we don't do are interesting too."
    "I considered that for a moment."
    h "Why don't we each write down one thing we'd like to do before graduation?"
    a "Only one? That's cruel."
    r "Start with one. We can revise the list later."
    "Hana passed around scraps of paper."
    "Aiko wanted to take a photograph worth framing. Reina wanted to finish a project she could be proud of."
    "Miyu wanted to finish a story. Hana wanted us all to have a picnic together."
    h "And you, Haruto?"
    mc "I haven't decided yet."
    m "You can leave it blank for now."
    "I folded my empty slip and put it beside the others."
    a "Look at us. Already making history."
    r "We've made a pile of paper."
    a "History starts somewhere!"
    $ uwf_set_scene("chapter_01_sixth_chair")
    "When we began tidying up, I counted the chairs around the table."
    "Six."
    "There were only five of us."
    mc "Are we expecting anyone else?"
    show hana neutral
    h "Hmm?"
    mc "The extra chair."
    r "Probably left over from whoever used the room before us."
    show miyu neutral
    "Miyu looked at the empty chair, then down at her notebook."
    m "Probably."
    a "We can use it for our bags! Problem solved."
    "Aiko placed her bag on the seat."
    "For some reason, that felt wrong."
    "I couldn't explain why. It was just a chair."
    $ uwf_set_flag("sixth_chair_noticed", True)
    h "Same time tomorrow?"
    r "After we've finished our assignments."
    a "Tomorrow, then!"
    m "See you tomorrow."
    "We gathered our things and left."
    scene bg street
    with fade
    stop ambience fadeout 1.0
    play ambience audio.city_ambience fadein 1.0 fadeout 0.8 if_changed
    play music audio.sunset fadeout 1.0 fadein 1.0 if_changed
    $ uwf_set_scene("chapter_01_walk_home")
    show hana happy at sprite_center, sprite_entrance
    h "So? What did you think?"
    mc "I think I've accidentally joined a club."
    h "That's not an answer."
    mc "It was fun. Honestly."
    show hana laughing
    h "Good! I was hoping you'd like it."
    mc "How did you convince everyone to join?"
    h "I didn't really have to. Everyone had something they wanted to do."
    mc "Even Reina?"
    h "Especially Reina. She just likes pretending she's too busy."
    "I smiled at the thought of her meticulously labelled folders."
    h "I'm glad you came, though. It feels more like a proper group now."
    mc "I'll try not to lower the average too much."
    h "You're not being graded on friendship, you know."
    mc "Good. I'd hate to see Reina's marking scheme."
    show hana laughing
    h "There'd definitely be a spreadsheet."
    "We walked until we reached the corner where our routes separated."
    h "See you tomorrow, Haruto."
    mc "See you tomorrow."
    hide hana
    with dissolve
    "I watched her walk away. The first day of our final year was over."
    "There were assignments to finish, plans to make, and an entire year of memories waiting to happen."
    "For once, I didn't mind thinking about school."
    "I wondered what we'd all be doing a year from now."
    stop ambience fadeout 1.0
    stop music fadeout 2.0
    scene black
    with fade
    $ uwf_set_flag("chapter_01_completed", True)
    jump uwf_chapter_02
