import sys
import os
from turtle import width
from PyQt5 import QtCore, QtGui, QtWidgets, uic
from PyQt5.QtCore import *
from PyQt5.QtGui import *
from PyQt5.QtWidgets import *
from socket import *
# import math
# import struct
# # import socket
# import time
# import stopThreading
import udp_updata
import tcp_updata


import udp_updata

class MyDialog(QtWidgets.QMainWindow):
    def __init__(self,parent=None):
        super(MyDialog, self).__init__()

        # self.setupUi()
#************************************************        
        self.setWindowIcon(QIcon(get_resource_path('favicon.ico')))
        # uic.loadUi('gui.ui', self)
        uic.loadUi(get_resource_path('main.ui'), self)
#***********************************************
        self.setupUi()
        self.show() # Show the GUI
    #初始化窗口
    def setupUi(self):
        self.pgb = QtWidgets.QProgressBar(self)
        self.pgb.setGeometry(QtCore.QRect(230, 690, 1021, 41))
        self.pgb.setRange(0, 100)
        self.pgb.setStyleSheet("QProgressBar {border: 2px solid grey; border-radius: 5px; background-color: #FFFFFF; text-align:center; font-size:20px}")
        self.pgb.hide()

        self.choose_pushButton.clicked.connect(self.choose_file_handerl)
        self.sent_pushButton.clicked.connect(self.sent_file_handerl)
    def RecvTreadSinal(self,value):
        num = int(value[0])
        self.pgb.setValue(num)
        if(num == 100):
           self.sent_pushButton.setText("确定") 
    def choose_file_handerl(self):
        if(self.choose_pushButton.text() == '...'):
            try:
                fileName = QFileDialog.getOpenFileName(
                    self, 'choose the file', options=QFileDialog.DontUseNativeDialog)
                self.file_choose.setText(fileName[0])
            except Exception as ret:
                print(ret)

    def thread_cancle(self):
        if(self.prtocol_comboBox.currentText() == 'UDP'):
            self.udp_thread.stop()
            self.udp_thread.quit()
            self.udp_thread.wait()
            self.udp_thread.deleteLater()
        else:
            self.tcp_thread.stop()
            self.tcp_thread.quit()
            self.tcp_thread.wait()
            self.tcp_thread.deleteLater()
    def sent_file_handerl(self):
        if(self.sent_pushButton.text() == '发送'):
            if self.file_choose.text()=="":
                QMessageBox.information(self, "Error!", "please select the file")
                return
            try:
                self.pgb.move(70,390)
                self.pgb.resize(591,20)
                self.pgb.setValue(0)
                self.pgb.show()
                self.choose_pushButton.setText("发送中")
                self.sent_pushButton.setText("取消")
                if(self.prtocol_comboBox.currentText() == 'UDP'):
                    self.udp_thread = udp_updata.UDP_sent_thread(self.file_choose.text(),self.ip_lineEdit.text(),self.port_lineEdit.text(),lable = self.choose_pushButton)
                    self.udp_thread.finishSignal.connect(self.RecvTreadSinal)
                    self.udp_thread.start()
                else:
                    self.tcp_thread = tcp_updata.TCP_sent_thread(self.file_choose.text(),self.ip_lineEdit.text(),self.port_lineEdit.text(),lable = self.choose_pushButton)
                    self.tcp_thread.finishSignal.connect(self.RecvTreadSinal)
                    self.tcp_thread.start()
                # self.udp_sent_file()
            except Exception as ret:
                print(ret)
                QMessageBox.information(self, "Error!", "Please check the file format")
            return
        elif(self.sent_pushButton.text() == '取消'):
            self.thread_cancle()
            self.sent_pushButton.setText("确定")
            self.choose_pushButton.setText("已取消")
           
        elif (self.sent_pushButton.text() =='确定'):
            self.thread_cancle()
            self.choose_pushButton.setText("...")
            self.sent_pushButton.setText("发送")
            self.pgb.hide()
    def closeEvent(self, event):
        reply = QtWidgets.QMessageBox.question(self,
                                               '确认关闭',
                                               "是否要退出程序？",
                                               QtWidgets.QMessageBox.Yes | QtWidgets.QMessageBox.No,
                                               QtWidgets.QMessageBox.No)
        if reply == QtWidgets.QMessageBox.Yes:
            event.accept()
        else:
            event.ignore()
            return

def main():
    app = QtWidgets.QApplication(sys.argv)
    form = MyDialog()
    sys.exit(app.exec_())

def get_resource_path(relative_path):
    if hasattr(sys, '_MEIPASS'):
        return os.path.join(sys._MEIPASS, relative_path)
    return os.path.join(os.path.abspath("."), relative_path)

if __name__ == '__main__':
    main()