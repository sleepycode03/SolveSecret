from PyQt4.QtGui import *
from PyQt4.QtCore import *
import sys


class MyDialog(QMainWindow):
    def __init__(self):
        QMainWindow.__init__(self)

        self.WINDOW_HEIGHT = 500
        self.WINDOW_WIDTH = 1000 

        self.setWindowTitle('Secret Master') 
        self.setGeometry(600,400,self.WINDOW_WIDTH, self.WINDOW_HEIGHT) #위치, 크기
        self.statusBar().showMessage('준비')
        self.setMinimumSize(1000, 500)
        self.setMaximumSize(1000, 500)
        self.setStyleSheet("""
            QMainWindow {
                background-color: #f6f8fa;
                font-family: "Malgun Gothic", "맑은 고딕", sans-serif;
            }
            QLabel {
                color: #1e293b;
                font-family: "Malgun Gothic", "맑은 고딕", sans-serif;
            }
            QPushButton {
                background-color: #ffffff;
                color: #1e293b;
                border: 1px solid #cbd5e1;
                border-radius: 6px;
                font-family: "Malgun Gothic", "맑은 고딕", sans-serif;
            }
            QPushButton:hover {
                background-color: #f1f5f9;
                border-color: #94a3b8;
            }
            QTextEdit, QListWidget {
                background-color: #ffffff;
                color: #0f172a;
                border: 1px solid #cbd5e1;
                border-radius: 6px;
                padding: 6px;
                font-family: "Malgun Gothic", "맑은 고딕", sans-serif;
            }
            QListWidget::item {
                padding: 4px 6px;
            }
        """)


