# Timeline progression menu. Uses retained progress only, never an old save.
init python:
    def uwf_timeline_memory_ids():
        return tuple(mid for mid in UWF_TRUTH_REQUIREMENTS if mid not in ("yuna_name", "yuna_memory", "simulation_origin", "first_loop")) + ("missing_person", "impossible_date")

    def uwf_timeline_ready():
        return all(girl in persistent.uwf_completed_routes for girl in UWF_CHARACTERS) and all(mid in persistent.uwf_retained_memories for mid in uwf_timeline_memory_ids())

screen uwf_timeline_menu():
    tag menu
    add gui.main_menu_background
    add Solid("#180f20ed")
    key "game_menu" action ShowMenu("main_menu")

    $ completed = sum(girl in persistent.uwf_completed_routes for girl in UWF_CHARACTERS)
    $ required = uwf_timeline_memory_ids()
    $ collected = sum(mid in persistent.uwf_retained_memories for mid in required)
    $ ready = uwf_timeline_ready()
    $ required_count = len(required)
    $ accents = {"hana": "#e8a6b4", "reina": "#b4c9ed", "aiko": "#f0a5ce", "miyu": "#c4acec"}
    $ titles = {"hana": "A Promise Forgotten", "reina": "Beyond the Truth", "aiko": "One Last Smile", "miyu": "Until We Dream Again"}

    vbox:
        xalign 0.5
        yalign 0.5
        xsize 1100
        spacing 12

        text "Your Timelines" size 56 color "#ffd5e5" xalign 0.5
        text "Every memory brings you closer to the truth." size 25 color "#d9c3dc" xalign 0.5

        for girl in UWF_CHARACTERS:
            $ finished = girl in persistent.uwf_completed_routes
            $ accent = accents.get(girl, "#d9c3dc")
            frame:
                background Solid("#59405f")
                padding (2, 2)
                xfill True
                frame:
                    background Solid("#302035")
                    padding (0, 0)
                    xfill True
                    fixed:
                        xfill True
                        ysize 82
                        add Solid(accent) xsize 5 ysize 82
                        vbox:
                            xpos 24
                            yalign 0.5
                            spacing 2
                            text UWF_CHARACTER_NAMES[girl] size 29 color accent
                            if finished:
                                text titles.get(girl, "Completed ending") size 21 color "#e5d5e8"
                            else:
                                text "Undiscovered ending" size 21 color "#b9a5be"
                        if finished:
                            text "Completed" size 25 color "#b5d9cf" xalign 0.97 yalign 0.5
                        else:
                            text "Unexplored" size 25 color "#d1b9d2" xalign 0.97 yalign 0.5

        fixed:
            xfill True
            ysize 54
            text "Character endings" size 24 color "#e5d5e8" xpos 0 ypos 0
            text "[completed] / 4" size 24 color "#ffd5e5" xalign 1.0 ypos 0
            add Solid("#49354e") xsize 1100 ysize 9 ypos 38
            if completed > 0:
                add Solid("#d4a1c9") xsize int(1100 * min(completed / 4.0, 1.0)) ysize 9 ypos 38

        fixed:
            xfill True
            ysize 54
            text "Required memories" size 24 color "#e5d5e8" xpos 0 ypos 0
            text "[collected] / [required_count]" size 24 color "#ffd5e5" xalign 1.0 ypos 0
            add Solid("#49354e") xsize 1100 ysize 9 ypos 38
            if collected > 0 and required_count > 0:
                add Solid("#c4acec") xsize int(1100 * min(collected / float(required_count), 1.0)) ysize 9 ypos 38

        if ready:
            text "The final timeline is available." size 22 color "#b5d9cf" xalign 0.5
        else:
            text "Complete all four character endings and collect the required memories." size 22 color "#d9c3dc" xalign 0.5

        hbox:
            xalign 0.5
            spacing 14
            textbutton "Continue Next Timeline":
                style "uwf_timeline_button"
                action Start("uwf_start_shortcut")
                sensitive (completed > 0)
            textbutton "Replay From Beginning":
                style "uwf_timeline_button"
                action Start("uwf_start_full")

        hbox:
            xalign 0.5
            spacing 14
            textbutton "Remember":
                style "uwf_timeline_remember_button"
                action Start("uwf_start_final")
                sensitive ready
            textbutton "Back":
                style "uwf_timeline_button"
                action ShowMenu("main_menu")

style uwf_timeline_button is button:
    xsize 450
    ysize 58
    idle_background Solid("#49304d")
    hover_background Solid("#744761")
    insensitive_background Solid("#302735")
    padding (12, 8)

style uwf_timeline_button_text is button_text:
    size 25
    xalign 0.5
    yalign 0.5
    idle_color "#fff0f6"
    hover_color "#ffffff"
    insensitive_color "#9b8b9f"

style uwf_timeline_remember_button is uwf_timeline_button:
    idle_background Solid("#754565")
    hover_background Solid("#a26488")

style uwf_timeline_remember_button_text is uwf_timeline_button_text:
    idle_color "#ffe0ef"
