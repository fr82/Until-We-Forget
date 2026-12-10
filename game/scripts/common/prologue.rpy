# Until We Forget — Prologue: A Familiar Morning
label uwf_prologue:
    call uwf_content_warning from _call_uwf_content_warning
    $ uwf_set_chapter(1)
    $ uwf_set_day(1)
    $ uwf_set_scene("prologue")
    $ uwf_set_phase("normal")
    scene black
    with fade
    centered "Prologue\nA Familiar Morning"
    play music audio.morning fadein 2.0 fadeout 1.0 if_changed
    "I wonder how many mornings I've forgotten."
    "Not the important ones. Birthdays, holidays, special occasions."
    "Just the ordinary mornings."
    "The ones that seemed too insignificant to remember."
    "A half-finished breakfast. A conversation on the way to school. Someone holding a door open because your hands were full."
    "If somebody asked me to describe an ordinary Monday from three years ago, I doubt I could tell them anything."
    "And yet, at the time, it must have felt like an entire day."
    "I suppose that's what makes ordinary things ordinary. You never expect to run out of them."
    scene bg bedroom_morning
    with dissolve
    play ambience audio.room_tone fadein 1.0 fadeout 0.8 if_changed
    "Sunlight slipped through the curtains and landed directly across my face."
    "I rolled over. The sunlight, apparently, had no intention of negotiating."
    mc "Five more minutes."
    "I reached for the alarm without opening my eyes. My hand found a textbook, a charging cable and, eventually, the phone."
    "Seven o'clock."
    "I'd set three alarms last night. Apparently, my greatest academic achievement over the holidays had been learning to sleep through two of them."
    "Outside, a car started. Somewhere in the building, a door shut."
    "The rest of the world seemed to have reached an agreement about being awake. Nobody had consulted me."
    "My phone vibrated against the bedside table."
    play sound audio.phone_notification
    "Monday, April 6."
    "The first day of my final year of high school."
    "There was a message from Hana."
    h "Good morning! Are you awake yet?"
    h "Don't forget we're walking together today!"
    "I stared at the message. Somehow, I had known exactly what it would say before opening it."
    "Then again, Hana was hardly unpredictable."
    if persistent.uwf_completed_playthroughs > 0 and not persistent.uwf_true_ending_unlocked:
        "For a moment, I remembered putting this phone down in exactly the same place."
        if persistent.uwf_completed_playthroughs >= 2:
            "I could almost remember the reply I hadn't written yet."
        "I checked the date again. Monday, April 6."
    menu:
        "I'll be ready in a minute!":
            $ uwf_record_choice("prologue_message", "friendly")
            $ uwf_add_affection("hana", 2)
            mc "I'll be ready in a minute!"
            h "Okay! Don't rush too much!"
        "You're surprisingly energetic this early.":
            $ uwf_record_choice("prologue_message", "tease")
            mc "You're surprisingly energetic this early."
            h "Someone has to be!"
        "I'm awake. See you outside.":
            $ uwf_record_choice("prologue_message", "neutral")
            mc "I'm awake. See you outside."
            h "See you soon!"
    "I put my phone down and reluctantly climbed out of bed."
    "My uniform was hanging beside the wardrobe. I'd ironed it the night before, which was unusually responsible of me."
    "One more year. Then university, work, and whatever else adults were supposed to do."
    "Everyone seemed to have a plan. I was still trying to decide what to have for breakfast."
    "On my desk lay a career questionnaire we'd been given before the holidays."
    "What do you hope to achieve in five years?"
    "I'd written my name. That was as far as I'd got."
    "I liked computers. I liked solving problems, especially the sort that came with a definite answer."
    "Unfortunately, nobody seemed to have written an instruction manual for becoming an adult."
    "I folded the questionnaire and tucked it into my bag. A problem for future Haruto."
    "Future Haruto was accumulating an impressive workload."
    "After a hurried breakfast, I returned to my room to collect my things."
    "There was a little space on the desk where the dust hadn't settled. I couldn't remember what I'd moved from there."
    "Probably a book. I'd been tidying yesterday, after all."
    "As I reached for my school bag, I had the peculiar feeling that I'd forgotten something."
    "Books. Keys. Phone. Everything was there."
    "I checked again anyway."
    stop ambience fadeout 1.0
    scene bg street
    with fade
    play ambience audio.city_ambience fadein 1.0 fadeout 0.8 if_changed
    $ uwf_set_scene("prologue_street")
    "The morning air was cool, and the trees lining the street were beginning to blossom."
    "A familiar figure stood a little further down the pavement."
    if persistent.uwf_reduced_motion:
        show hana happy at sprite_center, uwf_motion_still
    else:
        show hana happy at sprite_center, sprite_slide_left
    h "Haruto! Over here!"
    mc "Morning, Hana."
    h "You actually made it on time!"
    mc "Your confidence in me is inspiring."
    if persistent.uwf_reduced_motion:
        show hana laughing at sprite_center, uwf_motion_still
    else:
        show hana laughing at sprite_center, sprite_bounce
    h "I'm just being realistic."
    "Hana Mizuki. We'd known each other for years, and she had somehow made it her personal responsibility to ensure I arrived at school alive and reasonably presentable."
    h "I brought something for you, by the way."
    "She held out a small paper bag."
    mc "Is this a bribe?"
    h "It's a biscuit. I made too many yesterday."
    mc "How many is too many?"
    if persistent.uwf_reduced_motion:
        show hana embarrassed at sprite_center, uwf_motion_still
    else:
        show hana embarrassed at sprite_center, sprite_nod
    h "That's not important."
    mc "Hana."
    h "Thirty-two."
    mc "For how many people?"
    h "I said it wasn't important!"
    show hana laughing
    "I accepted the bag. The biscuit was still faintly warm."
    mc "It's good."
    show hana happy
    with Dissolve(0.2)
    h "You haven't even finished chewing."
    mc "I'm very efficient at reviewing biscuits."
    h "Then I'll expect a written review by tomorrow."
    "She smiled, apparently pleased with herself."
    show hana neutral
    with Dissolve(0.2)
    h "Hold still a second."
    mc "What?"
    "She reached forward and straightened my collar."
    show hana happy
    with Dissolve(0.2)
    h "There. Much better."
    menu:
        "Thanks. What would I do without you?":
            $ uwf_record_choice("prologue_collar", "warm")
            $ uwf_add_affection("hana", 3)
            mc "Thanks. What would I do without you?"
            show hana blushing
            h "Probably turn up with your shirt inside out."
            mc "That happened once."
            h "Once was enough!"
        "I could have done that myself.":
            $ uwf_record_choice("prologue_collar", "independent")
            mc "I could have done that myself."
            h "I know. But you didn't."
        "Is this your new school inspection service?":
            $ uwf_record_choice("prologue_collar", "joke")
            $ uwf_add_affection("hana", 2)
            mc "Is this your new school inspection service?"
            show hana laughing
            h "Yes. Your first inspection is free."
    show hana happy
    "We started walking towards school."
    "The little bakery on the corner was opening its shutters. Hana slowed down to look at the display."
    h "I wonder how they get their bread to look like that."
    mc "Years of training? Industrial equipment? A secret pact with a bread demon?"
    show hana laughing
    h "Definitely the last one."
    "We passed the low wall where we'd used to balance on the way home from primary school."
    mc "Remember when you insisted you could walk the whole length of that?"
    show hana embarrassed
    with Dissolve(0.2)
    h "I could have. You distracted me."
    mc "You fell into a bush."
    h "A very strategically placed bush."
    mc "I had to spend ten minutes getting leaves out of your hair."
    show hana happy
    with Dissolve(0.2)
    h "You were quite helpful back then. What happened?"
    mc "Budget cuts."
    "She nudged my shoulder. For a moment, neither of us said anything. It was a comfortable sort of silence."
    "We'd walked this road so often that I could have described every turn with my eyes closed."
    "Still, I was glad I didn't have to walk it alone."
    h "Are you excited about this year?"
    mc "Ask me again after the first maths lesson."
    h "I'm serious! It's our last year together at school."
    mc "You make it sound like we're retiring."
    h "Well, everything's going to change after graduation."
    mc "Have you decided what you're doing afterwards?"
    show hana neutral
    with Dissolve(0.2)
    h "I think I'd like to teach. Little children, maybe."
    mc "That sounds like you."
    h "Really?"
    mc "You've had years of practice explaining obvious things to me."
    show hana laughing
    h "You're not quite the age group I had in mind."
    show hana happy
    with Dissolve(0.2)
    h "But I like the idea of helping someone learn something they thought they couldn't do."
    h "When I was little, I had a teacher who never made me feel silly for asking questions. I want to be like that."
    mc "I think you'd be good at it."
    show hana blushing
    with Dissolve(0.35)
    h "Thanks."
    "She looked down at the pavement, smiling."
    h "What about you?"
    mc "Still working on that."
    h "That's okay. You don't have to decide everything today."
    "It was a surprisingly comforting thing to hear."
    "Graduation."
    "For some reason, the word made me uneasy."
    show hana neutral
    with Dissolve(0.2)
    h "Haruto?"
    mc "Sorry. Just thinking."
    h "About what?"
    mc "Nothing important."
    "A bicycle passed us. Somewhere nearby, someone was watering their garden."
    "Everything was exactly as it should have been."
    h "I want to make this year a good one."
    h "Not just exams and applications. Actual memories, you know?"
    menu:
        "Let's make some good memories together.":
            $ uwf_record_choice("prologue_future", "together")
            $ uwf_add_affection("hana", 5)
            mc "Let's make some good memories together."
            show hana happy
            h "Really? I'll hold you to that!"
        "We should get everyone involved.":
            $ uwf_record_choice("prologue_future", "friends")
            $ uwf_add_affection("hana", 2)
            mc "We should get everyone involved."
            show hana happy
            h "That's a lovely idea!"
        "Let's survive the first week first.":
            $ uwf_record_choice("prologue_future", "practical")
            mc "Let's survive the first week first."
            show hana laughing
            h "Fine, fine. One week at a time."
    show hana neutral
    h "Maybe we should write down the things we want to do this year."
    mc "A list?"
    h "Not homework. Fun things. Places to visit, things to try."
    mc "Number one: convince the school to abolish Monday mornings."
    show hana laughing
    h "Something achievable, please."
    mc "Fine. I'll settle for a decent lunch."
    show hana happy
    with Dissolve(0.2)
    h "We could ask the others for ideas. Everyone could add something."
    mc "And who's going to organise all this?"
    h "Well..."
    mc "Don't look at me like that."
    h "I haven't even asked yet!"
    "I laughed. Somehow, I'd already agreed."
    show hana neutral
    with Dissolve(0.2)
    "We reached the corner near the school. Without thinking, I slowed down."
    "I glanced behind us."
    h "Did you forget something?"
    mc "No. I thought..."
    "I wasn't sure what I'd thought. That someone was walking behind us? That we were supposed to wait here?"
    "The pavement was empty."
    mc "Never mind."
    h "Come on, then. We don't want to be late."
    $ uwf_trigger_horror_event("prologue_familiar_corner", "deja_vu")
    hide hana
    with dissolve
    stop ambience fadeout 1.0
    scene bg school_entrance
    with dissolve
    play music audio.school_days fadeout 1.0 fadein 1.0 if_changed
    play ambience audio.school_ambience fadein 1.0 fadeout 0.8 if_changed
    $ uwf_set_scene("prologue_school_entrance")
    "Students streamed through the gates, greeting friends they hadn't seen during the holidays."
    "Somewhere in the crowd, someone laughed."
    "A pair of first-years stood beside the gate, comparing their classroom assignments with identical expressions of panic."
    "I remembered being that nervous. Now the building felt almost as familiar as home."
    "The noticeboard beside the entrance was covered in club recruitment posters. A particularly ambitious one promised that joining the gardening club would change your life."
    "I wondered whether they meant spiritually or just in terms of how much soil you'd find in your shoes."
    show hana happy at sprite_center, sprite_entrance
    h "Here we are. Our final year!"
    mc "No turning back now, huh?"
    h "Why would you want to?"
    "I smiled. She was right."
    "Whatever came next, I had an entire year to figure it out."
    h "Oh, before I forget. Let's have lunch together sometime this week."
    mc "Only if there are more biscuits."
    show hana laughing
    h "You're impossible."
    "For no particular reason, those words stayed with me a little longer than they should have."
    "Then the noise of the school washed over us, and the feeling passed."
    show hana happy
    with Dissolve(0.2)
    h "Come on!"
    hide hana
    with dissolve
    "I followed her through the gates."
    "And for just a moment, I felt as though I'd done this before."
    stop ambience fadeout 1.0
    stop music fadeout 2.0
    scene black
    with fade
    $ uwf_set_flag("prologue_completed", True)
    jump uwf_chapter_01
