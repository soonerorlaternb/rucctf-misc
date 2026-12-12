# Misc 第三课 · 流量分析

从[练习单](练习单.md)开始。整份下载可以在仓库首页选择 **Code → Download ZIP**，解压后打开 `lab03/`。

## 题目附件

本课的例题（D1–D7）和练习（P1–P6）都是《CTF那些事儿》第 1 章 1.2 节的随书例题，不放在公开仓库里，请使用课上发放的完整 `学生练习包.zip`。解压后，`题目附件/` 下每题一个文件夹。

D1《银行卡里的秘密》与第一课 4-2 用的是同一个流量包，可以直接从[第一课目录](../labs/04_zip_analysis_and_attacks/02_bank_card_bruteforce/)取。

## 工具

- [Wireshark 4.6.10（Windows 64 位）](https://www.wireshark.org/download/win64/all-versions/Wireshark-4.6.10-x64.exe)：课上发的练习包里有同一个安装包。本课只分析现成的流量文件，安装时 Npcap 那一页可以不勾。
- [流量还原器](流量还原器.html)下载后用 Edge 或 Chrome 打开，可离线使用。它能还原 USB 键盘按键、画出 USB 鼠标轨迹，也能把一列数字转成字符。
- [USB 键盘还原](usbkbd.py)和[USB 鼠标还原](usbmouse.py)是选学脚本，需要 Python 3。鼠标脚本还需要 Pillow（`pip install pillow`）。用法见脚本开头的注释。
- 还会用到前两课的 CyberChef、7-Zip 和 010 Editor。
