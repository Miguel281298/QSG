from views.pages.dashboard_view import Dashboard

class DashboardController:
    def __init__(self, app_controller, user):
        self.app = app_controller
        self.user = user
        self.view = Dashboard(user["role"])

        self.view.btn_logout.clicked.connect(self.logout)

    def logout(self):
        self.app.logout()