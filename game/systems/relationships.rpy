
# ==========================================
# UNTIL WE FORGET
# Relationship and Affection System
# ==========================================


# ==========================================
# RELATIONSHIP CONSTANTS
# ==========================================

define UWF_ROUTE_THRESHOLD = 40
define UWF_ROMANCE_THRESHOLD = 60
define UWF_CONFESSION_THRESHOLD = 80
define UWF_CONFESSION_MIN_EVENTS = 3

define UWF_AFFECTION_VALUES = {
    "friendly": 2,
    "compliment": 5,
    "quality_time": 10,
    "emotional_moment": 15,
    "romantic_decision": 20,
    "insensitive": -5,
    "rejection": -15
}


# ==========================================
# RELATIONSHIP FUNCTIONS
# ==========================================

init python:

    def uwf_validate_character(character):
        """
        Ensures the supplied character has a
        valid relationship route.
        """

        if character not in UWF_CHARACTERS:
            raise ValueError(
                "Invalid relationship character: "
                + str(character)
            )

        return True


    def uwf_get_affection(character):
        """
        Returns a character's current affection.
        """

        uwf_validate_character(character)

        return store.affection[character]


    def uwf_set_affection(character, value):
        """
        Sets affection within the permitted range.
        """

        uwf_validate_character(character)

        store.affection[character] = uwf_clamp(
            int(value),
            UWF_MIN_AFFECTION,
            UWF_MAX_AFFECTION
        )

        return store.affection[character]


    def uwf_add_affection(character, amount):
        """
        Increases or decreases affection.
        """

        uwf_validate_character(character)

        current_value = uwf_get_affection(character)

        return uwf_set_affection(
            character,
            current_value + int(amount)
        )


    def uwf_relationship_action(character, action):
        """
        Applies a predefined relationship action.
        """

        uwf_validate_character(character)

        if action not in UWF_AFFECTION_VALUES:
            raise ValueError(
                "Invalid relationship action: "
                + str(action)
            )

        amount = UWF_AFFECTION_VALUES[action]

        return uwf_add_affection(character, amount)


    def uwf_relationship_level(character):
        """
        Returns the current relationship level.
        """

        score = uwf_get_affection(character)

        if score >= UWF_CONFESSION_THRESHOLD:
            return "love"

        elif score >= UWF_ROMANCE_THRESHOLD:
            return "romantic_interest"

        elif score >= UWF_ROUTE_THRESHOLD:
            return "close_friend"

        elif score >= 20:
            return "friend"

        else:
            return "acquaintance"


# ==========================================
# RELATIONSHIP EVENTS
# ==========================================

    def uwf_has_relationship_event(character, event_id):
        """
        Checks whether a relationship event
        has already been completed.
        """

        uwf_validate_character(character)

        return event_id in store.relationship_events[character]


    def uwf_record_relationship_event(
        character,
        event_id,
        affection_reward=0
    ):
        """
        Records a unique relationship event.

        Affection rewards are only granted
        the first time the event is recorded.
        """

        uwf_validate_character(character)

        if uwf_has_relationship_event(character, event_id):
            return False

        store.relationship_events[character] = (
            store.relationship_events[character]
            + [event_id]
        )

        if affection_reward != 0:
            uwf_add_affection(
                character,
                affection_reward
            )

        return True


    def uwf_relationship_event_count(character):
        """
        Returns the number of completed
        relationship events.
        """

        uwf_validate_character(character)

        return len(
            store.relationship_events[character]
        )


# ==========================================
# ROUTE ELIGIBILITY
# ==========================================

    def uwf_is_route_eligible(character):
        """
        Checks whether a character's route
        is available.
        """

        uwf_validate_character(character)

        if store.route_locked:
            return store.current_route == character

        return (
            uwf_get_affection(character)
            >= UWF_ROUTE_THRESHOLD
        )


    def uwf_get_eligible_routes():
        """
        Returns all available character routes,
        ordered by affection.
        """

        eligible = [
            character
            for character in UWF_CHARACTERS
            if uwf_is_route_eligible(character)
        ]

        return sorted(
            eligible,
            key=lambda character: uwf_get_affection(character),
            reverse=True
        )


    def uwf_get_leading_characters():
        """
        Returns every character tied for
        the highest affection score.
        """

        highest_score = max(
            uwf_get_affection(character)
            for character in UWF_CHARACTERS
        )

        if highest_score == 0:
            return []

        return [
            character
            for character in UWF_CHARACTERS
            if uwf_get_affection(character) == highest_score
        ]


    def uwf_get_recommended_route():
        """
        Returns the leading eligible route.

        Returns None if no route is eligible
        or multiple routes are tied.
        """

        eligible = uwf_get_eligible_routes()

        if not eligible:
            return None

        highest_score = uwf_get_affection(eligible[0])

        leaders = [
            character
            for character in eligible
            if uwf_get_affection(character) == highest_score
        ]

        if len(leaders) != 1:
            return None

        return leaders[0]


