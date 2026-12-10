
# ==========================================
# UNTIL WE FORGET
# Core Game State Management
# ==========================================


# ==========================================
# GAME CONSTANTS
# ==========================================

define UWF_CHARACTERS = (
    "hana",
    "reina",
    "aiko",
    "miyu"
)

define UWF_CHARACTER_NAMES = {
    "hana": "Hana Mizuki",
    "reina": "Reina Shirogane",
    "aiko": "Aiko",
    "miyu": "Miyu"
}

define UWF_MAX_AFFECTION = 100
define UWF_MIN_AFFECTION = 0

define UWF_MAX_INSTABILITY = 100
define UWF_MIN_INSTABILITY = 0

define UWF_STORY_PHASES = (
    "normal",
    "unease",
    "awareness",
    "corruption",
    "collapse",
    "resolution"
)


# ==========================================
# STORY PROGRESSION
# ==========================================

default current_chapter = 1
default current_day = 1
default current_scene = "prologue"

default story_phase = "normal"

default current_route = None
default route_locked = False

default playthrough_completed = False


# ==========================================
# CHARACTER RELATIONSHIPS
# ==========================================

default affection = {
    "hana": 0,
    "reina": 0,
    "aiko": 0,
    "miyu": 0
}

default relationship_events = {
    "hana": [],
    "reina": [],
    "aiko": [],
    "miyu": []
}

default confession_completed = {
    "hana": False,
    "reina": False,
    "aiko": False,
    "miyu": False
}


# ==========================================
# PLAYER DECISIONS
# ==========================================

default choice_history = []
default story_flags = {}


# ==========================================
# MEMORY SYSTEM
# ==========================================

default memory_fragments = []

default yuna_discovered = False
default yuna_remembered = False

default simulation_discovered = False
default truth_discovered = False


# ==========================================
# PSYCHOLOGICAL HORROR
# ==========================================

default world_instability = 0
default corruption_level = 0

default protagonist_awareness = 0

default horror_events_seen = []

default world_collapsing = False


# ==========================================
# TIME LOOP SYSTEM
# ==========================================

default current_loop = 1

default loop_history = []
default loop_memories = []

default loop_broken = False


# ==========================================
# ENDING STATE
# ==========================================

default current_ending = None
default final_choice = None

default graduation_completed = False


# ==========================================
# PERSISTENT DATA
# ==========================================

default persistent.uwf_completed_routes = []

default persistent.uwf_unlocked_endings = []

default persistent.uwf_unlocked_cgs = []

default persistent.uwf_retained_memories = []

default persistent.uwf_completed_playthroughs = 0

default persistent.uwf_total_loops = 0

default persistent.uwf_true_ending_unlocked = False

default persistent.uwf_yuna_remembered = False


# ==========================================
# GENERAL GAME STATE FUNCTIONS
# ==========================================

init python:

    def uwf_clamp(value, minimum, maximum):
        """
        Restricts a value to a specified range.
        """

        return max(minimum, min(maximum, value))


    def uwf_set_chapter(chapter):
        """
        Updates the current story chapter.
        """

        store.current_chapter = max(1, int(chapter))


    def uwf_set_day(day):
        """
        Updates the current story day.
        """

        store.current_day = max(1, int(day))


    def uwf_next_day():
        """
        Advances the story by one day.
        """

        store.current_day += 1

        return store.current_day


    def uwf_set_scene(scene_id):
        """
        Records the current story scene.
        """

        store.current_scene = str(scene_id)


    def uwf_set_phase(phase):
        """
        Changes the current story phase.
        """

        if phase not in UWF_STORY_PHASES:
            raise ValueError(
                "Invalid story phase: " + str(phase)
            )

        store.story_phase = phase


    def uwf_set_flag(flag_name, value=True):
        """
        Stores a named story flag.
        """

        store.story_flags[flag_name] = value


    def uwf_get_flag(flag_name, default_value=False):
        """
        Retrieves a previously stored story flag.
        """

        return store.story_flags.get(
            flag_name,
            default_value
        )


    def uwf_record_choice(choice_id, selected_option):
        """
        Records a player decision.
        """

        store.choice_history.append({
            "choice": choice_id,
            "option": selected_option,
            "chapter": store.current_chapter,
            "day": store.current_day,
            "scene": store.current_scene,
            "loop": store.current_loop
        })


    def uwf_has_choice(choice_id, selected_option=None):
        """
        Checks whether a particular decision was made.
        """

        for entry in store.choice_history:

            if entry["choice"] == choice_id:

                if selected_option is None:
                    return True

                if entry["option"] == selected_option:
                    return True

        return False


    def uwf_unlock_cg(cg_id):
        """
        Permanently unlocks a CG for the future gallery.
        """

        if cg_id not in persistent.uwf_unlocked_cgs:

            persistent.uwf_unlocked_cgs = (
                persistent.uwf_unlocked_cgs + [cg_id]
            )

            renpy.save_persistent()

            return True

        return False


    def uwf_is_cg_unlocked(cg_id):
        """
        Checks whether a CG has been unlocked.
        """

        return cg_id in persistent.uwf_unlocked_cgs


    def uwf_complete_playthrough():
        """
        Records a completed playthrough.

        Prevents duplicate completion within the
        current forward-running game state.
        """

        if store.playthrough_completed:
            return False

        renpy.block_rollback()

        store.playthrough_completed = True

        persistent.uwf_completed_playthroughs += 1

        renpy.save_persistent()

        return True


    def uwf_debug_summary():
        """
        Returns the current game state for development.
        """

        return {
            "chapter": store.current_chapter,
            "day": store.current_day,
            "scene": store.current_scene,
            "phase": store.story_phase,
            "route": store.current_route,
            "route_locked": store.route_locked,
            "affection": dict(store.affection),
            "instability": store.world_instability,
            "corruption": store.corruption_level,
            "awareness": store.protagonist_awareness,
            "loop": store.current_loop,
            "memories": len(store.memory_fragments),
            "choices": len(store.choice_history),
            "ending": store.current_ending
        }
