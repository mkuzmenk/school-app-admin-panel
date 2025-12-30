import tkinter

from controller.constants import *
from view.authorization_window.authorization_window import AuthorizationWindow
from view.admin_panel.admin.admin_mode import AdminMode

class Controller:
    def __init__(self, model, view):
        self.model = model
        self.view = view

    def login_user(self):
        login = self.view.get_login()
        password = self.view.get_password()

        user = self.model.get_user(login)

        if user:
            if user.password != password:
                self.view.show_message(CODE_WRONG_PASSWORD)

            else:
                self.model.change_last_login(user)

                user_id = user.user_id

                self.open_admin_window(user_id)



        else:
            self.view.show_message(CODE_LOGIN_NOT_FOUND)

    def open_authorization_window(self):
        self.view.close()

        self.view = AuthorizationWindow()
        self.view.set_controller(self)

    def open_admin_window(self, admin_id):
        self.view.close()

        self.view = AdminMode(admin_id)
        self.view.set_controller(self)

    def add_user_to_database(self):
        user_role = self.view.active_page.get_user_role()

        data = self.view.active_page.get_user_registration_data()

        labels = REGISTRATION_LABELS[user_role]

        result = None

        if data:
            # data - словник.
            group_id = self.get_group_by_name(data[labels[LABEL_GROUP_POS]])
            if group_id:
                ipn = data[labels[LABEL_TAX_POS]]
                name = data[labels[LABEL_FIRST_NAME_POS]]
                last_name = data[labels[LABEL_LAST_NAME_POS]]
                surname = data[labels[LABEL_SURNAME_POS]]
                birthdate = data[labels[LABEL_BIRTHDATE]]
                email = data[labels[LABEL_EMAIL_POS]]
                login = data[labels[LABEL_LOGIN_POS]]
                phone = data[labels[LABEL_PHONE_NUMBER_POS]]
                sex = data[labels[LABEL_SEX_POS]]
                password = data[labels[LABEL_PASSWORD_POS]]

                result = self.model.add_user(ipn, login, name, last_name, surname, birthdate, email, password, phone,
                                             sex, user_role + 2, group_id)

            if result:
                # Якщо user_role = 0 - виводиться повідомлення з кодом 4, якщо user_role = 1 - код 5
                self.view.show_message(user_role + 4)
            else:
                self.view.show_message(CODE_INVALID_DATA)

    def show_users(self):
        data = self.view.active_page.get_user_data()
        result_data = tuple()

        if data:
            result_data = self.model.get_users(
                data[SEARCH_LABELS[SEARCH_FIRST_NAME_POS]],
                data[SEARCH_LABELS[SEARCH_LAST_NAME_POS]]
            )

        if not result_data:
            self.view.show_message(CODE_USERS_NOT_FOUND)
        else:
            self.view.active_page.show_found_students(result_data)

    def show_schedule(self):
        num_class = self.view.active_page.get_class_number()

        self.view.active_page.enable_options()
        self.view.active_page.disable_option(num_class)

        week = self.model.get_schedule(num_class)

        self.view.active_page.show_main_panel(week)

    def show_students(self):
        num_class = self.view.active_page.get_class_number()

        self.view.active_page.enable_options()
        self.view.active_page.disable_option(num_class)

        student_list = self.model.get_students_for_schedule(num_class)
        teacher = self.model.get_class_teacher(num_class)

        self.view.active_page.show_main_panel(student_list, teacher)

    def get_teachers(self):
        teachers = self.model.get_teachers()
        return teachers

    def change_class_teacher(self, new_teacher_id):

        num_class = self.view.active_page.get_class_number()

        self.model.change_group_teacher(new_teacher_id, num_class)
        self.view.active_page.close_change_teacher_window()
        self.show_students()

    def get_groups(self):
        groups = self.model.get_groups()
        return groups

    def get_group_by_name(self, group_name):
        group = self.model.get_group_by_name(group_name)
        return group

    def change_student(self, email, group):
        self.model.change_student(email, group)
        self.view.active_page.close_change_student_window()
        self.show_students()
