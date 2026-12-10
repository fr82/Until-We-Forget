# Until We Forget - automatic save requests.
# Ren'Py manages its rotating autosave slots.
init python:
    config.autosave_on_choice = True

    def uwf_request_checkpoint():
        renpy.force_autosave(take_screenshot=False)
