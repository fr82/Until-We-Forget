# Until We Forget - CG Gallery

define UWF_GALLERY_CATEGORIES = ("All", "Hana", "Reina", "Aiko", "Miyu", "Other")
define UWF_GALLERY_IDS = (
    'aiko_confession',
    'aiko_courtyard',
    'aiko_date',
    'aiko_disappearing',
    'final_choice',
    'graduation',
    'group_photo',
    'group_photo_corrupted',
    'hana_confession',
    'hana_farewell',
    'hana_rooftop',
    'hana_walk_home',
    'miyu_clubroom',
    'miyu_confession',
    'miyu_revelation',
    'miyu_sunset',
    'reina_confession',
    'reina_discovery',
    'reina_library',
    'reina_research',
    'simulation_reveal',
    'true_ending',
    'world_collapse',
    'yuna_memory',
)

init python:
    def uwf_gallery_path(cg_id):
        if cg_id not in UWF_GALLERY_IDS:
            raise ValueError("Unknown CG: " + str(cg_id))
        return "images/backgrounds/cg_" + cg_id + ".png"

    def uwf_gallery_items(category="All"):
        if category == "All":
            return list(UWF_GALLERY_IDS)
        if category == "Other":
            return [i for i in UWF_GALLERY_IDS if i.split("_")[0] not in UWF_CHARACTERS]
        return [i for i in UWF_GALLERY_IDS if i.startswith(category.lower() + "_")]

    def uwf_gallery_count():
        return sum(1 for i in UWF_GALLERY_IDS if uwf_is_cg_unlocked(i))

    def uwf_gallery_completion():
        return int(100 * uwf_gallery_count() / len(UWF_GALLERY_IDS))

    def uwf_gallery_title(cg_id):
        return cg_id.replace("_", " ").title()

screen uwf_gallery():
    tag menu
    default category = "All"
    default selected_cg = None
    default collection = "Illustrations"

    add Transform("images/backgrounds/game_menu.png", xysize=(1920, 1080))
    add Solid("#211420ed")

    if selected_cg is None:
        text "Memories" xpos 100 ypos 45 size 60 color "#fff4f7"
        hbox:
            xpos 100
            ypos 130
            spacing 18
            for tab in ("Illustrations", "Endings"):
                textbutton tab:
                    style "uwf_gallery_button"
                    text_style "uwf_gallery_button_text"
                    action SetScreenVariable("collection", tab)
                    selected collection == tab

        if collection == "Illustrations":
            $ collected = uwf_gallery_count()
            $ total = len(UWF_GALLERY_IDS)
        else:
            $ collected = len(uwf_get_unlocked_endings())
            $ total = len(UWF_ENDING_DATABASE)

        text "[collected] / [total] collected" xpos 100 ypos 205 size 28 color "#e8bfd5"
        fixed:
            xpos 100
            ypos 247
            xysize (1720, 8)
            add Solid("#49374e")
            if collected:
                add Solid("#d4a1c9") xysize (int(1720 * collected / total), 8)

        if collection == "Illustrations":
            hbox:
                xpos 100
                ypos 278
                spacing 16
                for item in UWF_GALLERY_CATEGORIES:
                    textbutton item:
                        style "uwf_gallery_button"
                        text_style "uwf_gallery_button_text"
                        action SetScreenVariable("category", item)
                        selected category == item

            viewport:
                xpos 100
                ypos 350
                xysize (1740, 600)
                mousewheel True
                draggable True
                scrollbars "vertical"
                vbox:
                    spacing 18
                    for start in range(0, len(uwf_gallery_items(category)), 4):
                        hbox:
                            spacing 20
                            for cg_id in uwf_gallery_items(category)[start:start+4]:
                                $ unlocked = uwf_is_cg_unlocked(cg_id)
                                vbox:
                                    xsize 400
                                    spacing 6
                                    button:
                                        xysize (400, 225)
                                        padding (4, 4)
                                        background Solid("#654a68")
                                        hover_background Solid("#d4a1c9")
                                        sensitive unlocked
                                        if unlocked:
                                            add Transform(uwf_gallery_path(cg_id), xysize=(392, 217), fit="contain") align (0.5, 0.5)
                                            action SetScreenVariable("selected_cg", cg_id)
                                        else:
                                            add Solid("#392638")
                                            text "?" size 60 color "#b89aaf" align (0.5, 0.5)
                                            action NullAction()
                                    text (uwf_gallery_title(cg_id) if unlocked else "Undiscovered"):
                                        size 24
                                        color ("#fff4f7" if unlocked else "#b89aaf")
                                        xalign 0.5
        else:
            viewport:
                xpos 100
                ypos 285
                xysize (1740, 665)
                mousewheel True
                draggable True
                scrollbars "vertical"
                vbox:
                    spacing 18
                    for start in range(0, len(UWF_ENDING_DATABASE), 3):
                        hbox:
                            spacing 20
                            for ending_id in list(UWF_ENDING_DATABASE)[start:start+3]:
                                $ unlocked = uwf_is_ending_unlocked(ending_id)
                                $ ending = UWF_ENDING_DATABASE[ending_id]
                                $ accent = "#e8c58d" if unlocked and ending_id == "true_ending" else "#b89aaf"
                                frame:
                                    xysize (550, 190)
                                    padding (20, 16)
                                    background Solid("#392638")
                                    vbox:
                                        spacing 12
                                        text ("Ending %02d" % (list(UWF_ENDING_DATABASE).index(ending_id) + 1)) size 24 color accent
                                        text (ending["title"] if unlocked else "Undiscovered ending") size 32 color "#fff4f7"
                                        text ("Completed" if unlocked else "Locked") size 24 color ("#b5d9cf" if unlocked else "#b89aaf")
                                        if unlocked and uwf_is_cg_unlocked(ending["cg"]):
                                            textbutton "View illustration":
                                                style "uwf_gallery_button"
                                                text_style "uwf_gallery_button_text"
                                                action SetScreenVariable("selected_cg", ending["cg"])

        textbutton "Return":
            xpos 100
            ypos 990
            style "uwf_gallery_button"
            text_style "uwf_gallery_button_text"
            action Return()
        key "game_menu" action Return()
    else:
        add Solid("#000000")
        add Transform(uwf_gallery_path(selected_cg), xysize=(1920, 1080), fit="contain") align (0.5, 0.5)
        textbutton "Back to gallery":
            xpos 30
            ypos 30
            style "uwf_gallery_button"
            text_style "uwf_gallery_button_text"
            action SetScreenVariable("selected_cg", None)
        key "game_menu" action SetScreenVariable("selected_cg", None)

style uwf_gallery_button is button:
    background Solid("#382438")
    hover_background Solid("#814361")
    selected_background Solid("#814361")
    padding (24, 10)
    activate_sound "audio/sfx/menu_click.mp3"

style uwf_gallery_button_text is button_text:
    color "#fff4f7"
    hover_color "#ffffff"
    selected_color "#ffffff"
    size 28
