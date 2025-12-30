from view.admin_panel.window import *


class Page:
    def __init__(self, window, controller):
        self.parent = window

        self.main_window = window.main_window

        self.controller = controller

        self.option_dictionary = {}
        self.option = tkinter.IntVar(value=OPTION_DEFAULT_VALUE)

        self.show_page()

    def __str__(self):
        return PAGE_STR

    def __del__(self):
        self.hide_page()

    def set_controller(self, controller):
        self.controller = controller

    def show_page(self):
        self.show_left_panel()
        self.show_main_panel()

    def show_left_panel(self):
        pass

    def show_main_panel(self):
        pass

    def hide_page(self):
        # Усі віджети після індексу 0 є сторінковими віджетами.
        for widget in self.main_window.winfo_children()[1:]:
            widget.destroy()

    def show_groups_in_left_panel(self):
        pass

    def enable_options(self):
        for option in self.option_dictionary.values():
            if option[STATE] == DISABLED:
                option[STATE] = NORMAL

    def disable_option(self, num):
        self.option_dictionary[num].configure(state=DISABLED)

    def get_option(self):
        return self.option.get()
