import os
import sys
import zipfile
import ssl
import urllib.request
from pathlib import Path
from tkinter import Tk, Button, Label, messagebox

# 你的公司 Mac ADB 下载地址（固定无需修改）
ADB_MAC_URL = "https://raw.githubusercontent.com/leoxufuck/platform-tools-MAC/main/platform-tools.zip"
VERSION = "Mac V1.0"
LANG = "zh"

# 安装路径
INSTALL_DIR = Path.home() / "ADB_Setup"

TEXT = {
    "zh": {
        "title": "ADB一键部署(Mac专属)",
        "install": "一键安装ADB环境",
        "downloading": "下载公司ADB包...",
        "unzip": "解压文件...",
        "set_path": "配置环境变量...",
        "success": "安装成功！\n重启终端即可使用 adb 命令",
        "error": "安装失败："
    }
}

# 下载文件
def download_file(url, save_path):
    ssl_context = ssl._create_unverified_context()
    headers = {"User-Agent": "Mozilla/5.0"}
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, context=ssl_context) as f, open(save_path, 'wb') as out:
        out.write(f.read())

# 解压
def unzip_file(zip_path, out_path):
    with zipfile.ZipFile(zip_path, 'r') as z:
        z.extractall(out_path)

# Mac 环境变量配置
def config_mac_adb(adb_path):
    adb_exec = adb_path / "adb"
    os.chmod(adb_exec, 0o755)
    path_str = str(adb_path)
    
    # 适配 zsh/bash
    shell_cfgs = [
        Path.home()/".zshrc",
        Path.home()/".bash_profile"
    ]
    for cfg in shell_cfgs:
        with open(cfg, "a") as f:
            f.write(f'\nexport PATH="{path_str}:$PATH"\n')

# 安装逻辑
def install():
    try:
        update_status("下载中...")
        INSTALL_DIR.mkdir(exist_ok=True)
        zip_file = INSTALL_DIR / "adb.zip"
        
        download_file(ADB_MAC_URL, zip_file)
        update_status("解压中...")
        unzip_file(zip_file, INSTALL_DIR)
        
        adb_path = INSTALL_DIR / "platform-tools"
        update_status("配置环境变量...")
        config_mac_adb(adb_path)
        
        os.remove(zip_file)
        messagebox.showinfo("完成", TEXT[LANG]["success"])
        root.quit()
    except Exception as e:
        messagebox.showerror("错误", TEXT[LANG]["error"]+str(e))

def update_status(msg):
    lbl.config(text=msg)
    root.update()

# 界面
root = Tk()
root.title("ADB安装工具")
root.geometry("400x200")
Button(root, text=TEXT[LANG]["install"], command=install, width=20, height=2).pack(pady=30)
lbl = Label(root, text="", font=("",12))
lbl.pack()
root.mainloop()