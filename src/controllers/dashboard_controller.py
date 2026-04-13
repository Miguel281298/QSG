from views.pages.dashboard_view import Dashboard

from views.pages.sales import Sales
from views.pages.members import Members
from views.pages.products import Products
from views.pages.admin import Admin

class DashboardController:
    def __init__(self, app_controller, user):
        self.app_controller = app_controller
        self.user = user
        self.view = Dashboard(user["role"])
        
        self.page_sales = Sales()
        self.page_members = Members()
        self.page_products = Products()
        self.page_admin = Admin() if user["role"] == "Admin" else None
        
        self.view.add_page(self.page_sales)
        self.view.add_page(self.page_members)
        self.view.add_page(self.page_products)
        
        if self.page_admin:
            self.view.add_page(self.page_admin)
        
        self.setup_connections()
        
        self.view.set_default_page(self.page_sales, self.view.btn_sales)
        
        self.app_controller.switch_window(self.view) 

    def setup_connections(self):
        nav_map = {
            self.view.btn_sales: self.page_sales,
            self.view.btn_members: self.page_members,
            self.view.btn_products: self.page_products,
        }

        if self.view.btn_admin:
            nav_map[self.view.btn_admin] = self.page_admin

        for btn, page in nav_map.items():
            btn.clicked.connect(lambda checked, p=page: self.view.stack.setCurrentWidget(p))

        self.view.btn_modes.clicked.connect(self.toggle_theme)
        self.view.btn_logout.clicked.connect(self.handle_logout)
        
    def toggle_theme(self):
        self.view.set_dark_mode(not self.view.dark_mode)

    def handle_logout(self):
        if self.view.ask_logout_confirmation():
            self.app_controller.logout()