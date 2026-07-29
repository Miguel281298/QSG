from PyQt6.QtWidgets import QDialog, QVBoxLayout, QHBoxLayout
from PyQt6.QtCore import Qt
from utils.components import create_label, create_combobox
from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
from datetime import datetime, timedelta
import pandas as pd
import seaborn as sns
import locale

try:
    locale.setlocale(locale.LC_TIME, 'es_ES.UTF-8')
except Exception:
    try:
        locale.setlocale(locale.LC_TIME, 'Spanish_Spain.1252')
    except Exception:
        pass

class GraphDialog(QDialog):
    def __init__(self, parent=None, sales_data=None, expenses_data=None, views=[]):
        super().__init__(parent)
        self.sales_data = sales_data or []
        self.expenses_data = expenses_data or []
        self.setWindowTitle("Análisis Gráfico Financiero")
        
        self.setMinimumSize(700, 550)
        
        layout = QVBoxLayout()
        
        selectors_layout = QHBoxLayout()
        selectors_layout.setAlignment(Qt.AlignmentFlag.AlignHCenter)
        
        self.type_selector = create_combobox("selector")
        self.type_selector.addItems(views)
        self.type_selector.currentIndexChanged.connect(self.update_plot)
        selectors_layout.addWidget(create_label("Ver por:", "form-label", Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter))
        selectors_layout.addWidget(self.type_selector)
        
        self.time_selector = create_combobox("selector")
        self.time_selector.addItems(["Por Día", "Por Semana", "Por Mes"])
        self.time_selector.currentIndexChanged.connect(self.update_plot)
        selectors_layout.addWidget(create_label("Agrupar:", "form-label", Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter))
        selectors_layout.addWidget(self.time_selector)
        
        layout.addLayout(selectors_layout)
        
        self.fig = Figure(figsize=(7, 4), dpi=100)
        self.axes = self.fig.add_subplot(111)
        self.canvas = FigureCanvas(self.fig)
        self.canvas.setSizePolicy(
            self.canvas.sizePolicy().horizontalPolicy(),
            self.canvas.sizePolicy().verticalPolicy()
        )
        layout.addWidget(self.canvas)
        
        self.setLayout(layout)
        self.update_plot()

    def format_date_label(self, date_str):
        try:
            dt = datetime.strptime(date_str, "%Y-%m-%d")
            current_year = datetime.now().year
            if dt.year == current_year:
                return dt.strftime("%d %b").lower()
            else:
                return dt.strftime("%b %Y").lower()
        except ValueError:
            return date_str

    def get_date_key(self, date_str, mode):
        try:
            dt = datetime.strptime(date_str, "%Y-%m-%d")
            if mode == "Por Semana":
                year, week, _ = dt.isocalendar()
                start_of_week = datetime.fromisocalendar(year, week, 1)
                return start_of_week.strftime("%Y-%m-%d")
            elif mode == "Por Mes":
                return dt.strftime("%Y-%m")
        except ValueError:
            pass
        return date_str

    def update_plot(self):
        selected_view = self.type_selector.currentText()
        time_mode = self.time_selector.currentText()
        self.axes.clear()
        
        memberships = {}
        products = {}
        expenses = {}
        
        for sale in self.sales_data:
            date_key = self.get_date_key(sale.date, time_mode)
            if sale.type_sale == 1:
                memberships[date_key] = memberships.get(date_key, 0) + sale.subtotal
            else:
                products[date_key] = products.get(date_key, 0) + sale.subtotal
                
        for expense in self.expenses_data:
            date_key = self.get_date_key(expense.date, time_mode)
            expenses[date_key] = expenses.get(date_key, 0) + expense.total
            
        if selected_view == "Gastos totales":
            all_dates = sorted(list(set(expenses.keys())))
        elif selected_view == "Ventas por categoria":
            all_dates = sorted(list(set(memberships.keys()) | set(products.keys())))
        elif selected_view == "Ventas por categoría y Gastos":
            all_dates = sorted(list(set(memberships.keys()) | set(products.keys()) | set(expenses.keys())))
        elif selected_view == "Ventas totales":
            sales_totals = {d: memberships.get(d, 0) + products.get(d, 0) for d in set(memberships.keys()) | set(products.keys())}
            all_dates = sorted(list(sales_totals.keys()))
        elif selected_view == "Ventas totales y Gastos":
            sales_totals = {d: memberships.get(d, 0) + products.get(d, 0) for d in set(memberships.keys()) | set(products.keys())}
            all_dates = sorted(list(set(sales_totals.keys()) | set(expenses.keys())))
        else:
            all_dates = []

        num_items = len(all_dates)
        calculated_width = max(700, min(num_items * 50, 1400))
        self.resize(calculated_width, 550)
        
        if not all_dates:
            self.axes.set_title("No hay datos para mostrar en este rango", fontsize=12, color="#555555")
            self.canvas.draw()
            return

        labels_map = {}
        for d in all_dates:
            if time_mode == "Por Mes":
                try:
                    dt = datetime.strptime(d + "-01", "%Y-%m-%d")
                    labels_map[d] = dt.strftime("%b %Y").lower()
                except ValueError:
                    labels_map[d] = d
            elif time_mode == "Por Semana":
                try:
                    data_start = datetime.strptime(d, "%Y-%m-%d")
                    data_end = data_start + timedelta(days=6)
                    current_year = datetime.now().year
                    if data_start.month == data_end.month:
                        mes_str = data_start.strftime("%b").lower()
                        if data_start.year == current_year:
                            labels_map[d] = f"{mes_str} {data_start.day:02d}-{data_end.day:02d}"
                        else:
                            labels_map[d] = f"{mes_str} {data_start.day:02d}-{data_end.day:02d} ({data_start.year})"
                    else:
                        if data_start.year == current_year:
                            labels_map[d] = f"{data_start.strftime('%b %d').lower()} - {data_end.strftime('%b %d').lower()}"
                        else:
                            labels_map[d] = f"{data_start.strftime('%b %d').lower()} - {data_end.strftime('%b %d, %Y').lower()}"
                except Exception:
                    labels_map[d] = d
            else:
                labels_map[d] = self.format_date_label(d)

        data = []
        palette = []
        title = ""

        if selected_view == "Gastos totales":
            title = "Gastos Totales"
            palette = ["#e74c3c"]
            for d in all_dates:
                lbl = labels_map[d]
                data.append({"Fecha": lbl, "Monto": expenses.get(d, 0), "Categoría": "Gastos Totales"})

        elif selected_view == "Ventas por categoria":
            title = "Distribución de Ingresos (Membresías y Productos)"
            palette = ["#2980b9", "#27ae60"]
            for d in all_dates:
                lbl = labels_map[d]
                data.append({"Fecha": lbl, "Monto": memberships.get(d, 0), "Categoría": "Membresías"})
                data.append({"Fecha": lbl, "Monto": products.get(d, 0), "Categoría": "Productos"})
                
        elif selected_view == "Ventas por categoría y Gastos":
            title = "Ingresos y Egresos (Desglosados)"
            palette = ["#2980b9", "#27ae60", "#e74c3c"]
            for d in all_dates:
                lbl = labels_map[d]
                data.append({"Fecha": lbl, "Monto": memberships.get(d, 0), "Categoría": "Membresías"})
                data.append({"Fecha": lbl, "Monto": products.get(d, 0), "Categoría": "Productos"})
                data.append({"Fecha": lbl, "Monto": expenses.get(d, 0), "Categoría": "Gastos"})
                
        elif selected_view == "Ventas totales":
            title = "Ventas Totales"
            palette = ["#27ae60"]
            for d in all_dates:
                lbl = labels_map[d]
                total_v = memberships.get(d, 0) + products.get(d, 0)
                data.append({"Fecha": lbl, "Monto": total_v, "Categoría": "Ventas Totales"})
                
        elif selected_view == "Ventas totales y Gastos":
            title = "Ventas Totales vs Gastos Totales"
            palette = ["#27ae60", "#e74c3c"]
            for d in all_dates:
                lbl = labels_map[d]
                total_v = memberships.get(d, 0) + products.get(d, 0)
                total_g = expenses.get(d, 0)
                data.append({"Fecha": lbl, "Monto": total_v, "Categoría": "Ventas Totales"})
                data.append({"Fecha": lbl, "Monto": total_g, "Categoría": "Gastos Totales"})

        df = pd.DataFrame(data)
        
        sns.barplot(
            data=df, 
            x="Fecha", 
            y="Monto", 
            hue="Categoría", 
            ax=self.axes, 
            palette=palette, 
            alpha=0.9
        )
        
        self.axes.set_title(title, fontsize=11, fontweight='bold', pad=12, color='#2c3e50')
        self.axes.set_xlabel("")
        self.axes.set_ylabel("Monto ($)", fontsize=10)
        
        self.axes.spines['top'].set_visible(False)
        self.axes.spines['right'].set_visible(False)
        self.axes.spines['left'].set_color('#bdc3c7')
        self.axes.spines['bottom'].set_color('#bdc3c7')
        
        self.axes.set_axisbelow(True)
        self.axes.grid(True, linestyle='--', alpha=0.4, color='#bdc3c7')
        
        self.axes.legend(frameon=True, facecolor='#f8f9fa', edgecolor='none', title="")
        
        self.fig.autofmt_xdate(rotation=30, ha='right')
        self.fig.tight_layout()
        self.canvas.draw()