#-----------------------------------------------------------------------------------------------------------------------------        
        

        font = QFont('', 13) 
        self.subClass = None
        MyDialog.KeyArrayList = [{'a':'b','b':'c','c':'d','d':'e','e':'f','f':'g','g':'h','h':'i','i':'j','j':'k','k':'l','l':'m','m':'n','n':'o','o':'p','p':'q','q':'r','r':'s','s':'t','t':'u','u':'v','v':'w','w':'x','x':'y','y':'z','z':'a'}]
        MyDialog.SolveKeyArrayList = [{'b':'a','c':'b','d':'c','e':'d','f':'e','g':'f','h':'g','i':'h','j':'i','k':'j','l':'k','m':'l','n':'m','o':'n','p':'o','q':'p','r':'q','s':'r','t':'s','u':'t','v':'u','w':'v','x':'w','y':'x','z':'y','a':'z'}]
        self.addKeyVal = ''
        self.KeyItem = None
        self.inputWord = None
        self.SolveKeyItem = None
        MyDialog.MainWindowState = 'FirstMain'

        self.BackGround = QLabel(self)
        self.BackGround.setStyleSheet("background-color: #ffffff; border: 1px solid #e2e8f0; border-radius: 16px;")
        self.BackGround.resize(840, 380)
        self.BackGround.move(80, 50)

        self.MainSecretBtn = QPushButton('암호문 복호화', self) #버튼 객체 생성
        self.MainSecretBtn.setToolTip('<b>암호문 복호화</b>') #커서를 가져다 대면 메시지 출력
        self.MainSecretBtn.resize(270, 58) #사이즈 변경
        self.MainSecretBtn.move(190, 315) #좌표로 이동
        self.MainSecretBtn.setFont(QFont('Malgun Gothic', 12, QFont.Bold))
        self.MainSecretBtn.setStyleSheet("background-color: #ffffff; color: #1e293b; border: 1.5px solid #cbd5e1; border-radius: 10px;")
        self.MainSecretBtn.clicked.connect(self.btnClicked) #눌려졌을 때 이벤트 처리

        self.MainSolveBtn = QPushButton('평문 암호화', self)
        self.MainSolveBtn.setToolTip('<b>평문 암호화</b>')
        self.MainSolveBtn.resize(270, 58)
        self.MainSolveBtn.move(540, 315)
        self.MainSolveBtn.setFont(QFont('Malgun Gothic', 12, QFont.Bold))
        self.MainSolveBtn.setStyleSheet("background-color: #2563eb; color: #ffffff; border: 1px solid #1d4ed8; border-radius: 10px;")
        self.MainSolveBtn.clicked.connect(self.btnClicked2)

        self.MainImage = QLabel(self)
        self.MainImage.resize(620, 170)
        self.MainImage.move(190, 100)
        self.MainImage.setAlignment(Qt.AlignCenter)
        self.MainImage.setStyleSheet("background-color: #f8fafc; border: 1px solid #e2e8f0; border-radius: 12px; color: #0f172a;")
        self.MainImage.setText(
            "<div style='text-align:center;'>"
            "<span style='display:inline-block; background:#dbeafe; color:#1d4ed8; font-size:11px; font-weight:bold; padding:4px 10px; border-radius:10px;'>SUBSTITUTION CIPHER</span>"
            "<h1 style='margin:10px 0 6px 0; font-size:28px; color:#0f172a;'>Secret Master</h1>"
            "<p style='margin:0; font-size:13px; color:#64748b;'>사용자 정의 치환 키 테이블을 등록해 평문을 암호화하거나 암호문을 복호화합니다</p>"
            "</div>"
        )

        self.SecretLabel = QLabel('복 호 화', self)
        self.SecretLabel.setFont(QFont('Malgun Gothic', 24, QFont.Bold))
        self.SecretLabel.setAlignment(Qt.AlignCenter)
        self.SecretLabel.resize(300, 50)
        self.SecretLabel.move(350, 26)
        self.SecretLabel.hide()

        self.getSecret = QTextEdit(self)
        self.getSecret.resize(700, 44)
        self.getSecret.move(150, 102)
        self.getSecret.setFont(QFont('Malgun Gothic', 11))
        self.getSecret.hide()

        self.SecretHelp = QLabel('↑ 여기에 변환할 문장을 입력해 주세요', self)
        self.SecretHelp.move(152, 152)
        self.SecretHelp.resize(260, 26)
        self.SecretHelp.setFont(QFont('Malgun Gothic', 9))
        self.SecretHelp.setStyleSheet("color: #64748b;")
        self.SecretHelp.hide()
        
        self.SecretKeyBtn = QPushButton('Modify key list', self)
        self.SecretKeyBtn.move(18, 194)
        self.SecretKeyBtn.resize(118, 42)
        self.SecretKeyBtn.setFont(QFont('Malgun Gothic', 10))
        self.SecretKeyBtn.clicked.connect(self.ModifyClicked)
        self.SecretKeyBtn.hide()

        self.SecretStart = QPushButton('Start', self)
        self.SecretStart.move(18, 246)
        self.SecretStart.resize(118, 42)
        self.SecretStart.setFont(QFont('Malgun Gothic', 11, QFont.Bold))
        self.SecretStart.setStyleSheet("background-color: #2563eb; color: #ffffff; border: 1px solid #1d4ed8; border-radius: 6px;")
        self.SecretStart.clicked.connect(self.startBuild)
        self.SecretStart.hide()

        self.SecretShowLabel = QListWidget(self)
        self.SecretShowLabel.resize(700, 275)
        self.SecretShowLabel.move(150, 194)
        self.SecretShowLabel.setFont(QFont('Malgun Gothic', 12))
        self.SecretShowLabel.addItem('123')
        self.SecretShowLabel.hide()

        self.KeyLabel = QLabel('Keys', self)
        self.KeyLabel.move(350, 26)
        self.KeyLabel.resize(300, 50)
        self.KeyLabel.setFont(QFont('Malgun Gothic', 24, QFont.Bold))
        self.KeyLabel.setAlignment(Qt.AlignCenter)
        self.KeyLabel.hide()

        MyDialog.KeyList = QListWidget(self)
        MyDialog.KeyList.resize(700, 340)
        MyDialog.KeyList.move(150, 120)
        MyDialog.KeyList.setFont(QFont('Malgun Gothic', 11))
        MyDialog.KeyList.addItem('a:b,b:c,c:d,d:e,e:f,f:g,g:h,h:i,i:j,j:k,k:l,l:m,m:n,n:o,o:p,p:q,q:r,r:s,s:t,t:u,u:v,v:w,w:x,x:y,y:z,z:a')
        MyDialog.KeyList.itemClicked.connect(self.listClicked)
        MyDialog.KeyList.hide()

        self.addKey = QPushButton('add Key', self)
        self.addKey.resize(118, 42)    
        self.addKey.move(18, 120)
        self.addKey.setFont(QFont('Malgun Gothic', 10))
        self.addKey.clicked.connect(self.addKeyClicked)
        self.addKey.hide()

        self.deleteKey = QPushButton('delete Key', self)
        self.deleteKey.resize(118, 42)
        self.deleteKey.move(18, 172)
        self.deleteKey.setFont(QFont('Malgun Gothic', 10))
        self.deleteKey.clicked.connect(self.DeleteKey)
        self.deleteKey.hide()

        self.deleteAll = QPushButton('delete All', self)
        self.deleteAll.resize(118, 42)
        self.deleteAll.move(18, 224)
        self.deleteAll.setFont(QFont('Malgun Gothic', 10))
        self.deleteAll.clicked.connect(self.deleteAllClicked)
        self.deleteAll.hide()

        self.SolveLabel = QLabel('암 호 화', self)
        self.SolveLabel.setFont(QFont('Malgun Gothic', 24, QFont.Bold))
        self.SolveLabel.setAlignment(Qt.AlignCenter)
        self.SolveLabel.move(350, 26)
        self.SolveLabel.resize(300, 50)
        self.SolveLabel.hide()

        self.getSolve = QTextEdit(self)
        self.getSolve.resize(700, 44)
        self.getSolve.move(150, 102)
        self.getSolve.setFont(QFont('Malgun Gothic', 11))
        self.getSolve.hide()

        self.SolveHelp = QLabel('↑ 여기에 변환할 문장을 입력해 주세요', self)
        self.SolveHelp.setFont(QFont('Malgun Gothic', 9))
        self.SolveHelp.setStyleSheet("color: #64748b;")
        self.SolveHelp.resize(260, 26)
        self.SolveHelp.move(152, 152)
        self.SolveHelp.hide()

        self.SolveKeyBtn = QPushButton('Modify key list', self)
        self.SolveKeyBtn.resize(118, 42)
        self.SolveKeyBtn.move(18, 194)
        self.SolveKeyBtn.setFont(QFont('Malgun Gothic', 10))
        self.SolveKeyBtn.clicked.connect(self.SolveModifyClicked)
        self.SolveKeyBtn.hide()

        self.SolveStart = QPushButton('Start', self)
        self.SolveStart.resize(118, 42)
        self.SolveStart.move(18, 246)
        self.SolveStart.setFont(QFont('Malgun Gothic', 11, QFont.Bold))
        self.SolveStart.setStyleSheet("background-color: #2563eb; color: #ffffff; border: 1px solid #1d4ed8; border-radius: 6px;")
        self.SolveStart.clicked.connect(self.SolveStartClicked)
        self.SolveStart.hide()

        self.ShowSolveLabel = QListWidget(self)
        self.ShowSolveLabel.resize(700, 275)
        self.ShowSolveLabel.move(150, 194)
        self.ShowSolveLabel.setFont(QFont('Malgun Gothic', 12))
        self.ShowSolveLabel.hide()

        self.SolveKeyLabel = QLabel('Keys', self)
        self.SolveKeyLabel.move(350, 26)
        self.SolveKeyLabel.resize(300, 50)
        self.SolveKeyLabel.setFont(QFont('Malgun Gothic', 24, QFont.Bold))
        self.SolveKeyLabel.setAlignment(Qt.AlignCenter)
        self.SolveKeyLabel.hide()

        MyDialog.SolveKeyList = QListWidget(self)
        MyDialog.SolveKeyList.move(150, 120)
        MyDialog.SolveKeyList.resize(700, 340)
        MyDialog.SolveKeyList.setFont(QFont('Malgun Gothic', 11))
        MyDialog.SolveKeyList.addItem('b:a,c:b,d:c,e:d,f:e,g:f,h:g,i:h,j:i,k:j,l:k,m:l,n:m,o:n,p:o,q:p,r:q,s:r,t:s,u:t,v:u,w:v,x:w,y:x,z:y,a:z')
        MyDialog.SolveKeyList.itemClicked.connect(self.SolveItemClicked)
        MyDialog.SolveKeyList.hide()

        self.SolveAddKey = QPushButton('addKey', self)
        self.SolveAddKey.move(18, 120)
        self.SolveAddKey.resize(118, 42)
        self.SolveAddKey.setFont(QFont('Malgun Gothic', 10))
        self.SolveAddKey.clicked.connect(self.SolveAddKeyClicked)
        self.SolveAddKey.hide()

        self.SolveDeleteKey = QPushButton('delete key', self)
        self.SolveDeleteKey.move(18, 172)
        self.SolveDeleteKey.resize(118, 42)
        self.SolveDeleteKey.setFont(QFont('Malgun Gothic', 10))
        self.SolveDeleteKey.clicked.connect(self.SolveDeleteKeyClicked)
        self.SolveDeleteKey.hide()

        self.SolveDeleteAll = QPushButton('delete All', self)
        self.SolveDeleteAll.move(18, 224)
        self.SolveDeleteAll.resize(118, 42)
        self.SolveDeleteAll.setFont(QFont('Malgun Gothic', 10))
        self.SolveDeleteAll.clicked.connect(self.SolveDeleteAllClicked)
        self.SolveDeleteAll.hide()

        self.BackButton = QPushButton('←', self)
        self.BackButton.move(18, 16)
        self.BackButton.resize(42, 42)
        self.BackButton.setFont(QFont('Malgun Gothic', 15, QFont.Bold))
        self.BackButton.setStyleSheet("background-color: #ffffff; color: #334155; border: 1px solid #cbd5e1; border-radius: 8px;")
        # self.BackButton.setStyleSheet("border-image: url(images/back.png); background-color:white;") #background image 설정
        self.BackButton.clicked.connect(self.MainBackClicked)
        self.BackButton.hide()

        self.connect(self, SIGNAL("quit()"), self.closeEvent)

        self.show() 

