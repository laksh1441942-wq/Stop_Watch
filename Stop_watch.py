import sys
from PyQt5.QtWidgets import (QApplication,QWidget,QHBoxLayout,QVBoxLayout,QPushButton,QLabel)
from PyQt5.QtCore import (QTimer,QTime,Qt)
from PyQt5.QtGui import QFont, QFontDatabase 

class StopWatch(QWidget):
    def __init__(self):
        super().__init__()
        self.time=QTime(0,0,0,0)
        self.time_label=QLabel("00:00:00:00",self)
        self.stop_button=QPushButton("STOP",self)
        self.start_button=QPushButton("START",self)
        self.restart_button=QPushButton("RESTART",self)
        self.timer=QTimer(self)
        self.initUI()

    def initUI(self):
        self.setStyleSheet('''QLabel{
                                font-size:70px;
                                background-color:black;
                                color:hsl(117, 100%, 51%);
                            }
                            QPushButton{     
                                font-size:30px;
                                font-family:bold;
                                background-color:hsl(124, 83%, 28%);
                                margin:10px;
                                border-radius:10px;
                                border:3px solid;
                                padding:5px;
                                 
                           }
                           QPushButton:hover{     # hover font
                                font-size:30px;
                                font-family:bold;
                                background-color:hsl(124, 83%, 48%);
                                margin:10px;
                                border-radius:10px;
                                border:3px solid;
                                padding:5px;
                                 
                           }''')
        font_id=QFontDatabase.addApplicationFont("/Users/lakshsharma/Downloads/ds_digital/DS-DIGII.TTF")#add your font file path
        font_family=QFontDatabase.applicationFontFamilies(font_id)[0]
        font=QFont(font_family)
        self.time_label.setFont(font)

    
        vbox=QVBoxLayout()
        vbox.addWidget(self.time_label)
        self.setLayout(vbox)
        self.time_label.setAlignment(Qt.AlignCenter)
        self.time_label.setMinimumWidth(200)

        hbox=QHBoxLayout()
        hbox.addWidget(self.start_button)
        hbox.addWidget(self.stop_button)
        hbox.addWidget(self.restart_button)
        vbox.addLayout(hbox)

        self.start_button.clicked.connect(self.StartTime)
        self.stop_button.clicked.connect(self.StopTime)
        self.restart_button.clicked.connect(self.RestartTime)
        self.timer.timeout.connect(self.UpdateTime)
        

        

    def StartTime(self):
        self.start_button.setEnabled(False)
        self.timer.start(10)

    def StopTime(self):
        self.timer.stop()
        self.start_button.setEnabled(True)

    def RestartTime(self):
        self.timer.stop()
        self.time=QTime(0,0,0,0)
        self.time_label.setText("00:00:00:00")
        self.start_button.setEnabled(True)

    def UpdateTime(self):
        self.time=self.time.addMSecs(10)
        self.time_label.setText(self.TimeFormat(self.time))

    def TimeFormat(self,time):
        hours=time.hour()
        minutes=time.minute()
        seconds=time.second()
        miliseconds=time.msec()//10
        return f"{hours:02}:{minutes:02}:{seconds:02}:{miliseconds:02}"


if __name__=="__main__":
    app=QApplication(sys.argv)
    stopwatch=StopWatch()
    stopwatch.show()
    sys.exit(app.exec_())
 
