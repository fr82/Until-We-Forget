# ==========================================
# UNTIL WE FORGET - Ending System
# ==========================================

define UWF_ENDING_DATABASE = {
    "hana": {"title": "A Promise Forgotten", "type": "character", "cg": "hana_farewell"},
    "reina": {"title": "Beyond the Truth", "type": "character", "cg": "reina_confession"},
    "aiko": {"title": "One Last Smile", "type": "character", "cg": "aiko_confession"},
    "miyu": {"title": "Until We Dream Again", "type": "character", "cg": "miyu_confession"},
    "system_failure": {"title": "System Failure", "type": "bad", "cg": "world_collapse"},
    "beautiful_lie": {"title": "Beautiful Lie", "type": "false", "cg": "final_choice"},
    "true_ending": {"title": "Until We Forget", "type": "true", "cg": "true_ending"}
}

define UWF_FINAL_CHOICES = ("accept_farewell", "preserve_simulation", "break_cycle", "give_up")

default persistent.uwf_ending_history = []

init python:

    def uwf_validate_ending(ending_id):
        if ending_id not in UWF_ENDING_DATABASE:
            raise ValueError("Invalid ending: " + str(ending_id))
        return True

    def uwf_get_ending(ending_id):
        uwf_validate_ending(ending_id)
        return dict(UWF_ENDING_DATABASE[ending_id])

    def uwf_is_ending_unlocked(ending_id):
        uwf_validate_ending(ending_id)
        return ending_id in persistent.uwf_unlocked_endings

    def uwf_get_unlocked_endings():
        return [ending_id for ending_id in UWF_ENDING_DATABASE
                if uwf_is_ending_unlocked(ending_id)]

    def uwf_ending_completion():
        return round(100.0 * len(uwf_get_unlocked_endings()) / len(UWF_ENDING_DATABASE), 2)

    def uwf_can_character_ending(character):
        uwf_validate_character(character)
        return (store.route_locked
                and store.current_route == character
                and uwf_has_confessed(character)
                and not store.playthrough_completed)

    def uwf_true_ending_requirements():
        return {
            "all_routes_completed": uwf_all_routes_completed(),
            "yuna_remembered": store.yuna_remembered,
            "simulation_discovered": store.simulation_discovered,
            "truth_discovered": store.truth_discovered,
            "truth_memories_collected": uwf_has_required_memories(UWF_TRUTH_REQUIREMENTS),
            "loop_available_to_break": uwf_can_break_loop(),
            "playthrough_active": not store.playthrough_completed
        }

    def uwf_can_true_ending():
        return all(uwf_true_ending_requirements().values())

    def uwf_set_final_choice(choice):
        if choice not in UWF_FINAL_CHOICES:
            raise ValueError("Invalid final choice: " + str(choice))
        if store.playthrough_completed:
            return False
        store.final_choice = choice
        uwf_record_choice("final_decision", choice)
        return True

    def uwf_get_available_final_choices():
        if store.playthrough_completed:
            return []
        choices = ["preserve_simulation", "give_up"]
        if store.current_route in UWF_CHARACTERS:
            if uwf_can_character_ending(store.current_route):
                choices.insert(0, "accept_farewell")
        if uwf_can_true_ending():
            choices.insert(0, "break_cycle")
        return choices

    def uwf_resolve_ending():
        if store.playthrough_completed:
            return store.current_ending
        choice = store.final_choice
        if choice == "break_cycle" and uwf_can_true_ending():
            return "true_ending"
        if choice == "preserve_simulation":
            return "beautiful_lie"
        if choice == "accept_farewell" and store.current_route in UWF_CHARACTERS:
            if uwf_can_character_ending(store.current_route):
                return store.current_route
        if uwf_can_collapse() or store.world_collapsing:
            return "system_failure"
        return None

    def uwf_complete_ending(ending_id):
        uwf_validate_ending(ending_id)
        if store.playthrough_completed:
            return False
        if uwf_resolve_ending() != ending_id:
            return False

        # Prevent rollback across permanent ending rewards.
        renpy.block_rollback()

        if ending_id == "true_ending":
            if not uwf_break_loop():
                return False
            store.graduation_completed = True
            persistent.uwf_true_ending_unlocked = True
            persistent.menu_corrupted = False
        elif ending_id in UWF_CHARACTERS:
            uwf_complete_route(ending_id)
        elif ending_id == "system_failure":
            uwf_begin_collapse(force=True)
            persistent.menu_corrupted = not (persistent.uwf_true_ending_unlocked or persistent.uwf_loop_broken)
        elif ending_id == "beautiful_lie":
            persistent.menu_corrupted = not (persistent.uwf_true_ending_unlocked or persistent.uwf_loop_broken)

        store.current_ending = ending_id
        uwf_set_flag("ending_" + ending_id, True)
        if ending_id not in persistent.uwf_unlocked_endings:
            persistent.uwf_unlocked_endings = persistent.uwf_unlocked_endings + [ending_id]

        persistent.uwf_ending_history = persistent.uwf_ending_history + [{
            "ending": ending_id,
            "route": store.current_route,
            "loop": store.current_loop,
            "choice": store.final_choice,
            "memories": list(uwf_get_all_memories()),
            "affection": dict(store.affection)
        }]

        uwf_complete_playthrough()
        renpy.save_persistent()
        return True

    def uwf_ending_summary():
        return {
            "current_ending": store.current_ending,
            "final_choice": store.final_choice,
            "available_choices": uwf_get_available_final_choices(),
            "unlocked_endings": uwf_get_unlocked_endings(),
            "completion": uwf_ending_completion(),
            "true_ending_requirements": uwf_true_ending_requirements(),
            "completed_playthroughs": persistent.uwf_completed_playthroughs
        }

# Reusable presentation, called after the actual ending scene.
label uwf_ending_title(ending_id):
    $ uwf_validate_ending(ending_id)
    $ ending_title_text = UWF_ENDING_DATABASE[ending_id]["title"]
    window hide
    scene black
    with Dissolve(1.0)
    centered "[ending_title_text]"
    return
