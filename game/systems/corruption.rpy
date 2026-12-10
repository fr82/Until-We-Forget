
# ==========================================
# UNTIL WE FORGET
# Psychological Horror System
# ==========================================


# ==========================================
# HORROR CONSTANTS
# ==========================================

define UWF_HORROR_THRESHOLDS = {
    "stable": 0,
    "unsettling": 20,
    "unstable": 40,
    "corrupted": 60,
    "critical": 80,
    "collapse": 100
}

define UWF_HORROR_EVENTS = {

    "deja_vu": {
        "instability": 5,
        "corruption": 0,
        "awareness": 5
    },

    "repeated_dialogue": {
        "instability": 5,
        "corruption": 0,
        "awareness": 5
    },

    "impossible_date": {
        "instability": 10,
        "corruption": 0,
        "awareness": 10
    },

    "strange_dream": {
        "instability": 5,
        "corruption": 0,
        "awareness": 5
    },

    "unexplained_whisper": {
        "instability": 5,
        "corruption": 5,
        "awareness": 0
    },

    "visual_glitch": {
        "instability": 10,
        "corruption": 10,
        "awareness": 5
    },

    "memory_contradiction": {
        "instability": 10,
        "corruption": 5,
        "awareness": 15
    },

    "missing_character": {
        "instability": 15,
        "corruption": 10,
        "awareness": 10
    },

    "character_corruption": {
        "instability": 15,
        "corruption": 20,
        "awareness": 10
    },

    "yuna_revelation": {
        "instability": 10,
        "corruption": 5,
        "awareness": 20
    },

    "simulation_revelation": {
        "instability": 20,
        "corruption": 15,
        "awareness": 30
    },

    "reality_breakdown": {
        "instability": 30,
        "corruption": 30,
        "awareness": 15
    }
}


# ==========================================
# CORRUPTED BACKGROUND MAPPING
# ==========================================

define UWF_CORRUPTED_BACKGROUNDS = {

    "bedroom": "bedroom_corrupted",
    "bedroom_morning": "bedroom_corrupted",

    "classroom": "classroom_corrupted",
    "classroom_empty": "classroom_corrupted",
    "classroom_sunset": "classroom_corrupted",

    "clubroom": "clubroom_corrupted",
    "clubroom_night": "clubroom_corrupted",
    "clubroom_sunset": "clubroom_corrupted",

    "corridor": "corridor_corrupted",
    "corridor_night": "corridor_corrupted",

    "rooftop": "rooftop_corrupted",
    "rooftop_sunset": "rooftop_corrupted"
}


# ==========================================
# ADDITIONAL GAME STATE
# ==========================================

default horror_event_log = []

default horror_effects_enabled = True

default current_horror_music = None

default persistent.uwf_horror_discovered = False


# ==========================================
# HORROR EFFECT IMAGES
# ==========================================

image uwf_static_overlay = Solid("#ffffff")

image uwf_dark_overlay = Solid("#000000")

image uwf_red_overlay = Solid("#990022")


# ==========================================
# HORROR ANIMATIONS
# ==========================================

transform uwf_glitch_flash:

    alpha 0.0

    linear 0.04 alpha 0.30
    linear 0.06 alpha 0.0

    pause 0.08

    linear 0.04 alpha 0.20
    linear 0.08 alpha 0.0


transform uwf_red_pulse:

    alpha 0.0

    linear 0.4 alpha 0.22
    linear 0.8 alpha 0.0


transform uwf_dark_flicker:

    alpha 0.0

    linear 0.12 alpha 0.75
    linear 0.12 alpha 0.0

    pause 0.15

    linear 0.12 alpha 0.45
    linear 0.18 alpha 0.0


transform uwf_horror_shake:

    xoffset 0
    yoffset 0

    linear 0.04 xoffset -12 yoffset 5
    linear 0.04 xoffset 10 yoffset -5
    linear 0.04 xoffset -8 yoffset 3
    linear 0.04 xoffset 6 yoffset -3
    linear 0.04 xoffset 0 yoffset 0


# ==========================================
# INSTABILITY MANAGEMENT
# ==========================================

init python:

    def uwf_get_instability():

        return store.world_instability


    def uwf_set_instability(value):

        store.world_instability = uwf_clamp(
            int(value),
            UWF_MIN_INSTABILITY,
            UWF_MAX_INSTABILITY
        )

        return store.world_instability


    def uwf_add_instability(amount):

        return uwf_set_instability(
            store.world_instability + int(amount)
        )


# ==========================================
# CORRUPTION MANAGEMENT
# ==========================================

    def uwf_get_corruption():

        return store.corruption_level


    def uwf_set_corruption(value):

        store.corruption_level = uwf_clamp(
            int(value),
            0,
            100
        )

        return store.corruption_level


    def uwf_add_corruption(amount):

        return uwf_set_corruption(
            store.corruption_level + int(amount)
        )


