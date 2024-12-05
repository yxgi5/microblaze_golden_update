# import socket
from socket import *
import time
from PyQt5 import QtCore
from PyQt5.QtWidgets import *


class TCP_sent_thread(QtCore.QThread):
    finishSignal = QtCore.pyqtSignal(list)
    def __init__(self,uploadFileName, server_ip,port,lable,parent=None):
        super(TCP_sent_thread, self).__init__(parent)
        self.uploadFileName = uploadFileName
        self.server_ip = server_ip
        self.server_port = int(port)
        self.thread_stop = False
        self.lable = lable
       

    def run(self):
        buf = 1024
        read_len = 0
        s = socket(AF_INET, SOCK_STREAM)           # Create a socket object
        host = (self.server_ip,self.server_port)
        file_name = self.uploadFileName
        try:
            s.connect(host)
        except (IOError, OSError) as ret:
            self.lable.setText("连接失败")

        s.sendto(b'clear', host)
        f=open(file_name,"rb")
        f.read()
        totoal_len = f.tell()
        print(totoal_len)
        f.close()
       # s.close()
        f=open(file_name,"rb")
        data = f.read(buf)
        read_len += len(data)
        while (data):
            if(s.sendto(data,host)):
                time.sleep(0.001) # 不行就降低比如0.005
                data = f.read(buf)
                read_len += len(data)
                process_percent = int((read_len /totoal_len) *100)
                self.finishSignal.emit([str(process_percent)])
            if(self.thread_stop == True):
              break
        if(read_len == totoal_len):
            self.lable.setText("完成:"+str(read_len))
        time.sleep(0.01)   
        if(self.thread_stop == False):   
            s.sendto(b'update', host)
        print('开始更新')
        s.close()
        f.close()

    def stop(self):
        #self.terminate()
        # self.quit()
        self.thread_stop = True
