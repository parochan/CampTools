import tkinter as tk
from tkinter import ttk,filedialog
from config import APP_NAME,VERSION
from settings import load_settings,save_settings
cfg=load_settings()
def choose_folder(var):
    p=filedialog.askdirectory(initialdir=var.get())
    if p:
        var.set(p)
        cfg["download_folder"]=p
        save_settings(cfg)
def start_app():
    root=tk.Tk()
    root.title(f"{APP_NAME} Ver.{VERSION}")
    root.geometry(f'{cfg["window_width"]}x{cfg["window_height"]}')
    tk.Label(root,text="URL").pack(anchor="w",padx=10,pady=(10,0))
    url=tk.Entry(root,width=80)
    url.pack(fill="x",padx=10)
    tk.Label(root,text="保存先").pack(anchor="w",padx=10,pady=(10,0))
    f=tk.Frame(root); f.pack(fill="x",padx=10)
    folder=tk.StringVar(value=cfg["download_folder"])
    tk.Entry(f,textvariable=folder).pack(side="left",fill="x",expand=True)
    tk.Button(f,text="変更",command=lambda:choose_folder(folder)).pack(side="left",padx=5)
    pb=ttk.Progressbar(root,mode="determinate",maximum=100)
    pb.pack(fill="x",padx=10,pady=10)
    log=tk.Text(root,height=12)
    log.pack(fill="both",expand=True,padx=10,pady=(0,10))
    def run():
        pb["value"]=100
        log.insert("end","Ver0.4.0 GUI準備完了\n")
    tk.Button(root,text="開始",command=run).pack(pady=5)
    root.mainloop()
