from views.pages.admin.users_view import Users
from views.pages.admin.sales_history_view import SalesHistory
from views.pages.admin.expenses_view import Expenses

from controllers.dashboard.admin.users_controller import UsersController
from controllers.dashboard.admin.sales_history_controller import SalesHistoryController
from controllers.dashboard.admin.expenses_controller import ExpensesController

class AdminController:
    def __init__(self, app_controller, view):
        self.app_controller = app_controller
        self.view = view
        
        self.pages = {}  
        self.page_classes = {
            "users": Users,
            "sales": SalesHistory,
            "expenses": Expenses
        }
        
        self.controllers = {}
        self.page_controllers = {
            "users": UsersController,
            "sales": SalesHistoryController,
            "expenses": ExpensesController
        }

        self.allowed_pages = {"users", "sales", "expenses"}
        
        self.setup_connections()
        
        self.load_page("users")
        self.view.set_default_page(self.pages["users"], self.view.btn_users) 
        
    def load_page(self, page_name):
        # Validate access
        if page_name not in self.allowed_pages:
            return

        # If it already exists, just show it
        if page_name in self.pages:
            self.view.set_page(self.pages[page_name])
            return

        # Get page class
        view = self.page_classes[page_name]()
                
        controller_class = self.page_controllers.get(page_name)
        controller = controller_class(view)
        self.controllers[page_name] = controller
        
        if page_name == "sales":
            self.sales_history_controller = controller
        
        # Save in cache
        self.pages[page_name] = view
        self.view.add_page(view)
        self.view.set_page(view)

    def setup_connections(self):
        self.view.btn_users.clicked.connect(lambda checked=True: self.load_page("users"))
        self.view.btn_history.clicked.connect(lambda checked=True: self.load_page("sales"))
        self.view.btn_expenses.clicked.connect(lambda checked=True: self.load_page("expenses"))