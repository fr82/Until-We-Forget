
# ==========================================
# UNTIL WE FORGET
# Memory and Discovery System
# ==========================================


# ==========================================
# MEMORY DATABASE
# ==========================================

define UWF_MEMORY_DATABASE = {

    "familiar_morning": {
        "title": "Familiar Morning",
        "description": "This morning feels strangely familiar.",
        "category": "deja_vu",
        "source": "common",
        "retain": False
    },

    "repeated_conversation": {
        "title": "Repeated Conversation",
        "description": "These exact words have been spoken before.",
        "category": "deja_vu",
        "source": "common",
        "retain": False
    },

    "impossible_date": {
        "title": "Impossible Date",
        "description": "The calendar does not match the passing days.",
        "category": "anomaly",
        "source": "common",
        "retain": True
    },

    "missing_person": {
        "title": "Missing Person",
        "description": "Someone is missing, but nobody remembers who.",
        "category": "anomaly",
        "source": "common",
        "retain": True
    },

    "forgotten_promise": {
        "title": "Forgotten Promise",
        "description": "Hana remembers a promise that was never made.",
        "category": "relationship",
        "source": "hana",
        "retain": True
    },

    "repeated_farewell": {
        "title": "Repeated Farewell",
        "description": "Hana has said goodbye like this before.",
        "category": "relationship",
        "source": "hana",
        "retain": True
    },

    "impossible_records": {
        "title": "Impossible Records",
        "description": "Reina discovers contradictory school records.",
        "category": "anomaly",
        "source": "reina",
        "retain": True
    },

    "system_anomaly": {
        "title": "System Anomaly",
        "description": "Reina finds evidence that reality is being altered.",
        "category": "simulation",
        "source": "reina",
        "retain": True
    },

    "missing_photograph": {
        "title": "Missing Photograph",
        "description": "Aiko finds a photograph with someone missing.",
        "category": "relationship",
        "source": "aiko",
        "retain": True
    },

    "forgotten_voice": {
        "title": "Forgotten Voice",
        "description": "Aiko remembers a voice she cannot identify.",
        "category": "relationship",
        "source": "aiko",
        "retain": True
    },

    "recurring_dream": {
        "title": "Recurring Dream",
        "description": "Miyu dreams about events that have not happened.",
        "category": "deja_vu",
        "source": "miyu",
        "retain": True
    },

    "previous_timeline": {
        "title": "Previous Timeline",
        "description": "Miyu remembers a different version of this world.",
        "category": "simulation",
        "source": "miyu",
        "retain": True
    },

    "yuna_name": {
        "title": "Yuna's Name",
        "description": "The forgotten girl's name is Yuna.",
        "category": "yuna",
        "source": "hidden",
        "retain": True
    },

    "yuna_memory": {
        "title": "Yuna's Memory",
        "description": "A forgotten memory reveals Yuna's existence.",
        "category": "yuna",
        "source": "hidden",
        "retain": True
    },

    "simulation_origin": {
        "title": "Simulation Origin",
        "description": "This world was created for a reason.",
        "category": "simulation",
        "source": "final",
        "retain": True
    },

    "first_loop": {
        "title": "The First Loop",
        "description": "The truth behind the original timeline.",
        "category": "truth",
        "source": "final",
        "retain": True
    }
}


# ==========================================
# DISCOVERY REQUIREMENTS
# ==========================================

define UWF_YUNA_REQUIREMENTS = (
    "missing_person",
    "missing_photograph",
    "forgotten_voice"
)

define UWF_SIMULATION_REQUIREMENTS = (
    "impossible_date",
    "impossible_records",
    "system_anomaly",
    "previous_timeline"
)

define UWF_TRUTH_REQUIREMENTS = (
    "forgotten_promise",
    "repeated_farewell",
    "impossible_records",
    "system_anomaly",
    "missing_photograph",
    "forgotten_voice",
    "recurring_dream",
    "previous_timeline",
    "yuna_name",
    "yuna_memory",
    "simulation_origin",
    "first_loop"
)


# ==========================================
# ADDITIONAL SAVE-SPECIFIC DATA
# ==========================================

default memory_discovery_log = []

default recalled_memories = []


# ==========================================
# MEMORY FUNCTIONS
# ==========================================

