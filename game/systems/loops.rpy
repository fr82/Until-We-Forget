
# ==========================================
# UNTIL WE FORGET
# Time Loop Management System
# ==========================================


# ==========================================
# LOOP CONSTANTS
# ==========================================

define UWF_LOOP_REASONS = (

    "simulation_collapse",

    "forced_reset",

    "failed_escape",

    "player_choice",

    "character_ending",

    "unknown"
)

define UWF_LOOP_AWARENESS_RETENTION = 0.5

define UWF_LOOP_AWARENESS_BONUS = 5


# ==========================================
# ADDITIONAL LOOP STATE
# ==========================================

default loop_reset_in_progress = False

default last_loop_reason = None

default last_loop_route = None

default last_loop_ending = None

default timeline_choice_history = []

default character_loop_awareness = {

    "hana": 0,

    "reina": 0,

    "aiko": 0,

    "miyu": 0
}

default character_recalled_events = {

    "hana": [],

    "reina": [],

    "aiko": [],

    "miyu": []
}

default persistent.uwf_timeline_archive = []

default persistent.uwf_loop_broken = False


# ==========================================
# GENERAL LOOP FUNCTIONS
# ==========================================

init python:

    def uwf_get_loop():

        return store.current_loop


    def uwf_get_total_loops():

        return persistent.uwf_total_loops


    def uwf_is_first_loop():

        return store.current_loop == 1


    def uwf_is_repeated_timeline():

        return store.current_loop > 1


    def uwf_has_previous_timelines():

        return (

            store.current_loop > 1

            or persistent.uwf_total_loops > 0

            or persistent.uwf_completed_playthroughs > 0
        )


    def uwf_validate_loop_reason(reason):

        if reason not in UWF_LOOP_REASONS:

            raise ValueError(
                "Invalid loop reset reason: "
                + str(reason)
            )

        return True


# ==========================================
# TIMELINE SNAPSHOTS
# ==========================================

    def uwf_create_timeline_snapshot(
        reason="unknown"
    ):

        uwf_validate_loop_reason(reason)

        return {

            "loop": store.current_loop,

            "reason": reason,

            "chapter": store.current_chapter,

            "day": store.current_day,

            "scene": store.current_scene,

            "route": store.current_route,

            "ending": store.current_ending,

            "affection": dict(
                store.affection
            ),

            "relationship_events": {

                character: list(
                    store.relationship_events[character]
                )

                for character in UWF_CHARACTERS
            },

            "confessions": dict(
                store.confession_completed
            ),

            "memories": list(
                store.memory_fragments
            ),

            "retained_memories": list(
                persistent.uwf_retained_memories
            ),

            "instability": store.world_instability,

            "corruption": store.corruption_level,

            "awareness": store.protagonist_awareness,

            "choices": [

                dict(choice)

                for choice in store.choice_history
            ],

            "yuna_discovered": store.yuna_discovered,

            "yuna_remembered": store.yuna_remembered,

            "simulation_discovered": (
                store.simulation_discovered
            ),

            "truth_discovered": store.truth_discovered
        }


    def uwf_archive_timeline(
        reason="unknown"
    ):

        snapshot = uwf_create_timeline_snapshot(
            reason
        )

        store.loop_history.append(
            snapshot
        )

        persistent.uwf_timeline_archive = (

            persistent.uwf_timeline_archive

            + [snapshot]
        )

        renpy.save_persistent()

        return snapshot


    def uwf_get_previous_timeline():

        if not store.loop_history:

            return None

        return store.loop_history[-1]


    def uwf_get_archived_timelines():

        return list(
            persistent.uwf_timeline_archive
        )


    def uwf_get_timeline_count():

        return len(
            persistent.uwf_timeline_archive
        )


