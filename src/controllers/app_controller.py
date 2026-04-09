from controllers.login_controller import LoginController
from controllers.dashboard_controller import DashboardController

class AppController:
    def __init__(self):
        self.current_user = None
        self.current_window = None

    def show_login(self):
        if self.current_window:
            self.current_window.close()
            
        self.login_controller = LoginController(self)
        self.login_controller.show()
        self.current_window = self.login_controller.view

    def login_success(self, user):
        self.current_user = user
        self.dashboard_controller = DashboardController(self, user)
        self.switch_window(self.dashboard_controller.view)

    def logout(self):
        self.current_user = None
        self.show_login()

    def switch_window(self, new_window):
        if self.current_window:
            self.current_window.close()

        self.current_window = new_window
        self.current_window.showMaximized()