init python:

    def uwf_validate_memory(memory_id):
        """
        Checks whether a memory exists
        in the memory database.
        """

        if memory_id not in UWF_MEMORY_DATABASE:

            raise ValueError(
                "Invalid memory ID: "
                + str(memory_id)
            )

        return True


    def uwf_get_memory(memory_id):
        """
        Returns information about a memory.
        """

        uwf_validate_memory(memory_id)

        return dict(
            UWF_MEMORY_DATABASE[memory_id]
        )


    def uwf_has_memory(
        memory_id,
        include_persistent=True
    ):
        """
        Checks current and optionally
        permanently retained memories.
        """

        uwf_validate_memory(memory_id)

        if memory_id in store.memory_fragments:
            return True

        if include_persistent:

            if memory_id in persistent.uwf_retained_memories:
                return True

        return False


    def uwf_retain_memory(memory_id):
        """
        Permanently retains an eligible memory.
        """

        uwf_validate_memory(memory_id)

        memory = UWF_MEMORY_DATABASE[memory_id]

        if not memory["retain"]:
            return False

        if memory_id not in store.memory_fragments:
            return False

        if memory_id in persistent.uwf_retained_memories:
            return False

        persistent.uwf_retained_memories = (
            persistent.uwf_retained_memories
            + [memory_id]
        )

        renpy.save_persistent()

        return True


    def uwf_discover_memory(
        memory_id,
        retain=None,
        play_effect=False
    ):
        """
        Discovers a memory in the current game.

        Memories cannot be discovered twice
        within the same current memory state.

        Retain defaults to the memory's
        database configuration.
        """

        uwf_validate_memory(memory_id)

        if memory_id in store.memory_fragments:
            return False

        memory = UWF_MEMORY_DATABASE[memory_id]

        store.memory_fragments.append(
            memory_id
        )

        store.memory_discovery_log.append({

            "memory": memory_id,

            "chapter": store.current_chapter,

            "day": store.current_day,

            "scene": store.current_scene,

            "route": store.current_route,

            "loop": store.current_loop
        })

        if retain is None:

            retain = memory["retain"]

        if retain:

            uwf_retain_memory(memory_id)

        if play_effect:

            renpy.sound.play(
                "audio/sfx/memory_flash.mp3"
            )

        uwf_set_flag(
            "memory_" + memory_id,
            True
        )

        return True


    def uwf_recall_memory(memory_id):
        """
        Recalls a memory retained from
        an earlier timeline or playthrough.
        """

        uwf_validate_memory(memory_id)

        if memory_id not in persistent.uwf_retained_memories:
            return False

        if memory_id in store.recalled_memories:
            return False

        store.recalled_memories.append(
            memory_id
        )

        if memory_id not in store.memory_fragments:

            store.memory_fragments.append(
                memory_id
            )

        uwf_set_flag(
            "memory_" + memory_id,
            True
        )

        return True


# ==========================================
# MEMORY COLLECTION FUNCTIONS
# ==========================================

    def uwf_get_all_memories(
        include_persistent=True
    ):
        """
        Returns all known memory IDs
        without duplicates.
        """

        known_memories = set(
            store.memory_fragments
        )

        if include_persistent:

            known_memories.update(
                persistent.uwf_retained_memories
            )

        return [

            memory_id

            for memory_id in UWF_MEMORY_DATABASE

            if memory_id in known_memories
        ]


    def uwf_memory_count(
        include_persistent=True
    ):
        """
        Returns the number of known memories.
        """

        return len(

            uwf_get_all_memories(
                include_persistent
            )
        )


    def uwf_total_memory_count():
        """
        Returns the total number of
        discoverable memories.
        """

        return len(
            UWF_MEMORY_DATABASE
        )


    def uwf_memory_completion():
        """
        Returns overall memory completion
        as a percentage.
        """

        total = uwf_total_memory_count()

        if total == 0:
            return 0.0

        return round(

            (
                uwf_memory_count()
                / float(total)
            ) * 100,

            2
        )


    def uwf_has_required_memories(
        required_memories,
        include_persistent=True
    ):
        """
        Checks whether every required
        memory has been discovered.
        """

        return all(

            uwf_has_memory(
                memory_id,
                include_persistent
            )

            for memory_id in required_memories
        )


    def uwf_get_missing_memories(
        required_memories,
        include_persistent=True
    ):
        """
        Returns missing memory IDs
        from a specified requirement list.
        """

        return [

            memory_id

            for memory_id in required_memories

            if not uwf_has_memory(
                memory_id,
                include_persistent
            )
        ]


    def uwf_get_memories_by_category(
        category,
        discovered_only=True
    ):
        """
        Returns memories belonging
        to a specified category.
        """

        results = []

        for memory_id, memory in UWF_MEMORY_DATABASE.items():

            if memory["category"] != category:
                continue

            if discovered_only:

                if not uwf_has_memory(memory_id):
                    continue

            results.append(
                memory_id
            )

        return results


    def uwf_get_route_memories(
        character,
        discovered_only=True
    ):
        """
        Returns memories associated
        with a character's route.
        """

        uwf_validate_character(character)

        results = []

        for memory_id, memory in UWF_MEMORY_DATABASE.items():

            if memory["source"] != character:
                continue

            if discovered_only:

                if not uwf_has_memory(memory_id):
                    continue

            results.append(
                memory_id
            )

        return results


    def uwf_route_memories_completed(character):
        """
        Checks whether all memories associated
        with a character have been discovered.
        """

        required_memories = uwf_get_route_memories(
            character,
            discovered_only=False
        )

        if not required_memories:
            return False

        return uwf_has_required_memories(
            required_memories
        )


