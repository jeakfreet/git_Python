import tkinter

# ウィンドウの作成
root = tkinter.Tk()

#ウィンドウのタイトル
root.title('Window Practice')
#ウィンドウのアイコン画像
root.iconbitmap('icon.ico')
#ウィンドウの初期の縦横比
root.geometry('300x800')
#ウィンドウのサイズ変更可否設定
root.resizable(1,1)
#背景色
root.config(bg='red')

#サブウィンドウの作成
sub_window = tkinter.Toplevel()
sub_window.title('Second Window')
sub_window.config(bg='#123123')
sub_window.geometry('200x300+500+500')

# ウィンドウのループ処理（これを入れることでウィンドウを表示させることができる）
root.mainloop()