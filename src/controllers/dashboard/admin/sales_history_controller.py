class SalesHistoryController:
    def __init__(self, view):
        self.view = view
        
        self.load_combobox()
    
    def load_combobox(self):
        combo = self.view.filter_fields["type"]
        combo.addItem("Todo")
        combo.addItem("Membresías")
        combo.addItem("Productos")