# ==========================================
# YUNA DISCOVERY
# ==========================================

    def uwf_can_discover_yuna():
        """
        Checks whether enough clues exist
        to reveal Yuna's identity.
        """

        return uwf_has_required_memories(
            UWF_YUNA_REQUIREMENTS
        )


    def uwf_discover_yuna():
        """
        Reveals Yuna's existence.

        Called by a scripted story event.
        """

        if store.yuna_discovered:
            return False

        if not uwf_can_discover_yuna():
            return False

        store.yuna_discovered = True

        uwf_discover_memory(
            "yuna_name"
        )

        uwf_set_flag(
            "yuna_discovered",
            True
        )

        return True


    def uwf_remember_yuna():
        """
        Restores the protagonist's memory
        of Yuna during a scripted event.
        """

        if store.yuna_remembered:
            return False

        if not store.yuna_discovered:
            return False

        uwf_discover_memory(
            "yuna_memory"
        )

        store.yuna_remembered = True

        persistent.uwf_yuna_remembered = True

        uwf_set_flag(
            "yuna_remembered",
            True
        )

        renpy.save_persistent()

        return True


# ==========================================
# SIMULATION DISCOVERY
# ==========================================

    def uwf_can_discover_simulation():
        """
        Checks whether enough evidence
        exists to reveal the simulation.
        """

        return uwf_has_required_memories(
            UWF_SIMULATION_REQUIREMENTS
        )


    def uwf_discover_simulation():
        """
        Records the simulation revelation.
        """

        if store.simulation_discovered:
            return False

        if not uwf_can_discover_simulation():
            return False

        store.simulation_discovered = True

        uwf_set_flag(
            "simulation_discovered",
            True
        )

        return True


# ==========================================
# COMPLETE TRUTH
# ==========================================

    def uwf_can_discover_truth():
        """
        Checks whether the protagonist
        can uncover the complete truth.
        """

        if not store.yuna_remembered:
            return False

        if not store.simulation_discovered:
            return False

        return uwf_has_required_memories(
            UWF_TRUTH_REQUIREMENTS
        )


    def uwf_discover_truth():
        """
        Records the complete truth revelation.
        """

        if store.truth_discovered:
            return False

        if not uwf_can_discover_truth():
            return False

        store.truth_discovered = True

        uwf_set_flag(
            "truth_discovered",
            True
        )

        return True


# ==========================================
# MEMORY RESET
# ==========================================

    def uwf_reset_memories(
        preserve_retained=True
    ):
        """
        Clears current timeline memories.

        Persistent discoveries remain intact.

        If preserve_retained is enabled,
        retained memories are restored into
        the current memory collection.
        """

        for memory_id in UWF_MEMORY_DATABASE:

            uwf_set_flag(
                "memory_" + memory_id,
                False
            )

        store.memory_fragments = []

        store.memory_discovery_log = []

        store.recalled_memories = []

        store.yuna_discovered = False

        store.yuna_remembered = False

        store.simulation_discovered = False

        store.truth_discovered = False

        uwf_set_flag(
            "yuna_discovered",
            False
        )

        uwf_set_flag(
            "yuna_remembered",
            False
        )

        uwf_set_flag(
            "simulation_discovered",
            False
        )

        uwf_set_flag(
            "truth_discovered",
            False
        )

        if preserve_retained:

            for memory_id in UWF_MEMORY_DATABASE:

                if memory_id in persistent.uwf_retained_memories:

                    uwf_recall_memory(
                        memory_id
                    )


# ==========================================
# DEVELOPMENT AND DEBUGGING
# ==========================================

    def uwf_memory_summary():
        """
        Returns memory system information
        for development and testing.
        """

        return {

            "current_memories": list(
                store.memory_fragments
            ),

            "retained_memories": list(
                persistent.uwf_retained_memories
            ),

            "recalled_memories": list(
                store.recalled_memories
            ),

            "known_memories": uwf_memory_count(),

            "total_memories": uwf_total_memory_count(),

            "completion": uwf_memory_completion(),

            "yuna_discovered": store.yuna_discovered,

            "yuna_remembered": store.yuna_remembered,

            "simulation_discovered": store.simulation_discovered,

            "truth_discovered": store.truth_discovered,

            "can_discover_yuna": uwf_can_discover_yuna(),

            "can_discover_simulation": uwf_can_discover_simulation(),

            "can_discover_truth": uwf_can_discover_truth(),

            "missing_truth_memories": uwf_get_missing_memories(
                UWF_TRUTH_REQUIREMENTS
            )
        }