# ==========================================
# PROTAGONIST AWARENESS
# ==========================================

    def uwf_get_awareness():

        return store.protagonist_awareness


    def uwf_set_awareness(value):

        store.protagonist_awareness = uwf_clamp(
            int(value),
            0,
            100
        )

        return store.protagonist_awareness


    def uwf_add_awareness(amount):

        return uwf_set_awareness(
            store.protagonist_awareness + int(amount)
        )


    def uwf_is_aware(threshold=50):

        return (
            store.protagonist_awareness
            >= threshold
        )


# ==========================================
# HORROR STAGE
# ==========================================

    def uwf_get_horror_stage():

        instability = store.world_instability

        if instability >= 100:

            return "collapse"

        elif instability >= 80:

            return "critical"

        elif instability >= 60:

            return "corrupted"

        elif instability >= 40:

            return "unstable"

        elif instability >= 20:

            return "unsettling"

        return "stable"


    def uwf_is_world_unstable():

        return store.world_instability >= 40


    def uwf_is_world_corrupted():

        return store.corruption_level >= 60


    def uwf_is_world_critical():

        return store.world_instability >= 80


    def uwf_can_collapse():

        return store.world_instability >= 100


# ==========================================
# HORROR EVENT MANAGEMENT
# ==========================================

    def uwf_has_horror_event(event_id):

        return event_id in store.horror_events_seen


    def uwf_trigger_horror_event(
        event_id,
        event_type=None,
        repeatable=False
    ):

        if event_type is None:

            event_type = event_id

        if event_type not in UWF_HORROR_EVENTS:

            raise ValueError(
                "Invalid horror event type: "
                + str(event_type)
            )

        if not repeatable:

            if uwf_has_horror_event(event_id):

                return False

        event = UWF_HORROR_EVENTS[event_type]

        previous_instability = store.world_instability

        previous_corruption = store.corruption_level

        previous_awareness = store.protagonist_awareness

        uwf_add_instability(
            event["instability"]
        )

        uwf_add_corruption(
            event["corruption"]
        )

        uwf_add_awareness(
            event["awareness"]
        )

        if event_id not in store.horror_events_seen:

            store.horror_events_seen.append(
                event_id
            )

        store.horror_event_log.append({

            "event": event_id,

            "type": event_type,

            "chapter": store.current_chapter,

            "day": store.current_day,

            "scene": store.current_scene,

            "loop": store.current_loop,

            "instability_before": previous_instability,

            "instability_after": store.world_instability,

            "corruption_before": previous_corruption,

            "corruption_after": store.corruption_level,

            "awareness_before": previous_awareness,

            "awareness_after": store.protagonist_awareness
        })

        uwf_set_flag(
            "horror_" + event_id,
            True
        )

        return True


# ==========================================
# CORRUPTED BACKGROUNDS
# ==========================================

    def uwf_get_background(
        background_id,
        force_corrupted=False
    ):

        should_corrupt = (

            force_corrupted

            or store.corruption_level >= 60
        )

        if should_corrupt:

            return UWF_CORRUPTED_BACKGROUNDS.get(
                background_id,
                background_id
            )

        return background_id


    def uwf_get_background_image(
        background_id,
        force_corrupted=False
    ):

        selected_background = uwf_get_background(
            background_id,
            force_corrupted
        )

        return "bg " + selected_background


# ==========================================
# CORRUPTED CHARACTER EXPRESSIONS
# ==========================================

    def uwf_get_expression(
        character,
        normal_expression="neutral",
        force_corrupted=False
    ):

        uwf_validate_character(character)

        if force_corrupted:

            return "corrupted"

        if store.corruption_level >= 85:

            return "corrupted2"

        if store.corruption_level >= 60:

            return "corrupted"

        return normal_expression


    def uwf_get_character_image(
        character,
        normal_expression="neutral",
        force_corrupted=False
    ):

        expression = uwf_get_expression(
            character,
            normal_expression,
            force_corrupted
        )

        return character + " " + expression


# ==========================================
# HORROR MUSIC
# ==========================================

    def uwf_get_horror_music():

        stage = uwf_get_horror_stage()

        tracks = {

            "stable": "school_days",

            "unsettling": "unease",

            "unstable": "dread",

            "corrupted": "corrupted_theme",

            "critical": "simulation",

            "collapse": "world_collapse"
        }

        return tracks[stage]


    def uwf_play_horror_music(
        fadeout=1.0,
        fadein=1.0
    ):

        track = uwf_get_horror_music()

        filename = (
            "audio/music/"
            + track
            + ".mp3"
        )

        if renpy.music.get_playing(
            channel="music"
        ) == filename:

            return False

        renpy.music.play(

            filename,

            channel="music",

            loop=True,

            fadeout=fadeout,

            fadein=fadein
        )

        store.current_horror_music = track

        return True


