# Until We Forget — Chapter 4: A Place to Belong
label uwf_chapter_04:
    $ uwf_set_chapter(4)
    $ uwf_set_day(106)
    $ uwf_set_scene("ch04_exams")
    scene black
    with fade
    centered "Chapter 4\nA Place to Belong"
    scene bg classroom
    with dissolve
    play music audio.school_days fadein 1.5 fadeout 1.0 if_changed
    play ambience audio.school_ambience fadein 1.0 fadeout 0.8 if_changed
    "July 20. Monday."
    "There were three things I had learned about summer: the classrooms were too hot, the vending machines were always empty, and examinations somehow made time move slower."
    show aiko sad at sprite_right
    show reina neutral at sprite_left
    a "If I disappear during the mathematics exam, tell my camera I loved it."
    r "You could try revising instead of preparing your will."
    a "I revised! I highlighted an entire page."
    mc "Did you read it?"
    show aiko embarrassed
    with Dissolve(0.2)
    a "That's a separate question."
    show reina happy
    with Dissolve(0.2)
    r "An important one."
    "Reina slid a sheet of practice questions across the desk. Aiko examined it as though it were a menu in a language she couldn't read."
    a "Why are there letters in my numbers?"
    mc "Wait until you meet calculus."
    a "I don't want to meet anyone else today."
    show reina neutral
    with Dissolve(0.2)
    r "Try the first question. Forget the rest for a minute."
    a "What if I get it wrong?"
    r "Then you'll know what to revise. That's the point of practice."
    "Aiko reluctantly picked up her pencil. Reina waited without looking over her shoulder."
    a "Is it twelve?"
    r "Yes."
    show aiko happy
    with Dissolve(0.2)
    a "I'm a genius."
    mc "A remarkable recovery."
    a "I'd like to thank my family, my friends, and the number twelve."
    "Even Reina laughed. For a moment, the exam didn't seem quite so important."
    play sound audio.school_bell
    hide aiko
    hide reina
    "The teacher handed out the papers. For the next hour, the only sounds were turning pages and the occasional desperate sigh."
    "When the bell rang again, I felt as though I had been holding my breath since morning."
    scene bg corridor
    with dissolve
    $ uwf_set_scene("ch04_hana_support")
    play music audio.hana_theme fadeout 1.0 fadein 1.0 if_changed
    show hana happy at sprite_center, sprite_entrance
    h "Finished! How did it go?"
    mc "Ask me again when the results are out."
    h "That bad?"
    mc "That uncertain."
    "She handed me a bottle of water. Her own revision notes were covered in tiny drawings of flowers."
    mc "You made those notes yourself?"
    h "Mhm. I was going to make some for everyone, but I ran out of time."
    show hana sad
    with Dissolve(0.4)
    h "I hope Aiko managed alright. She looked really worried this morning."
    mc "How about you?"
    h "Me? Oh, I'm fine."
    "She answered so quickly that I wondered whether she had even considered the question."
    menu:
        "Ask Hana how she really feels.":
            $ uwf_record_choice("ch04_hana_support", "listen")
            $ uwf_add_affection("hana", 10)
            mc "You don't have to worry about everyone else first. How are you doing?"
            show hana embarrassed
            h "Honestly? I'm exhausted."
            mc "Then you deserve a break too."
            show hana happy
            with Dissolve(0.2)
            h "Thanks. I think I needed to hear that."
        "Suggest everyone celebrates after exams.":
            $ uwf_record_choice("ch04_hana_support", "celebrate")
            $ uwf_add_affection("hana", 5)
            mc "Let's celebrate when we're done. No revision notes allowed."
            show hana happy
            h "That sounds lovely."
        "Thank her for the water.":
            $ uwf_record_choice("ch04_hana_support", "thanks")
            mc "Thanks for this. I really needed it."
            show hana happy
            h "Anytime."
    h "Just a few more days, then summer."
    mc "What are you going to do on your first morning off?"
    h "Probably sleep until nine."
    mc "Nine? How scandalous."
    show hana laughing
    h "Ten, then! And I'm going to make pancakes."
    mc "For yourself?"
    h "For myself. With far too many strawberries."
    "She looked rather pleased with the idea."
    h "I used to think holidays were boring when we were little."
    mc "Because you couldn't see your friends?"
    h "Because nobody ever told me what we were doing until the last minute."
    mc "Then we'll make some plans this time."
    show hana happy
    with Dissolve(0.2)
    h "That would be nice."
    mc "We've earned it."
    scene bg classroom
    with fade
    $ uwf_set_day(109)
    $ uwf_set_scene("ch04_results")
    play music audio.reina_theme fadeout 1.0 fadein 1.0 if_changed
    "Thursday arrived with the results of our last classroom assessment."
    show reina neutral at sprite_center
    r "Well?"
    mc "Good morning to you too."
    r "Your result."
    mc "You really know how to make a person feel special."
    "I showed her my paper. She compared it with hers, then pointed to a question near the bottom."
    r "You got this one right."
    mc "Try not to sound too surprised."
    r "I used a longer method. Yours is better."
    "Coming from Reina, that was practically a standing ovation."
    menu:
        "Offer to explain your method to her.":
            $ uwf_record_choice("ch04_reina_results", "explain")
            $ uwf_add_affection("reina", 10)
            mc "Want me to show you how I did it?"
            show reina happy
            r "Please. And don't look so pleased with yourself."
            mc "Too late."
        "Challenge her to a rematch next term.":
            $ uwf_record_choice("ch04_reina_results", "rematch")
            $ uwf_add_affection("reina", 5)
            mc "Next term, same competition?"
            show reina happy
            r "Naturally."
        "Put the papers away for summer.":
            $ uwf_record_choice("ch04_reina_results", "rest")
            mc "I think my brain is officially on holiday."
            r "A generous assessment of its usual working hours."
    r "You did well this term, Haruto."
    "Reina turned her paper over. On the back was a tiny sketch of a clock mechanism."
    mc "What's that?"
    r "Something I was thinking about after I finished."
    mc "You had time to design a clock?"
    r "It's a sketch, not a design. I was wondering how much accuracy you could achieve with imperfect components."
    mc "Sounds like something you'd enjoy researching."
    r "Perhaps. I'd like to build something that isn't simply an answer to somebody else's question."
    "She folded the paper, taking care not to crease the drawing."
    mc "I'd like to see what you come up with."
    show reina happy
    r "I'll let you know when there's something worth seeing."
    mc "So did you."
    show reina embarrassed
    with Dissolve(0.2)
    r "Yes, well. Obviously."
    scene bg courtyard
    with dissolve
    $ uwf_set_scene("ch04_aiko_summer")
    play music audio.aiko_theme fadeout 1.0 fadein 1.0 if_changed
    show aiko happy at sprite_center, sprite_entrance
    a "Emergency meeting! Summer is almost here and we have absolutely no plans."
    mc "Sleeping is a plan."
    a "Not a photographic one. Look!"
    "She unfolded a list that was considerably longer than our examination timetable."
    a "Festivals, sunsets, ice cream, a trip somewhere we haven't been before..."
    mc "Are we going on holiday or completing a side quest?"
    show aiko laughing
    a "Both!"
    "At the bottom of the page she'd written: take a picture worth keeping."
    mc "What's the most important thing on the list?"
    a "Hmm. That's a difficult question."
    "She studied the page with an expression usually reserved for Reina's exam papers."
    a "Something none of us has done before. It doesn't have to be expensive or anything."
    mc "A picnic somewhere new?"
    a "Exactly! Or getting off the train at a random station and finding the best ice cream."
    mc "And if there isn't any ice cream?"
    show aiko laughing
    a "Then we photograph our disappointment."
    "She turned the list around. There were little boxes beside each activity."
    a "I left room for everyone to add something."
    mc "Even Reina?"
    a "Especially Reina. She needs an adventure."
    menu:
        "Offer to explore somewhere new with her.":
            $ uwf_record_choice("ch04_aiko_summer", "explore")
            $ uwf_add_affection("aiko", 10)
            mc "Pick somewhere. I'll come with you."
            show aiko blushing
            a "Really? Just like that?"
            mc "Someone has to carry the spare batteries."
            show aiko happy
            with Dissolve(0.2)
            a "You're officially my favourite volunteer."
        "Suggest a group outing.":
            $ uwf_record_choice("ch04_aiko_summer", "group")
            $ uwf_add_affection("aiko", 5)
            mc "We should get everyone together for a day out."
            a "Yes! I'll make another list."
        "Wish her luck with the list.":
            $ uwf_record_choice("ch04_aiko_summer", "luck")
            mc "Good luck fitting all that into one summer."
            a "Challenge accepted!"
    scene bg clubroom
    with dissolve
    $ uwf_set_scene("ch04_miyu_writing")
    play music audio.miyu_theme fadeout 1.0 fadein 1.0 if_changed
    play ambience audio.room_tone fadein 1.0 fadeout 0.8 if_changed
    show miyu neutral at sprite_center
    "Miyu was sorting loose pages into a folder when I arrived."
    mc "Finished your story?"
    m "Not yet. I thought I might write something longer over summer."
    mc "A novel?"
    show miyu embarrassed
    with Dissolve(0.2)
    m "Maybe. Calling it that makes it sound rather ambitious."
    mc "Nothing wrong with ambition."
    m "I have a beginning, and a few scenes in the middle. I keep changing the ending."
    mc "What's wrong with it?"
    m "I think I'm too fond of the characters. Every time I reach the last page, I want to give them another chapter."
    menu:
        "Offer to read her draft whenever she's ready.":
            $ uwf_record_choice("ch04_miyu_writing", "read")
            $ uwf_add_affection("miyu", 10)
            mc "If you ever want a reader, I'd like to see it. No deadline."
            show miyu happy
            m "I'd like that. Thank you."
        "Encourage her to keep writing.":
            $ uwf_record_choice("ch04_miyu_writing", "encourage")
            $ uwf_add_affection("miyu", 5)
            mc "You should keep going. It sounds worth finishing."
            show miyu happy
            m "I'll try."
        "Suggest taking a break over summer.":
            $ uwf_record_choice("ch04_miyu_writing", "break")
            mc "Maybe a holiday will give you some ideas."
            m "Perhaps you're right."
    "She closed the folder carefully, as though the people inside might hear us."
    mc "Do you have somewhere you like to write during the holidays?"
    m "By the window at home. Sometimes the library."
    mc "Doesn't the silence get lonely?"
    m "Not always. There's a difference between being alone and feeling lonely."
    "She glanced towards the other chairs."
    m "Although I think I'll miss hearing everyone argue about nothing."
    mc "I could send you recordings of Aiko complaining about mathematics."
    show miyu happy
    m "That might be a little too authentic."
    mc "Fair enough."
    m "I hope we all have something interesting to tell each other when we come back."
    mc "Even if it's just a story about a quiet afternoon."
    m "Those can be good stories too."
    scene bg clubroom_sunset
    with fade
    $ uwf_set_day(110)
    $ uwf_set_scene("ch04_celebration")
    play music audio.clubroom fadeout 1.0 fadein 1.0 if_changed
    show hana happy at sprite_four_1
    show reina neutral at sprite_four_2
    show aiko happy at sprite_four_3
    show miyu neutral at sprite_four_4
    "Friday. Our last afternoon before the summer holidays."
    "Hana had brought snacks. Aiko had brought her camera. Reina had brought a spreadsheet."
    a "Reina, it's a party."
    r "It's an inventory of our archive."
    a "A party with a spreadsheet is a meeting."
    h "Then let's finish the meeting and have the party!"
    show miyu happy
    m "I brought the journal. We could write something about our first term."
    mc "I'll start. We survived."
    show aiko laughing
    a "Inspirational. Put that on the cover."
    "We passed the journal around the table. Hana wrote about the lunches we'd shared. Reina recorded our achievements. Aiko drew a camera in the margin. Miyu wrote a few lines about the changing seasons."
    "When it reached me, I stared at the blank space beneath their entries."
    "Four months ago, I hadn't expected this room to become such an important part of my life."
    a "Wait! We need to check our wishes from April."
    "She rummaged through the journal until she found the page."
    h "We still haven't had our picnic."
    r "We have an entire summer to rectify that."
    a "And I have about a thousand photographs to sort through."
    m "My story is longer than it was in April. That's something."
    mc "What about my wish?"
    a "You didn't write one!"
    mc "Then technically I haven't failed."
    show reina happy
    r "An excellent demonstration of how to set meaningless objectives."
    "Hana placed the envelope of letters to our future selves beside the journal."
    h "We should keep these safe until graduation."
    a "No opening them early. Not even if you're curious."
    r "I'll put them in the archive."
    m "I wonder whether we'll remember writing them."
    mc "That's why we're keeping them, isn't it?"
    "Miyu smiled, and Hana passed the last biscuit around the table, breaking it into five uneven pieces."
    menu:
        "Help Hana plan a summer gathering.":
            $ uwf_record_choice("ch04_summer_priority", "hana")
            $ uwf_add_affection("hana", 15)
            mc "Hana, want some help planning a gathering over summer?"
            show hana blushing
            h "I'd love that. We could make something together."
        "Offer Reina help with the archive.":
            $ uwf_record_choice("ch04_summer_priority", "reina")
            $ uwf_add_affection("reina", 15)
            mc "Reina, send me that spreadsheet. I'll help sort the archive."
            show reina happy
            r "Finally. A sensible use of your free time."
        "Make plans with Aiko for her photo project.":
            $ uwf_record_choice("ch04_summer_priority", "aiko")
            $ uwf_add_affection("aiko", 15)
            mc "Aiko, let's make a start on that summer list."
            show aiko happy
            a "Yes! I'm holding you to that."
        "Arrange a reading afternoon with Miyu.":
            $ uwf_record_choice("ch04_summer_priority", "miyu")
            $ uwf_add_affection("miyu", 15)
            mc "Miyu, would you like to spend an afternoon reading together?"
            show miyu blushing
            m "That sounds really nice."
    "We ate until the plates were empty and argued about which photograph should represent our first term."
    "Eventually, Reina began gathering the paperwork."
    a "Before we go, everyone has to tell us one good thing about this term."
    h "Getting to eat lunch together."
    r "Finding someone who can occasionally solve a problem faster than me."
    mc "Occasionally?"
    r "Don't push your luck."
    m "Having people to share my writing with."
    a "Mine is that I have four people who haven't blocked my messages yet."
    h "Haruto?"
    "I looked around the table."
    mc "Joining this club."
    "Nobody made a joke about that. Aiko lifted her camera, then lowered it again."
    a "Some things don't need a picture."
    $ uwf_set_scene("ch04_impossible_date")
    r "Haruto, could you check the date on that club summary?"
    "I picked up a sheet from the archive. It listed our activities, the photographs we'd taken and the names of our members."
    "At the bottom was a date."
    stop music fadeout 1.0
    "March 19. Next year."
    "The document was marked as a completed annual summary."
    mc "Reina, did you print a template for next March?"
    show reina neutral
    r "No. Why?"
    mc "This says we've already finished the year."
    "She took the sheet and frowned."
    r "That's strange. It should be today's date."
    show aiko neutral
    a "Maybe the printer's clock is broken?"
    r "Printers don't write annual summaries."
    "She read the page again."
    r "I'll check the original file after the holidays. It must be an old template."
    "I looked at the date one last time."
    "March 19."
    "I tried to remember whether March nineteenth meant anything to me."
    "Nothing came to mind, but the date felt oddly familiar."
    "Perhaps I'd seen it on the school calendar."
    "I couldn't explain why I suddenly wanted to put the paper down."
    $ uwf_discover_memory("impossible_date")
    $ uwf_trigger_horror_event("ch04_future_document", "impossible_date")
    $ uwf_set_flag("ch04_future_document_found", True)
    play music audio.sunset fadein 2.0 fadeout 1.0 if_changed
    show hana happy
    h "Come on, everyone. We can worry about paperwork next term."
    "Reina slipped the document into her folder. I tried to forget about it."
    scene bg school_entrance
    with fade
    $ uwf_set_scene("ch04_departure")
    play ambience audio.wind_ambience fadein 1.0 fadeout 0.8 if_changed
    "Outside, the late afternoon sun warmed the pavement."
    "We stood together at the entrance, reluctant to be the first to leave."
    show hana happy at sprite_four_1
    show reina neutral at sprite_four_2
    show aiko happy at sprite_four_3
    show miyu happy at sprite_four_4
    a "Nobody's allowed to become boring over summer."
    r "A devastating restriction for you."
    a "Hey!"
    h "Let's keep in touch, okay?"
    m "I'll miss this room."
    a "Group chat stays active. That's an official rule."
    r "Please define active."
    a "At least one interesting thing a week."
    mc "Does a picture of breakfast count?"
    h "Only if it's good breakfast."
    m "I'll look forward to seeing everyone's pictures."
    "We lingered by the gate, making promises about a summer that still seemed impossibly long."
    "I had never been particularly good at making plans. This time, I wanted to keep them."
    mc "It's only a holiday. We'll be back."
    h "See you tomorrow, Haruto."
    show hana embarrassed
    h "Well... soon, anyway."
    "I smiled."
    "For the first time in a long while, I felt as though I had somewhere to belong."
    "I wondered what the summer would bring, and who I would spend it with."
    $ uwf_set_flag("chapter_04_completed", True)
    stop ambience fadeout 1.0
    stop music fadeout 2.0
    scene black
    with fade
    jump uwf_route_selection
