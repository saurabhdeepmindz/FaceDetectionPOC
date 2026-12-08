import sys, openpyxl
from openpyxl.styles import PatternFill
P = {1:'H',2:'H',3:'M',4:'M',5:'H',6:'H',7:'H',8:'H',9:'H',10:'H',11:'H',12:'M',13:'L',14:'M',15:'M',16:'M',17:'H',18:'H'}
L = {'H':'High – Impacts estimate','M':'Medium – Behaviour change','L':'Low – Label change'}
F = {'H':'FFFDE2E1','M':'FFFEF3C7','L':'FFDCFCE7'}
wb = openpyxl.load_workbook(sys.argv[1]); ws = wb['17_Customer_Queries']
for r in range(5, ws.max_row + 1):
    v = str(ws.cell(r,1).value or '')
    if v.startswith('Q-'):
        k = P[int(v[2:])]
        ws.cell(r,4).value = L[k]; ws.cell(r,4).fill = PatternFill('solid', fgColor=F[k])
        ws.cell(r,11).value = 'Open — ABC'; ws.cell(r,12).value = 'ABC'
wb.save(sys.argv[1]); print('priorities set')
