import os
if __name__ == '__main__':
    from PyInstaller.__main__ import run
    opts=['main.py','-w','-F','--icon=favicon.ico','--add-data=main.ui;.','--add-data=favicon.ico;.']
    run(opts)