# ==========================================
# ROUTE SELECTION
# ==========================================

    def uwf_lock_route(character, force=False):
        """
        Locks the player into a character route.

        The force parameter allows scripted
        narrative events to bypass affection
        requirements.
        """

        uwf_validate_character(character)

        if store.route_locked:
            return store.current_route == character

        if not force:
            if not uwf_is_route_eligible(character):
                return False

        store.current_route = character
        store.route_locked = True

        uwf_set_flag(
            "route_locked_" + character,
            True
        )

        return True


    def uwf_unlock_route():
        """
        Clears the current route selection.

        Intended for scripted time-loop events
        or major narrative transitions.
        """

        previous_route = store.current_route

        if previous_route is not None:
            uwf_set_flag(
                "route_locked_" + previous_route,
                False
            )

        store.current_route = None
        store.route_locked = False

        return previous_route


    def uwf_is_current_route(character):
        """
        Checks whether the player is currently
        following a particular character route.
        """

        uwf_validate_character(character)

        return store.current_route == character


# ==========================================
# CONFESSION SYSTEM
# ==========================================

    def uwf_can_confess(character):
        """
        Checks whether a character confession
        can take place.
        """

        uwf_validate_character(character)

        if not store.route_locked:
            return False

        if store.current_route != character:
            return False

        if store.confession_completed[character]:
            return False

        if uwf_get_affection(character) < UWF_CONFESSION_THRESHOLD:
            return False

        if uwf_relationship_event_count(character) < UWF_CONFESSION_MIN_EVENTS:
            return False

        return True


    def uwf_complete_confession(character):
        """
        Records a successful confession.
        """

        uwf_validate_character(character)

        if not uwf_can_confess(character):
            return False

        store.confession_completed[character] = True

        uwf_set_flag(
            "confession_" + character,
            True
        )

        return True


    def uwf_has_confessed(character):
        """
        Checks whether a confession has
        already been completed.
        """

        uwf_validate_character(character)

        return store.confession_completed[character]


# ==========================================
# ROUTE COMPLETION
# ==========================================

    def uwf_complete_route(character):
        """
        Permanently records a completed route.

        This information survives new games
        and future playthroughs.
        """

        uwf_validate_character(character)

        if store.current_route != character:
            return False

        if character in persistent.uwf_completed_routes:
            return False

        persistent.uwf_completed_routes = (
            persistent.uwf_completed_routes
            + [character]
        )

        renpy.save_persistent()

        return True


    def uwf_has_completed_route(character):
        """
        Checks whether a character route has
        been completed in any playthrough.
        """

        uwf_validate_character(character)

        return character in persistent.uwf_completed_routes


    def uwf_completed_route_count():
        """
        Returns the number of completed routes.
        """

        return sum(
            1
            for character in UWF_CHARACTERS
            if uwf_has_completed_route(character)
        )


    def uwf_all_routes_completed():
        """
        Checks whether all four character
        routes have been completed.
        """

        return all(
            uwf_has_completed_route(character)
            for character in UWF_CHARACTERS
        )


# ==========================================
# RELATIONSHIP RESET
# ==========================================

    def uwf_reset_relationships():
        """
        Resets current relationships.

        Persistent route completion data
        is deliberately preserved.
        """

        uwf_unlock_route()

        for character in UWF_CHARACTERS:

            store.affection[character] = 0

            store.relationship_events[character] = []

            store.confession_completed[character] = False

            uwf_set_flag(
                "route_locked_" + character,
                False
            )

            uwf_set_flag(
                "confession_" + character,
                False
            )


# ==========================================
# DEVELOPMENT AND DEBUGGING
# ==========================================

    def uwf_relationship_summary():
        """
        Returns relationship information
        for development and testing.
        """

        summary = {}

        for character in UWF_CHARACTERS:

            summary[character] = {
                "name": UWF_CHARACTER_NAMES[character],
                "affection": uwf_get_affection(character),
                "level": uwf_relationship_level(character),
                "events": uwf_relationship_event_count(character),
                "route_eligible": uwf_is_route_eligible(character),
                "current_route": uwf_is_current_route(character),
                "can_confess": uwf_can_confess(character),
                "confession_completed": uwf_has_confessed(character),
                "route_completed": uwf_has_completed_route(character)
            }

        return summary
