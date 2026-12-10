# Until We Forget - Shared character ending completion and credits.
default uwf_character_ending_id = None

label uwf_finish_character_ending:
    # Complete only after the farewell, using the existing eligibility checks.
    if not uwf_complete_ending(uwf_character_ending_id):
        scene black
        centered "Ending completion was not recorded. Please load a save before the final decision."
        return
    $ uwf_archive_timeline("character_ending")
    $ renpy.save_persistent()
    stop music fadeout 2.0
    call uwf_ending_title(uwf_character_ending_id) from _call_uwf_ending_title_1
    call uwf_character_credits from _call_uwf_character_credits_1
    return

label uwf_character_credits:
    scene black
    with fade
    play music audio.credits fadein 2.0 fadeout 1.0 if_changed
    centered "Until We Forget"
    centered "A story of memories, love and letting go."
    centered "Thank you for playing."
    stop music fadeout 2.0
    return
