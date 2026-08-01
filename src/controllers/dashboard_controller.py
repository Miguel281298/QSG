from views.pages.dashboard_view import Dashboard

from views.pages.sales_view import Sales
from views.pages.members_view import Members
from views.pages.products_view import Products
from views.pages.admin_view import Admin

from controllers.dashboard.sales_controller import SalesController
from controllers.dashboard.members_controller import MembersController
from controllers.dashboard.products_controller import ProductsController
from controllers.dashboard.admin_controller import AdminController

class DashboardController:
    def __init__(self, app_controller, user):
        self.app_controller = app_controller
        self.user = user
        self.view = Dashboard(user.role)
        
        self.pages = {}  
        self.page_classes = {
            "sales": Sales,
            "members": Members,
            "products": Products,
            "admin": Admin
        }
        
        self.controllers = {}
        self.page_controllers = {
            "sales": SalesController,
            "members": MembersController,
            "products": ProductsController,
            "admin": AdminController
        }

        self.allowed_pages = {"sales", "members", "products"}

        if self.user.role == "admin":
            self.allowed_pages.add("admin")
        
        self.setup_connections()
        
        self.load_page("sales")
        self.view.set_default_page(self.pages["sales"], self.view.btn_sales) 
        
        self.app_controller.switch_window(self.view)
        
    def load_page(self, page_name):
        # Validate access
        if page_name not in self.allowed_pages:
            return

        # If it already exists, just show it
        if page_name in self.pages:
            if page_name == "members" and "sales" in self.controllers:
                self.controllers["members"].on_sale_cb = self.controllers["sales"].refresh_sales_display
            if page_name == "sales" and "members" in self.controllers:
                self.controllers["sales"].on_membership_renewal = self.controllers["members"].load_members
            self.view.set_page(self.pages[page_name])
            return

        # Get page class
        view = self.page_classes[page_name]()
        controller_class = self.page_controllers.get(page_name)
        controller = None
        
        if controller_class:
            if page_name == "sales":
                members_cb = self.controllers["members"].load_members if "members" in self.controllers else None
                products_cb = self.controllers["products"].load_products if "products" in self.controllers else None
                controller = controller_class(view, on_stock_change=products_cb, on_membership_renewal=members_cb, on_sale_history=self.sales_history_cb)
            elif page_name == "members":
                sales_cb = self.controllers["sales"].refresh_sales_display if "sales" in self.controllers else None
                controller = controller_class(view, on_sale_cb=sales_cb, on_sale_history=self.sales_history_cb)
            elif page_name == "products":
                products_cb = self.controllers["sales"].reload_products if "sales" in self.controllers else None
                membership_cb = self.controllers["sales"].search_member if "sales" in self.controllers else None
                service_cb = self.controllers["members"].load_services if "members" in self.controllers else None
                members_cb = self.controllers["members"].load_members if "members" in self.controllers else None
                controller = controller_class(view, on_product_cb=products_cb, on_service_cb=service_cb, on_membership_cb=membership_cb, on_member_cb=members_cb)
            elif page_name == "admin":
                controller = controller_class(self.app_controller, view)
            else:
                controller = controller_class(view)
                
        if controller:
            self.controllers[page_name] = controller

        # Save in cache
        self.pages[page_name] = view
        self.view.add_page(view)
        self.view.set_page(view)

    def setup_connections(self):
        self.view.btn_sales.clicked.connect(lambda checked=True: self.load_page("sales"))
        self.view.btn_members.clicked.connect(lambda checked=True: self.load_page("members"))
        self.view.btn_products.clicked.connect(lambda checked=True: self.load_page("products"))

        if self.view.btn_admin:
            self.view.btn_admin.clicked.connect(lambda checked=False: self.load_page("admin"))
            
        self.view.btn_modes.clicked.connect(self.toggle_theme)
        self.view.btn_logout.clicked.connect(self.handle_logout)
        
    def toggle_theme(self):
        self.view.set_dark_mode(not self.view.dark_mode)

    def handle_logout(self):
        if self.view.ask_logout_confirmation():
            self.app_controller.logout()
    
    def sales_history_cb(self):
        admin_ctrl = self.controllers.get("admin")
        if admin_ctrl and hasattr(admin_ctrl, "sales_history_controller"):
            admin_ctrl.sales_history_controller.filter_sales()