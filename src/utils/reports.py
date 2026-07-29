from datetime import date
from pathlib import Path
import pandas as pd
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side

def get_home_path():
    home_path = Path.home() / "Escritorio"
    if not home_path.exists():
        home_path = Path.home() / "Desktop"
    return home_path

def export_excel(file_name, report_data):
    today = date.today()
    file_path = get_home_path() / "Reportes QSG" / str(today.year)
    file_path.mkdir(parents=True, exist_ok=True)
    file_path = file_path / file_name

    sales = report_data.get('sales', [])
    memberships = []
    products = []
    
    for s in sales:
        row = [s.date, s.hour, s.concept, s.quantity, s.price, s.subtotal]
        if s.type_sale == 1:
            memberships.append(row)
        elif s.type_sale == 0:
            products.append(row)

    expenses_list = report_data.get('expenses', [])
    expenses = [[e.date, e.name, e.total] for e in expenses_list]

    df_m = pd.DataFrame(memberships, columns=['Fecha', 'Hora', 'Tipo de Membresía', 'Cantidad', 'Precio', 'Total'])
    df_p = pd.DataFrame(products, columns=['Fecha', 'Hora', 'Producto', 'Cantidad', 'Precio', 'Total'])
    df_e = pd.DataFrame(expenses, columns=['Fecha', 'Concepto', 'Monto'])
    
    totals = report_data['totals']
    net_balance = totals['total_sales'] - totals['expenses']
    df_r = pd.DataFrame({
        'Concepto': ['Total Membresías', 'Total Productos', 'Total Egresos', 'Balance Neto'],
        'Monto': [totals['memberships'], totals['products'], -totals['expenses'], net_balance]
    })

    dark_green, light_green = "004D40", "E0F2F1"
    header_fill = PatternFill(start_color=dark_green, end_color=dark_green, fill_type="solid")
    header_font = Font(color="FFFFFF", bold=True, size=18)
    row_par_fill = PatternFill(start_color=light_green, end_color=light_green, fill_type="solid")
    thin_border = Border(left=Side(style='thin'), right=Side(style='thin'), top=Side(style='thin'), bottom=Side(style='thin'))
    center_align = Alignment(horizontal="center", vertical="center")

    with pd.ExcelWriter(file_path, engine='openpyxl') as writer:
        dataframes = {'Membresías': df_m, 'Productos': df_p, 'Gastos': df_e, 'Balance': df_r}
        
        for name, df in dataframes.items():
            df.to_excel(writer, sheet_name=name, index=False)
            ws = writer.sheets[name]
            
            for cell in ws[1]:
                cell.fill, cell.font, cell.alignment, cell.border = header_fill, header_font, center_align, thin_border
            
            for row_idx, row in enumerate(ws.iter_rows(min_row=2, max_row=ws.max_row), start=2):
                is_even = (row_idx % 2 == 0)
                for cell in row:
                    cell.font = Font(size=18)
                    cell.border = thin_border
                    if is_even: 
                        cell.fill = row_par_fill
                    
                    col_name = ws.cell(row=1, column=cell.column).value
                    if col_name in ['Precio', 'Total', 'Monto']:
                        cell.number_format = '"$"* #,##0.00;[Red]"$"* -#,##0.00; "$"* "-"??'

            for col in ws.columns:
                max_len = max(len(str(cell.value or '')) for cell in col)
                col_letter = col[0].column_letter
                ws.column_dimensions[col_letter].width = max(max_len + 10, 12)