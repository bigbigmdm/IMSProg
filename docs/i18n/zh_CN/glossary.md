# IMSProg 译本术语表

全书统一。界面术语（按钮、菜单项）与上游自带的 zh_CN 翻译对齐
（`IMSProg_programmer/language/chipProgrammer_zh_CN.ts` 等三个 .ts 文件，社区 Tian-HP 等翻译），
文档与软件中文界面用词一致，便于对照使用。个别上游译名语境不符时以本表为准并在备注注明。

## 操作与界面

| 英文 | 中文 | 备注 |
| --- | --- | --- |
| Read | 读取 | UI 按钮/操作 |
| Write | 写入 | |
| Erase | 擦除 | |
| Verify | 校验 | |
| Check erase | 检查擦除 | 菜单 `芯片 -> 检查擦除` |
| Detect | 检测 | 按钮，读 JEDEC 信息 |
| Chip scan | 芯片扫描 | |
| Auto | 自动 | `Auto` 按钮 |
| Stop | 停止 | |
| Operations | 操作 | 下拉框 |
| Buffer | 缓冲区 | |
| Hex editor | Hex 编辑器 | |
| Chip info | 芯片信息 | 菜单项，SFDP 与状态寄存器窗口 |
| Write registers | 写寄存器 | |
| Security registers | 安全寄存器 | 上游 UI 译作"安全登记册"，文档统一用"安全寄存器" |
| Status register | 状态寄存器 | |
| Bad block management | 坏块管理 | 菜单项；BBM table 译作坏块管理表 |
| Fill | 填充 | 测试阵列/用户代码 |
| Compare files | 比较文件 | |
| Checksum calculate | 计算校验和 | |
| Undo / Redo | 撤消 / 重做 | |
| Copy / Paste | 复制 / 粘贴 | |
| Find / Replace | 查找 / 替换 | Hex 编辑器 |
| Go to (address) | 转到（地址） | |
| Start address / Length | 起始地址 / 长度 | |
| Import from Intel HEX | 从英特尔 HEX 导入 | 菜单项，上游译名 |
| Export to Intel HEX | 导出为英特尔 HEX | 菜单项，上游译名 |
| Export to CSV format | 导出为 CSV 格式 | 编辑器菜单 |
| Import from CSV file | 从 CSV 文件导入 | 编辑器菜单 |
| Import selected rows to CSV format | 将选定行导入为 CSV 格式 | |
| Delete Rows | 删除行 | 编辑器菜单 |
| Add Row | 添加行 | 编辑器菜单 |
| Move Up / Move Down | 上移 / 下移 | 编辑器菜单 |
| Open / Save / Exit | 打开 / 保存 / 退出 | |
| Edit chip database | 编辑芯片数据库 | |
| Manufacture / Name | 制造商 / 名称 | 弹出菜单（芯片数据库字段） |
| Adapter | 适配器 | 转接板/适配器语境按行文 |
| Programmer | 编程器 | 硬件设备与软件模块名 IMSProg 除外 |

## 芯片与数据库

| 英文 | 中文 | 备注 |
| --- | --- | --- |
| chip | 芯片 | |
| chip database | 芯片数据库 | |
| chip programmer | 芯片编程器 | |
| chip database editor | 芯片数据库编辑器 | |
| chip updater | 芯片更新器 | |
| page (flash page) | 页 | 上游 UI 的"页面大小"是屏幕语境；芯片 page 译"页"，page size 译页大小 |
| sector | 扇区 | |
| block | 块 | |
| block size | 块大小 | |
| capacity | 容量 | |
| EEPROM / Flash | 不译 | |
| NOR Flash / NAND Flash | 不译 | |
| SPI / I2C / MicroWire | 不译 | 协议名 |
| DataFlash | 不译 | AT45DBxxx 系列名 |
| FeRAM | 不译 | |
| SFDP | 不译 | Serial Flash Discoverable Parameters，可附中文"串行闪存可发现参数" |
| JEDEC | 不译 | |
| BBM | 不译 | 坏块管理（Bad Block Management）缩写 |
| 芯片型号（24Cxx、25xx、W25Qxx、GD25Qxx…） | 原样保留 | 同产品名惯例 |
| 厂商名（GigaDevice、XM25…） | 原样保留 | 上游清单本身用英文/拼音 |

## 产品与专有名词（不译）

IMSProg、IMSProg_editor、IMSProg_database_update、CH341A/CH341B、CH347T、FT232H、
FH232H、Qt、CMake、Homebrew、Mac Ports、Debian、Ubuntu、Fedora、OpenSUSE、Arch AUR、
Intel HEX、CSV、Dat、QHexEdit2、SNANDer、libusb、libftdi、udev、systemd、GPL-3。