import xlsxwriter
from main import get_product_info

def writer(parametr):
    book = xlsxwriter.Workbook(r"C:\Users\timur\Python_Parsing\data.xlsx")
    page = book.add_worksheet('товар')

    row = 0
    column = 0

    page.set_column("A:A", 45)
    page.set_column("B:B", 20)


    for item in parametr:
        page.write(row, column, item[0])
        page.write(row, column + 1, item[1])

        row+=1

    book.close()

writer(get_product_info())



# for item in get_product_info():
#     print(item[0], item[2])
#     print('________________________')