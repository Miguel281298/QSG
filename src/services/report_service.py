from services.sales_service import SalesService
from services.expenses_service import ExpensesService

class ReportService:
    def build_report_data(sales_data=None, expenses_data=None, date_start=None, date_end=None, type_sale=2,
                          total_memberships=0.0, total_products=0.0, total_expenses=0.0):
        
        if sales_data is None:
            sales_service = SalesService()
            sales_data = sales_service.get_sales([date_start, date_end], type_sale)
            
            total_memberships, total_products = 0.0, 0.0
            
            for s in sales_data:
                if s.type_sale == 1:
                    total_memberships += s.subtotal
                elif s.type_sale == 0:
                    total_products += s.subtotal

        if expenses_data is None:
            expenses_service = ExpensesService()
            expenses_data = expenses_service.get_expenses(date_start, date_end)
            total_expenses = sum(e.total for e in expenses_data)

        return {
            'sales': sales_data,
            'expenses': expenses_data,
            'totals': {
                'memberships': total_memberships,
                'products': total_products,
                'total_sales': total_memberships + total_products,
                'expenses': total_expenses
            }
        }