#-----------------------------------------------------------------------------------------------------------------------------------------------------
   

    def listClicked(self, item):
        self.KeyItem = item

    def btnClicked(self):
        self.MainSecretBtn.hide()
        self.MainSolveBtn.hide()
        self.MainImage.hide()       
        self.BackGround.hide()
        
        self.SecretLabel.show()
        self.getSecret.show()
        self.SecretHelp.show()
        self.SecretShowLabel.show()
        self.SecretKeyBtn.show()
        self.SecretStart.show()
        self.BackButton.show()
        MyDialog.MainWindowState = 'Lock'


    def btnClicked2(self):
        self.MainSecretBtn.hide()
        self.MainSolveBtn.hide()
        self.MainImage.hide()
        self.BackGround.hide()

        self.SolveLabel.show()
        self.getSolve.show()
        self.SolveHelp.show()
        self.SolveKeyBtn.show()
        self.SolveStart.show()
        self.ShowSolveLabel.show()
        self.BackButton.show()
        MyDialog.MainWindowState = 'Solve'

    def ModifyClicked(self):
        self.SecretLabel.hide()
        self.getSecret.hide()
        self.SecretHelp.hide()
        self.SecretShowLabel.hide()
        self.SecretKeyBtn.hide()
        self.SecretStart.hide()

        self.KeyLabel.show()
        MyDialog.KeyList.show()
        self.addKey.show()
        self.deleteKey.show()
        self.deleteAll.show()
        MyDialog.MainWindowState = 'LockKey'

    def startBuild(self):
        self.SecretShowLabel.clear()
        for a in range(len(MyDialog.KeyArrayList)):
            self.inputWord = list(self.getSecret.toPlainText()) #텍스트 에디트에서 값을 받아욤
            self.RealWord = ''    
            for wod in range(len(self.inputWord)):        
                for b in MyDialog.KeyArrayList[a]:
                    if self.inputWord[wod] == b:
                        self.inputWord[wod] = MyDialog.KeyArrayList[a][b]
                        break
            for i in self.inputWord:
               self.RealWord += i
            self.SecretShowLabel.addItem(self.RealWord)

    def addKeyClicked(self):
        self.subClass = subKey() 
        self.subClass.show()
            
    def DeleteKey(self):
        if MyDialog.KeyList.isItemSelected(self.KeyItem):
            del(MyDialog.KeyArrayList[MyDialog.KeyList.selectedIndexes()[0].row()])
            MyDialog.KeyList.takeItem(MyDialog.KeyList.selectedIndexes()[0].row())

    def deleteAllClicked(self):
        MyDialog.KeyArrayList = []
        MyDialog.KeyList.clear()

    def closeEvent(self, event):
        if self.subClass != None:
            self.subClass.close()

    def SolveModifyClicked(self):
        self.SolveLabel.hide()
        self.SolveKeyBtn.hide()
        self.SolveHelp.hide()
        self.SolveStart.hide()
        self.getSolve.hide()
        self.ShowSolveLabel.hide()

        self.KeyLabel.show()
        MyDialog.SolveKeyList.show()
        self.SolveAddKey.show()
        self.SolveDeleteKey.show()
        self.SolveDeleteAll.show()
        MyDialog.MainWindowState = 'SolveKey'

    def SolveStartClicked(self):
        self.ShowSolveLabel.clear()
        for a in range(len(MyDialog.SolveKeyArrayList)):
            self.SolveinputWord = list(self.getSolve.toPlainText()) #텍스트 에디트에서 값을 받아욤
            self.SolveRealWord = ''    
            for wod in range(len(self.SolveinputWord)):        
                for b in MyDialog.SolveKeyArrayList[a]:
                    if self.SolveinputWord[wod] == b:
                        self.SolveinputWord[wod] = MyDialog.SolveKeyArrayList[a][b]
                        break
            for i in self.SolveinputWord:
               self.SolveRealWord += i
            self.ShowSolveLabel.addItem(self.SolveRealWord)

    def SolveItemClicked(self, item):
        self.SolveKeyItem = item

    def SolveAddKeyClicked(self):
        self.subClass = subKey()
        self.subClass.show()

    def SolveDeleteKeyClicked(self):
        if MyDialog.SolveKeyList.isItemSelected(self.SolveKeyItem):
            del(MyDialog.SolveKeyArrayList[MyDialog.SolveKeyList.selectedIndexes()[0].row()])
            MyDialog.SolveKeyList.takeItem(MyDialog.SolveKeyList.selectedIndexes()[0].row())


    def SolveDeleteAllClicked(self):
        MyDialog.SolveKeyList.clear()
        MyDialog.SolveKeyArrayList = []


    def MainBackClicked(self):
        if MyDialog.MainWindowState == 'Lock':
            MyDialog.MainWindowState = 'FirstMain'
            self.BackGround.show()
            self.MainSecretBtn.show()
            self.MainSolveBtn.show()
            self.MainImage.show()

            self.SecretLabel.hide()
            self.getSecret.hide()
            self.SecretShowLabel.hide()
            self.SecretKeyBtn.hide()
            self.SecretStart.hide()
            self.SecretHelp.hide()
            self.BackButton.hide()

        elif MyDialog.MainWindowState == 'LockKey':
            MyDialog.MainWindowState = 'Lock'
            self.KeyLabel.hide()
            MyDialog.KeyList.hide()
            self.addKey.hide()
            self.deleteKey.hide()
            self.deleteAll.hide()

            self.SecretLabel.show()
            self.getSecret.show()
            self.SecretShowLabel.show()
            self.SecretKeyBtn.show()
            self.SecretStart.show()
            self.SecretHelp.show()  

        elif MyDialog.MainWindowState == 'Solve':
            MyDialog.MainWindowState = 'FirstMain'
            self.SolveLabel.hide()
            self.SolveHelp.hide()
            self.SolveKeyBtn.hide()
            self.getSolve.hide()
            self.ShowSolveLabel.hide()
            self.SolveStart.hide()
            self.BackButton.hide()

            self.BackGround.show()
            self.MainSecretBtn.show()
            self.MainSolveBtn.show()
            self.MainImage.show()

        elif MyDialog.MainWindowState == 'SolveKey':
            MyDialog.MainWindowState = 'Solve'
            self.SolveLabel.show()
            self.SolveKeyBtn.show()
            self.SolveHelp.show()
            self.SolveStart.show()
            self.getSolve.show()
            self.ShowSolveLabel.show()

            self.KeyLabel.hide()
            MyDialog.SolveKeyList.hide()
            self.SolveAddKey.hide()
            self.SolveDeleteKey.hide()
            self.SolveDeleteAll.hide()




