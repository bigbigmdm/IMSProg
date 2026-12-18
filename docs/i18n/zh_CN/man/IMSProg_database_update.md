# IMSProg_database_update（man 页）

> 译自 [IMSProg_database_update/other/IMSProg_database_update.1.gz](../../IMSProg_database_update/other/IMSProg_database_update.1.gz)（man 页补充翻译、非镜像）｜基线 commit `75490bda`（2026-12-15）｜2026-12-15 译｜[索引与约定](../INDEX.md)

## 名称

IMSProg_database_update —— IMSProg 编程器芯片数据库更新脚本。

## 概要

**IMSProg_database_update**

## 描述

IMSProg —— 基于 QT 的 GUI 应用 —— 用于 CH341a/CH347t/FT232h 设备的 I2C、MicroWire 与 SPI EEPROM/Flash 芯片编程器。IMSProg 是一个基于 QhexEdit2 与修改版 SNANDer 编程器的、面向 CH341A 设备的免费 EEPROM 编程工具。

IMSProg 由三个可执行模块组成：

1. IMSProg —— 芯片编程器本身。
2. IMSProg_editor —— 芯片数据库编辑器。
3. **IMSProg_database_update** —— 从外部 web 服务器在线更新芯片数据库。

IMSProg_database_update 使用 zenity 图形化 Gnome 工具。启动后，它把下载的数据库复制到 ~/.local/imsprog 文件夹。脚本随后显示升级前与升级后数据库中的芯片数量。

主页：https://antenna-dvb-t2.ru/IMSProg.php

GitHub：https://github.com/bigbigmdm/IMSProg

Launchpad：https://launchpad.net/~bigmdm/+archive/ubuntu/imsprog

## 选项

由于程序是图形界面的，你必须用 web 浏览器打开 HTML 手册来使用它。例如可以用下面的命令：

**firefox /usr/share/doc/imsprog/html/index.html**

## 作者

本 man 页由 Mikhail Medvedev 编写。允许在 GNU 通用公共许可证第 3 版的条款下复制、分发和/或修改本文档。

GNU 通用公共许可证的完整文本可以在 /usr/share/common-licenses/GPL-3 中找到。