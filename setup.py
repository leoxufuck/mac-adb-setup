from setuptools import setup

APP = ['adb_setup.py']
OPTIONS = {
    'argv_emulation': True,
    'packages': ['tkinter'],
    'plist': {
        'CFBundleName': "ADB一键安装",
        'CFBundleVersion': "1.0",
    }
}

setup(
    app=APP,
    options={'py2app': OPTIONS},
    setup_requires=['py2app'],
)