# ==========================================
# PREVIOUS TIMELINE MEMORIES
# ==========================================

    def uwf_remember_previous_choice(
        choice_id,
        selected_option=None,
        include_persistent=True
    ):

        timelines = list(
            store.loop_history
        )

        if include_persistent:

            timelines.extend(
                persistent.uwf_timeline_archive
            )

        for timeline in timelines:

            for choice in timeline.get(
                "choices",
                []
            ):

                if choice["choice"] != choice_id:

                    continue

                if selected_option is None:

                    return True

                if choice["option"] == selected_option:

                    return True

        return False


    def uwf_remember_previous_route(character):

        uwf_validate_character(character)

        for timeline in store.loop_history:

            if timeline.get("route") == character:

                return True

        for timeline in persistent.uwf_timeline_archive:

            if timeline.get("route") == character:

                return True

        return uwf_has_completed_route(
            character
        )


    def uwf_remember_previous_event(
        character,
        event_id
    ):

        uwf_validate_character(character)

        timelines = (

            list(store.loop_history)

            + list(persistent.uwf_timeline_archive)
        )

        for timeline in timelines:

            events = timeline.get(
                "relationship_events",
                {}
            )

            if event_id in events.get(
                character,
                []
            ):

                return True

        return False


# ==========================================
# CHARACTER LOOP AWARENESS
# ==========================================

    def uwf_get_character_awareness(character):

        uwf_validate_character(character)

        return store.character_loop_awareness[
            character
        ]


    def uwf_set_character_awareness(
        character,
        value
    ):

        uwf_validate_character(character)

        store.character_loop_awareness[
            character
        ] = uwf_clamp(

            int(value),

            0,

            100
        )

        return store.character_loop_awareness[
            character
        ]


    def uwf_add_character_awareness(
        character,
        amount
    ):

        current_value = uwf_get_character_awareness(
            character
        )

        return uwf_set_character_awareness(

            character,

            current_value + int(amount)
        )


    def uwf_get_character_awareness_stage(
        character
    ):

        awareness = uwf_get_character_awareness(
            character
        )

        if awareness >= 90:

            return "fully_aware"

        elif awareness >= 70:

            return "remembering"

        elif awareness >= 40:

            return "suspicious"

        elif awareness >= 20:

            return "deja_vu"

        return "unaware"


    def uwf_character_is_aware(
        character,
        threshold=70
    ):

        return (

            uwf_get_character_awareness(character)

            >= threshold
        )


    def uwf_character_recall_event(
        character,
        event_id,
        awareness_reward=10
    ):

        uwf_validate_character(character)

        if event_id in store.character_recalled_events[
            character
        ]:

            return False

        if not uwf_remember_previous_event(
            character,
            event_id
        ):

            return False

        store.character_recalled_events[
            character
        ].append(
            event_id
        )

        uwf_add_character_awareness(

            character,

            awareness_reward
        )

        return True


    def uwf_reset_character_awareness(
        preserve_fraction=0.0
    ):

        preserve_fraction = uwf_clamp(

            float(preserve_fraction),

            0.0,

            1.0
        )

        for character in UWF_CHARACTERS:

            previous_awareness = (
                uwf_get_character_awareness(character)
            )

            retained_awareness = int(

                previous_awareness

                * preserve_fraction
            )

            uwf_set_character_awareness(

                character,

                retained_awareness
            )

            store.character_recalled_events[
                character
            ] = []


# ==========================================
# LOOP RESET ELIGIBILITY
# ==========================================

    def uwf_can_reset_loop():

        if store.loop_broken:

            return False

        if store.loop_reset_in_progress:

            return False

        return True


# ==========================================
# TIMELINE RESET
# ==========================================

    def uwf_reset_timeline(
        reason="simulation_collapse",
        preserve_memories=True,
        preserve_awareness=True,
        character_awareness_retention=0.0
    ):

        uwf_validate_loop_reason(reason)

        if not uwf_can_reset_loop():

            return False

        renpy.block_rollback()

        store.loop_reset_in_progress = True

        previous_awareness = (
            store.protagonist_awareness
        )

        store.last_loop_reason = reason

        store.last_loop_route = (
            store.current_route
        )

        store.last_loop_ending = (
            store.current_ending
        )

        # Archive the old timeline before
        # resetting any of its data.

        uwf_archive_timeline(reason)

        store.timeline_choice_history.extend([

            dict(choice)

            for choice in store.choice_history
        ])

        # Retain eligible discovered memories.

        if preserve_memories:

            for memory_id in store.memory_fragments:

                uwf_retain_memory(memory_id)

        # Reset story flags and choices.

        store.story_flags = {}

        store.choice_history = []

        # Reset character relationships.

        uwf_reset_relationships()

        # Reset memories and discoveries.

        uwf_reset_memories(

            preserve_retained=preserve_memories
        )

        # Reset horror progression.

        uwf_reset_horror(

            preserve_awareness=False
        )

        # Restore part of the protagonist's
        # awareness from the previous loop.

        if preserve_awareness:

            retained_awareness = int(

                previous_awareness

                * UWF_LOOP_AWARENESS_RETENTION
            )

            retained_awareness += (
                UWF_LOOP_AWARENESS_BONUS
            )

            uwf_set_awareness(
                retained_awareness
            )

        # Reset character awareness.

        uwf_reset_character_awareness(

            character_awareness_retention
        )

        # Reset story progression.

        store.current_chapter = 1

        store.current_day = 1

        store.current_scene = "prologue"

        store.story_phase = "normal"

        # Reset ending-related state.

        store.current_ending = None

        store.final_choice = None

        store.graduation_completed = False

        store.playthrough_completed = False

        # Record the new timeline.

        store.current_loop += 1

        persistent.uwf_total_loops += 1

        store.loop_memories = list(
            store.memory_fragments
        )

        uwf_set_flag(
            "timeline_repeated",
            True
        )

        uwf_set_flag(
            "loop_reset_" + reason,
            True
        )

        store.loop_reset_in_progress = False

        renpy.save_persistent()

        return True


