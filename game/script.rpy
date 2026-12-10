# Until We Forget - Story entry point and replay selection.
label start:
    $ player_name = "Haruto"
    $ current_loop = max(1, persistent.uwf_completed_playthroughs + 1, persistent.uwf_total_loops + 1)
    if persistent.uwf_completed_playthroughs > 0:
        jump uwf_replay_selection
    jump uwf_prologue

# Fresh story state is created by Start(label), not by jumping from an old save.
label uwf_start_full:
    $ player_name = "Haruto"
    $ current_loop = max(1, persistent.uwf_completed_playthroughs + 1, persistent.uwf_total_loops + 1)
    $ uwf_record_choice("replay_start", "full")
    jump uwf_prologue

label uwf_start_shortcut:
    $ player_name = "Haruto"
    $ current_loop = max(1, persistent.uwf_completed_playthroughs + 1, persistent.uwf_total_loops + 1)
    $ uwf_record_choice("replay_start", "shortcut")
    jump uwf_common_shortcut

label uwf_start_final:
    $ player_name = "Haruto"
    $ current_loop = max(1, persistent.uwf_completed_playthroughs + 1, persistent.uwf_total_loops + 1)
    $ uwf_record_choice("replay_start", "remember")
    jump uwf_final_timeline
