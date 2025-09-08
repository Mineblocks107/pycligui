import shutil

size = (0, 0) # x, y

def setRequiredSize():
    global size
    termsize = shutil.get_terminal_size()
    size = (termsize.columns, termsize.lines)
