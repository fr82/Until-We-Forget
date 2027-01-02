# Until We Forget: Subsequent timelines.



label uwf_replay_selection:
    scene bg bedroom_morning
    with fade
    play music audio.morning fadein 1.5 fadeout 1.0 if_changed
    "I wonder how many mornings I've forgotten."
    "Somehow, this morning felt like a page I had already read."
    menu:
        "Where should this story begin?"
        "Start from the beginning.":
            $ uwf_record_choice("replay_start", "full")
            jump uwf_prologue
        "Return to the summer holidays." if uwf_completed_route_count() > 0:
            $ uwf_record_choice("replay_start", "shortcut")
            jump uwf_common_shortcut
        "Remember." if uwf_final_timeline_available():
            $ uwf_record_choice("replay_start", "remember")
            jump uwf_final_timeline

label uwf_common_shortcut:
    call uwf_content_warning from _call_uwf_content_warning_1
    $ uwf_set_chapter(4)
    $ uwf_set_day(110)
    $ uwf_set_scene("common_shortcut")
    $ uwf_set_phase("unease")
    $ uwf_set_flag("common_shortcut_used", True)
    python:
        for chapter_number in range(1, 5):
            uwf_set_flag("chapter_%02d_completed" % chapter_number, True)
        for memory_id in ("familiar_morning", "repeated_conversation", "missing_person", "impossible_date"):
            uwf_discover_memory(memory_id)
        for girl_id in UWF_CHARACTERS:
            uwf_set_affection(girl_id, UWF_ROUTE_THRESHOLD)
    scene bg clubroom_sunset
    with fade
    "April became May. May became June."
    "There were lunches together, exams, photographs and afternoons in the clubroom."
    "I remembered the extra chair, the familiar conversations and the document dated next March."
    scene cg group_photo
    with uwf_cg_soft
    $ uwf_unlock_cg("group_photo")
    "We had become friends again. But this time, I wanted to make different memories."
    if uwf_remember_previous_route("hana"):
        "I remembered a promise on a rooftop."
    if uwf_remember_previous_route("reina"):
        "I remembered a library and a question without an answer."
    if uwf_remember_previous_route("aiko"):
        "I remembered a camera shutter and a smile."
    if uwf_remember_previous_route("miyu"):
        "I remembered a manuscript that never seemed to end."
    $ uwf_trigger_horror_event("shortcut_familiar_morning", "deja_vu")
    $ uwf_trigger_horror_event("shortcut_repeated_conversation", "repeated_dialogue")
    $ uwf_trigger_horror_event("shortcut_impossible_date", "impossible_date")
    stop music fadeout 1.0
    jump uwf_route_selection
