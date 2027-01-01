# Le Petit Prince · 小王子

**[下载 Windows x64 便携版](https://github.com/glorysensitives-oss/le-petit-prince/releases/latest)　·　[阅读说明](docs/阅读说明.txt)　·　[作品与署名](docs/作品说明.txt)　·　[许可范围](NOTICE.md)**

![小王子 · 游戏扉页](docs/title.png)

飞行员迫降在沙漠里，遇见了一个请他画羊的孩子。从献词到第二十七章，你可以跟着他的回忆，逐段对照法文和中文，也可以随时收起文字，听着音乐看一会儿画。

*Un roman visuel en français et en chinois. Changez de langue sans perdre votre place. Appuyez sur H pour regarder les illustrations.*

A French–Chinese kinetic novel built with Ren’Py. Extract the Windows x64 release to a writable folder on drive D and run PetitPrince.exe inside PetitPrince-1.0.2.

## 开始阅读

1. 在 Releases 中下载 **LePetitPrince-1.0.2-Windows-x64.zip**。预留至少 2 GB 解压空间。
2. 完整解压到 Windows 的 **D 盘**可写目录。当前启动器要求 D 盘，已包含运行环境。
3. 双击「开始阅读.cmd」。也可以打开 PetitPrince-1.0.2 文件夹，运行 PetitPrince.exe。

| 操作 | 效果 |
| --- | --- |
| 单击或空格 | 显示完整段落，再按一次翻页 |
| H | 隐藏文字赏画，再按一次回到原句 |
| 展开工具 | 切换法中双语、法语或中文，共用一枚书签 |
| 章节目录 → 查找法文原文 | 按词句或画页编号选读，保留正读位置 |

试试查找 **206.3**，重读玫瑰和毛毛虫的那一段。退出后请保留游戏目录内的 reader-data 文件夹。

## 修改与运行

仓库包含可编辑脚本、法中索引、图像、声音和字体。引擎随 Windows 包提供，版本为 Ren’Py 8.6.2.26112614。

在 D 盘新目录解压便携版作为开发副本。将仓库的 game 目录和 PetitPrince.py 覆盖到副本内的 PetitPrince-1.0.2 目录，保留 lib、renpy 和 PetitPrince.exe。在该目录的 PowerShell 中执行：

~~~powershell
.\PetitPrince.exe . lint
.\PetitPrince.exe
~~~

- [pages.rpy](game/pages.rpy) 记录正文。[reader63.json](game/reader63.json) 提供检索数据。修改时请同步段落标识与索引。
- [screens.rpy](game/screens.rpy) 和 [gui.rpy](game/gui.rpy) 负责界面。[素材清单](docs/素材表.csv) 列出了正式版文件及校验值。
- 欢迎通过 Issues 反馈错字或显示问题，请注明语言模式和画页编号。

原作 Antoine de Saint-Exupéry　·　游戏制作 ChatGPT & Junmin Yan

原创程序代码使用 [MIT](LICENSE)。文学文本、美术、声音、字体及第三方组件的许可另见 [NOTICE](NOTICE.md)。