# ==========================================
# HORROR SOUND EFFECTS
# ==========================================

    def uwf_play_horror_sound(effect):

        available_effects = (

            "glitch",

            "heartbeat",

            "whisper",

            "static",

            "error",

            "memory_flash",

            "reality_shatter"
        )

        if effect not in available_effects:

            raise ValueError(
                "Invalid horror sound: "
                + str(effect)
            )

        renpy.sound.play(

            "audio/sfx/"
            + effect
            + ".mp3"
        )


# ==========================================
# PERSISTENT HORROR DISCOVERY
# ==========================================

    def uwf_mark_horror_discovered():

        if persistent.uwf_horror_discovered:

            return False

        persistent.uwf_horror_discovered = True

        renpy.save_persistent()

        return True


# ==========================================
# WORLD COLLAPSE
# ==========================================

    def uwf_begin_collapse(force=False):

        if store.world_collapsing:

            return False

        if not force:

            if not uwf_can_collapse():

                return False

        uwf_set_instability(100)

        uwf_set_corruption(100)

        uwf_set_phase("collapse")

        store.world_collapsing = True

        uwf_set_flag(
            "world_collapsing",
            True
        )

        uwf_mark_horror_discovered()

        return True


    def uwf_stabilise_world(
        instability=0,
        corruption=0
    ):

        uwf_set_instability(instability)

        uwf_set_corruption(corruption)

        store.world_collapsing = False

        uwf_set_flag(
            "world_collapsing",
            False
        )


# ==========================================
# HORROR RESET
# ==========================================

    def uwf_reset_horror(
        preserve_awareness=True
    ):

        for event_id in store.horror_events_seen:

            uwf_set_flag(
                "horror_" + event_id,
                False
            )

        store.world_instability = 0

        store.corruption_level = 0

        store.world_collapsing = False

        store.horror_events_seen = []

        store.horror_event_log = []

        store.current_horror_music = None

        if not preserve_awareness:

            store.protagonist_awareness = 0

        uwf_set_flag(
            "world_collapsing",
            False
        )


# ==========================================
# DEVELOPMENT AND DEBUGGING
# ==========================================

    def uwf_horror_summary():

        return {

            "stage": uwf_get_horror_stage(),

            "instability": store.world_instability,

            "corruption": store.corruption_level,

            "awareness": store.protagonist_awareness,

            "story_phase": store.story_phase,

            "events_seen": list(
                store.horror_events_seen
            ),

            "event_count": len(
                store.horror_event_log
            ),

            "world_collapsing": store.world_collapsing,

            "horror_discovered": (
                persistent.uwf_horror_discovered
            ),

            "recommended_music": (
                uwf_get_horror_music()
            )
        }


# ==========================================
# VISUAL HORROR EFFECT LABELS
# ==========================================

label uwf_effect_glitch:

    if horror_effects_enabled and persistent.uwf_horror_effects and persistent.uwf_flashing_effects:

        show uwf_static_overlay at uwf_glitch_flash onlayer overlay

        $ renpy.pause(0.4, hard=True)

        hide uwf_static_overlay onlayer overlay

    return


label uwf_effect_dark_flicker:

    if horror_effects_enabled and persistent.uwf_horror_effects and persistent.uwf_flashing_effects:

        show uwf_dark_overlay at uwf_dark_flicker onlayer overlay

        $ renpy.pause(0.8, hard=True)

        hide uwf_dark_overlay onlayer overlay

    return


label uwf_effect_red_pulse:

    if horror_effects_enabled and persistent.uwf_horror_effects and persistent.uwf_flashing_effects:

        show uwf_red_overlay at uwf_red_pulse onlayer overlay

        $ renpy.pause(1.2, hard=True)

        hide uwf_red_overlay onlayer overlay

    return


label uwf_effect_memory_flash:

    play sound memory_flash

    if horror_effects_enabled and persistent.uwf_horror_effects and persistent.uwf_flashing_effects:

        show uwf_static_overlay at uwf_glitch_flash onlayer overlay

        $ renpy.pause(0.4, hard=True)

        hide uwf_static_overlay onlayer overlay

    return


label uwf_effect_reality_break:

    play sound reality_shatter

    if horror_effects_enabled and persistent.uwf_horror_effects:

        call uwf_effect_dark_flicker from _call_uwf_effect_dark_flicker

        call uwf_effect_glitch from _call_uwf_effect_glitch

        call uwf_effect_red_pulse from _call_uwf_effect_red_pulse

    return