#--------------------------------------------------------------------------------
class subKey(QMainWindow):
    def __init__(self):
        QMainWindow.__init__(self)

        self.setWindowTitle("add Key")
        self.setWindowIcon(QIcon('images/Key.png'))
        self.resize(500, 200)
        self.statusBar().showMessage('Key')
        self.setMaximumSize(500,200)
        self.setMinimumSize(500, 200)

        self.KeyInput = QLineEdit(self)
        self.KeyInput.resize(450, 30)
        self.KeyInput.setFont(QFont('', 10))
        self.KeyInput.move(25, 30)

        self.ShowLabel = QLabel('↑여기에 원래 문자:바꿀 키, 키:바꿀 값 이런식으로 작성해주세요\n예: a:b,c:h,j:q 키:a,c,j 값:b,h,q\n∴만약 키 혹은 값 안에 문자열이 들어가면 에러가 일어납니다', self)
        self.ShowLabel.resize(450, 45)
        self.ShowLabel.move(25, 65)
        self.ShowLabel.setFont(QFont('', 10))

        self.finishButton = QPushButton('O K', self)
        self.finishButton.resize(100, 35)
        self.finishButton.move(340,120)
        self.finishButton.setFont(QFont('', 13))
        self.finishButton.clicked.connect(self.finished)

        self.show()

    def finished(self):
        word = self.KeyInput.text()
        state = 'key'
        thisKey = None
        thisValues = None
        wordFinish = 'no'
        outLoop = 'no'
        isError = 'no'
        if MyDialog.MainWindowState == 'LockKey':
            MyDialog.KeyArrayList.append({})
        elif MyDialog.MainWindowState == 'SolveKey':
            MyDialog.SolveKeyArrayList.append({})
        for a in word:
            if a != ':' and state == 'None':
                QMessageBox.information(self, 'error', '형식에 맞게 쓰지 않았습니다')
                if MyDialog.MainWindowState == 'LockKey':
                    del(MyDialog.KeyArrayList[len(MyDialog.KeyArrayList) - 1])
                elif MyDialog.MainWindowState == 'SolveKey':
                    del(MyDialog.SolveKeyArrayList[len(MyDialog.SolveKeyArrayList) - 1])
                outLoop = 'yes'

            if outLoop == 'yes':
                isError = 'yes'
                break

            if wordFinish == 'yes':
                wordFinish = 'no'
                if MyDialog.MainWindowState == 'LockKey':
                    MyDialog.KeyArrayList[len(MyDialog.KeyArrayList) - 1][thisKey] = thisValue
                elif MyDialog.MainWindowState == 'SolveKey':
                    MyDialog.SolveKeyArrayList[len(MyDialog.SolveKeyArrayList) - 1][thisKey] = thisValue
                thiskey = None
                thisvalues = None

            if state == 'key':
                state = 'None'
                thisKey = a
                continue

            if state == 'value':
                thisValue = a
                state = 'sleep'
                wordFinish = 'yes'
                continue

            if state == 'None':
                state = 'value'
                continue

            if state == 'sleep':
                state = 'key'
                continue
        if isError != 'yes':
            if MyDialog.MainWindowState == 'LockKey':
                MyDialog.KeyArrayList[len(MyDialog.KeyArrayList) - 1][thisKey] = thisValue
            elif MyDialog.MainWindowState == 'SolveKey':
                MyDialog.SolveKeyArrayList[len(MyDialog.SolveKeyArrayList) - 1][thisKey] = thisValue  
        
        if isError == 'yes':
            pass
        elif MyDialog.MainWindowState == 'LockKey':
            MyDialog.KeyList.addItem(word)
        elif MyDialog.MainWindowState== 'SolveKey':
            MyDialog.SolveKeyList.addItem(word)
        
        self.close()

#----------------------------------------------------------------

def main():
    app = QApplication(sys.argv)
    ex = MyDialog()
    sys.exit(app.exec_())

if __name__ == '__main__':
    main()
