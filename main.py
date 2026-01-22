from pyscript import display, document
def temp(e):
    document.getElementById('out').innerHTML=" "
    cel=float(document.getElementById('te').value)
    cel=(cel-32)*5/9
    cel=(cel)
    display(cel, target='out')
    if cel>=37.8:
        display(f'Has a Fever', target='out')
    elif cel<=15:
        display(f'Too Cold', target='out')
    else:
        display(f'Average Temperature', target='out')