# ==========================================
# BREAKING THE LOOP
# ==========================================

    def uwf_can_break_loop():

        if store.loop_broken:

            return False

        if store.loop_reset_in_progress:

            return False

        if not store.truth_discovered:

            return False

        if not store.yuna_remembered:

            return False

        if not store.simulation_discovered:

            return False

        if not uwf_has_required_memories(
            UWF_TRUTH_REQUIREMENTS
        ):

            return False

        return True


    def uwf_break_loop():

        if not uwf_can_break_loop():

            return False

        renpy.block_rollback()

        store.loop_broken = True

        persistent.uwf_loop_broken = True

        uwf_set_phase("resolution")

        uwf_stabilise_world(

            instability=0,

            corruption=0
        )

        uwf_set_flag(
            "loop_broken",
            True
        )

        renpy.save_persistent()

        return True


    def uwf_has_broken_loop():

        return store.loop_broken


    def uwf_has_ever_broken_loop():

        return persistent.uwf_loop_broken


# ==========================================
# DEVELOPMENT AND DEBUGGING
# ==========================================

    def uwf_loop_summary():

        return {

            "current_loop": store.current_loop,

            "total_resets": (
                persistent.uwf_total_loops
            ),

            "first_loop": uwf_is_first_loop(),

            "previous_timelines": (
                uwf_has_previous_timelines()
            ),

            "last_loop_reason": (
                store.last_loop_reason
            ),

            "last_loop_route": (
                store.last_loop_route
            ),

            "last_loop_ending": (
                store.last_loop_ending
            ),

            "archived_timelines": (
                uwf_get_timeline_count()
            ),

            "retained_memories": list(
                persistent.uwf_retained_memories
            ),

            "protagonist_awareness": (
                store.protagonist_awareness
            ),

            "character_awareness": {

                character: {

                    "value": (
                        uwf_get_character_awareness(
                            character
                        )
                    ),

                    "stage": (
                        uwf_get_character_awareness_stage(
                            character
                        )
                    )
                }

                for character in UWF_CHARACTERS
            },

            "can_reset": uwf_can_reset_loop(),

            "can_break_loop": uwf_can_break_loop(),

            "loop_broken": store.loop_broken,

            "ever_broken_loop": (
                persistent.uwf_loop_broken
            )
        }


# ==========================================
# TIMELINE RESET TRANSITION
# ==========================================

label uwf_loop_reset_transition:

    window hide

    stop music fadeout 1.0

    stop ambience fadeout 1.0

    stop dialogue

    play sound reality_shatter

    call uwf_effect_dark_flicker from _call_uwf_effect_dark_flicker_1

    scene black

    with Dissolve(1.0)

    pause 1.0

    play sound heartbeat

    centered "{color=#ff7777}MEMORY INTEGRITY FAILURE.{/color}"

    centered "{color=#ff7777}RESTORING INITIAL STATE...{/color}"

    stop sound fadeout 1.0

    pause 1.0

    return


# ==========================================
# TIMELINE AWAKENING TRANSITION
# ==========================================

label uwf_loop_awakening:

    scene black

    with None

    pause 1.5

    scene bg bedroom_morning

    with Dissolve(2.0)

    play music morning fadein 2.0

    play ambience room_tone fadein 2.0

    window auto

    return
