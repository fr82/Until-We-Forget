# Until We Forget - Real-world epilogue and permanent completion.
label uwf_epilogue:
    $ uwf_set_scene("tomorrow")
    scene black
    with fade
    centered "Epilogue\nTomorrow"
    play music audio.true_ending fadein 3.0 fadeout 1.0 if_changed
    "When I opened my eyes, I was twenty-five again."
    "The room was quiet. Beyond the window, the city was waking up."
    "I checked the date. It was the day after I had entered ELYSIUM."
    "For once, the date had changed."
    "I waited for the familiar sensation that I had forgotten something important."
    "It came, but this time I knew what it was."
    "I put the phone down and opened the window."
    "A car passed below. Somewhere, a dog barked. The sounds did not repeat."
    "I cried. Not because the system had failed, but because it was finally over."
    "The following days were not easy."
    "I made breakfast, answered messages and took walks without deciding where to go."
    "Some mornings I still wanted to return. On those mornings, I reminded myself that wanting something did not mean I had to do it."
    "I began writing again, not to reconstruct the past, but to record the days I was actually living."
    "Weeks later, I visited Yuna's memorial."
    scene cg true_ending
    with uwf_cg_final
    $ uwf_unlock_cg("true_ending")
    "I brought flowers and told her about the things I had been doing."
    "About the friends I had remembered. About the life I wanted to live."
    mc "Hana taught me that I could ask for help."
    mc "Reina taught me that I didn't need an answer to everything."
    mc "Aiko reminded me to enjoy the things I was trying to remember."
    mc "And Miyu taught me that an ending doesn't make a story meaningless."
    "I told her about a photograph we had taken beneath the cherry blossoms."
    "It existed only in my memory now. That was enough."
    mc "I wish you could have seen it."
    "The wind moved through the trees."
    "I stayed a little longer, watching the branches move."
    "Before leaving, I took out my phone and made a plan for the following morning."
    "Nothing remarkable. Just breakfast and a walk."
    "I wonder how many mornings I'll forget."
    "Maybe one day I won't remember the exact sound of her laugh."
    "Maybe I'll forget the colour of the sky on the day we first met."
    "But forgetting the details isn't the same as forgetting the person."
    "Because you were here. And because of you, so am I."
    "For the first time, I was looking forward to tomorrow."
    if not uwf_complete_ending("true_ending"):
        scene black
        centered "True ending completion was not recorded. Please load a save before the final decision."
        return
    $ uwf_archive_timeline("player_choice")
    $ renpy.save_persistent()
    stop music fadeout 3.0
    call uwf_ending_title("true_ending") from _call_uwf_ending_title_2
    call uwf_character_credits from _call_uwf_character_credits_2
    return
