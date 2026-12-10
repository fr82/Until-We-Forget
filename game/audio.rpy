
# ==========================================
# UNTIL WE FORGET
# Audio Definitions and Channel Management
# ==========================================


# ==========================================
# AUDIO CHANNELS
# ==========================================

init python:

    renpy.music.register_channel(
        "ambience",
        mixer="ambience",
        loop=True,
        tight=True
    )

    renpy.music.register_channel(
        "interface",
        mixer="sfx",
        loop=False
    )

    renpy.music.register_channel(
        "dialogue",
        mixer="sfx",
        loop=False
    )


# ==========================================
# MUSIC - EVERYDAY LIFE
# ==========================================

define audio.main_theme = "audio/music/main_theme.mp3"
define audio.school_days = "audio/music/school_days.mp3"
define audio.clubroom = "audio/music/clubroom.mp3"
define audio.morning = "audio/music/morning.mp3"
define audio.sunset = "audio/music/sunset.mp3"
define audio.night = "audio/music/night.mp3"
define audio.comedy = "audio/music/comedy.mp3"


# ==========================================
# MUSIC - CHARACTER THEMES
# ==========================================

define audio.hana_theme = "audio/music/hana_theme.mp3"
define audio.reina_theme = "audio/music/reina_theme.mp3"
define audio.aiko_theme = "audio/music/aiko_theme.mp3"
define audio.miyu_theme = "audio/music/miyu_theme.mp3"
define audio.yuna_theme = "audio/music/yuna_theme.mp3"


# ==========================================
# MUSIC - ROMANCE AND EMOTIONS
# ==========================================

define audio.romance = "audio/music/romance.mp3"
define audio.confession = "audio/music/confession.mp3"
define audio.sadness = "audio/music/sadness.mp3"
define audio.loneliness = "audio/music/loneliness.mp3"
define audio.farewell = "audio/music/farewell.mp3"


# ==========================================
# MUSIC - PSYCHOLOGICAL HORROR
# ==========================================

define audio.unease = "audio/music/unease.mp3"
define audio.deja_vu = "audio/music/deja_vu.mp3"
define audio.corrupted_theme = "audio/music/corrupted_theme.mp3"
define audio.dread = "audio/music/dread.mp3"
define audio.simulation = "audio/music/simulation.mp3"
define audio.world_collapse = "audio/music/world_collapse.mp3"


# ==========================================
# MUSIC - ENDINGS
# ==========================================

define audio.final_choice = "audio/music/final_choice.mp3"
define audio.bad_ending = "audio/music/bad_ending.mp3"
define audio.graduation = "audio/music/graduation.mp3"
define audio.true_ending = "audio/music/true_ending.mp3"
define audio.credits = "audio/music/credits.mp3"


# ==========================================
# SOUND EFFECTS - ENVIRONMENT
# ==========================================

define audio.school_bell = "audio/sfx/school_bell.mp3"
define audio.footsteps = "audio/sfx/footsteps.mp3"
define audio.door_open = "audio/sfx/door_open.mp3"
define audio.door_close = "audio/sfx/door_close.mp3"
define audio.page_turn = "audio/sfx/page_turn.mp3"
define audio.camera_shutter = "audio/sfx/camera_shutter.mp3"
define audio.phone_notification = "audio/sfx/phone_notification.mp3"


# ==========================================
# SOUND EFFECTS - PSYCHOLOGICAL HORROR
# ==========================================

define audio.heartbeat = "audio/sfx/heartbeat.mp3"
define audio.clock_tick = "audio/sfx/clock_tick.mp3"
define audio.glitch = "audio/sfx/glitch.mp3"
define audio.static = "audio/sfx/static.mp3"
define audio.whisper = "audio/sfx/whisper.mp3"
define audio.memory_flash = "audio/sfx/memory_flash.mp3"
define audio.reality_shatter = "audio/sfx/reality_shatter.mp3"
define audio.error = "audio/sfx/error.mp3"


# ==========================================
# SOUND EFFECTS - USER INTERFACE
# ==========================================

define audio.menu_hover = "audio/sfx/menu_hover.mp3"
define audio.menu_click = "audio/sfx/menu_click.mp3"
define audio.text_blip = "audio/sfx/text_blip.mp3"


# ==========================================
# ENVIRONMENTAL AMBIENCE
# ==========================================

define audio.school_ambience = "audio/ambience/school_ambience.mp3"
define audio.rain_ambience = "audio/ambience/rain_ambience.mp3"
define audio.wind_ambience = "audio/ambience/wind_ambience.mp3"
define audio.night_ambience = "audio/ambience/night_ambience.mp3"
define audio.city_ambience = "audio/ambience/city_ambience.mp3"
define audio.room_tone = "audio/ambience/room_tone.mp3"


# ==========================================
# DEFAULT AUDIO VOLUMES
# ==========================================

default preferences.volume.music = 0.65
default preferences.volume.sfx = 0.75
default preferences.volume.ambience = 0.35


# ==========================================
# MAIN MENU MUSIC
# ==========================================

define config.main_menu_music = audio.main_theme
