import pandas as pd
from datetime import date
from pathlib import Path
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side

def get_home_path():
    home_path = Path.home() / "Escritorio"
    if not home_path.exists():
        home_path = Path.home() / "Desktop"
    return home_path

def export_report(file_name, data_memberships, data_products, data_expensives, total_revenue, total_expenses):
    today = date.today()
    
    file_path = get_home_path() / "Reportes QSG" / str(today.year)    
    file_path.mkdir(parents=True, exist_ok=True)
    file_path = file_path / file_name
    
    df_m = pd.DataFrame(data_memberships, columns=['Fecha', 'Hora', 'Tipo de Membresía', 'Cantidad', 'Precio', 'Total'])
    df_p = pd.DataFrame(data_products, columns=['Fecha', 'Hora', 'Producto', 'Cantidad', 'Precio', 'Total'])
    df_g = pd.DataFrame(data_expensives, columns=['Fecha', 'Hora', 'Concepto', 'Total'])
    df_r = pd.DataFrame({
        'Concepto': ['Total Membresias', 'Total Productos', 'Total Egresos', 'Balance Neto'],
        'Monto': [total_revenue['memberships'], total_revenue['products'], -total_expenses, (total_revenue['total'] - total_expenses)]
    })

    verde_oscuro = "004D40"
    verde_claro = "E0F2F1"
    
    header_fill = PatternFill(start_color=verde_oscuro, end_color=verde_oscuro, fill_type="solid")
    header_font = Font(color="FFFFFF", bold=True, size=16)
    row_par_fill = PatternFill(start_color=verde_claro, end_color=verde_claro, fill_type="solid")
    
    center_align = Alignment(horizontal="center", vertical="center")
    thin_border = Border(left=Side(style='thin'), right=Side(style='thin'), top=Side(style='thin'), bottom=Side(style='thin'))

    with pd.ExcelWriter(file_path, engine='openpyxl') as writer:
        dataframes = {'Membresías': df_m, 'Productos': df_p, 'Gastos': df_g, 'Balance': df_r}
        
        for nombre_hoja, df in dataframes.items():
            df.to_excel(writer, sheet_name=nombre_hoja, index=False)
            ws = writer.sheets[nombre_hoja]
            
            for cell in ws[1]:
                cell.fill = header_fill
                cell.font = header_font
                cell.alignment = center_align
                cell.border = thin_border
            
            for i, row in enumerate(ws.iter_rows(min_row=2, max_row=ws.max_row), start=2):
                fill = row_par_fill if i % 2 == 0 else None
                for cell in row:
                    cell.font = Font(size=14)
                    cell.border = thin_border
                    if fill: cell.fill = fill
                    
                    col_name = ws.cell(row=1, column=cell.column).value
                    if col_name in ['Precio', 'Total', 'Monto']:
                        cell.number_format = '"$"* #,##0.00;[Red]"$"* -#,##0.00; "$"* "-"??'
            
            for i, col in enumerate(ws.columns, start=1):
                width = max(len(str(cell.value)) for cell in col if cell.value is not None) + 4
                if i == 3:
                    width += 2 
                ws.column_dimensions[col[0].column_letter].width = width