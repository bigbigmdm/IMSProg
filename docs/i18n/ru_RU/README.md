## IMSProg

[English](../../../README.md) | [简体中文](../zh_CN/README.md) | [Русский](README.md)

<img align="right" src="/img/mini_logo_IMSProg.svg">

* [Системные требования](#системные-требования)
* [Использование](#использование)
* [Список поддерживаемых микросхем](#список-поддерживаемых-микросхем)
* [Пакеты](#пакеты)
* [Журнал изменений](/docs/i18n/ru_RU/ChangeLog)
* [Структура проекта](#структура-проекта)
* [Формат базы данных микросхем](#формат-базы-данных-микросхем)
* [Лицензирование](#лицензирование)
* [Переводы](#переводы)


**IMSProg** — **программатор** микросхем **I**2C, **M**icroWire и **S**PI 
EEPROM/Flash — это программа для чтения и записи микросхем EEPROM с 
использованием устройств `CH341A programmer`, `CH347T programmer` и 
`FT232H v1.2 programmer`.

| CH341A/B v1.2 | CH341A v1.7| CH347T v1.0| CH347T v1.1| FT232H v1.2|
| :---:         | :---:      | :---:      | :---:      | :---:      |
| ![CH341A black](/img/ch341_black150.png)  ![CH341A green](/img/ch341_green150.png) | ![CH341A green](/img/ch341v1_7.png) |![CH347T v1.0](/img/ch347_150.png) |![CH347T v1.1](/img/ch347_v1_1_150.png) |![CH347T v1.1](/img/ft232h_150.png) |

IMSProg основан на hex-редакторе [QHexEdit2](https://github.com/Simsys/qhexedit2) 
и программаторе [SNANDer programmer](https://github.com/McMCCRU/SNANDer). Формат
базы данных микросхем основан на формате, используемом в программаторах EZP2019, 
EZP2020, EZP2023, Minpro I, XP866+. Внимание: формат не совпадает!

IMSProg — это набор инструментов:

1. IMSProg — программатор микросхем (основная часть).

2. IMSProg_editor — редактор базы данных микросхем.

3. IMSProg_database_update — обновление базы данных микросхем через внешний 
веб-сервер.

![CH341A EEPROM programmer](img/IMSProg_1.png)

![CH341A EEPROM programmer](img/IMSProg.png)

## Сборка проекта
```
git clone https://github.com/bigbigmdm/IMSProg.git && cd IMSProg
sudo ./build_all.sh
```

## Системные требования

### Linux

Для сборки необходимы:
- g++ or clang
- CMake
- libusb 1.0
- libftdi
- Qt5 or Qt6
- Qt5LinguistTools or Qt6LinguistTools
- pkgconf or pkg-config
- udev

В Debian и производных:

- для Qt5:

`sudo apt-get install cmake g++ libusb-1.0-0-dev qtbase5-dev qttools5-dev pkgconf
 libftdi1-dev`

- для Qt6:

`sudo apt-get install cmake g++ libusb-1.0-0-dev pkgconf qt6-base-dev 
qt6-tools-dev libftdi1-dev linguist-qt6 qt6-l10n-tools qt6-base-dev-tools 
qt6-tools-dev-tools`

В Debian >=13 и Ubuntu >=24.04:

`sudo apt-get install systemd-dev`

В более старых версиях:

`sudo apt-get install udev`

:information_source: Debian < 11 и Ubuntu < 20.04 не поддерживаются; возможно, 
программа не будет на них работать.

В Fedora и производных:

- для Qt5:

```
sudo dnf install cmake libusb libusb1 libusb1-devel qt5-qtbase-devel
sudo dnf install pkgconf-pkg-config qt5-linguist libftdi-devel
```

- для Qt6:

```
sudo dnf install cmake gcc-c++ libusb1-devel pkgconf-pkg-config qt6-qtbase-devel
sudo dnf install qt6-qttools-devel qt6-linguist libftdi-devel
```

В OpenSUSE и производных:

- для Qt5:

```
sudo zypper install cmake gcc-c++ libqt5-qtbase-devel
sudo zypper install libqt5-linguist-devel libusb-1_0-devel
sudo zypper install libftdi1-devel
```

- для Qt6:

```
sudo zypper install cmake gcc-c++ libqt6-qtbase-devel
sudo zypper install libqt6-linguist-devel libusb-1_0-devel
sudo zypper install libftdi1-devel
```

### macOS
При использовании Homebrew Xcode Command Line Tools устанавливаются по умолчанию;
 если нет, установите их вручную из терминала:

```
xcode-select --install
```

установите необходимые пакеты через brew:

```
brew install qt@6 libusb cmake pkgconf libftdi
```

если вы не используете скрипт [build_all.sh](../../../build_all.sh), убедитесь, 
что `libusb` находится в вашем `C_INCLUDE_PATH`

```
export C_INCLUDE_PATH=/usr/local/opt/libusb/include
```

## Использование:

Примечание: в macOS для сочетаний клавиш используйте CMD `⌘` вместо CTRL.

## Программатор микросхем

### Запуск
Может быть запущен из терминала командой
```
$ IMSProg
```

### Подключение
- Вставьте микросхему в соответствующее гнездо программатора CH341A. Микросхемы 
серий `24xxx` и `25xxx` должны вставляться напрямую, согласно маркировке на 
печатной плате программатора CH341A. Микросхемы серии `93xxx` должны вставляться
в `адаптер 93xxx`, а адаптер — в гнездо программатора с маркировкой `25xxx`. 
Микросхемы DataFlash серии `AT45DBxxx` должны устанавливаться в адаптер 
`SOP-8 DIP-8`, и этот адаптер следует вставлять в `адаптер 45xxx`. Адаптер 
`45xxx` должен быть установлен в гнездо программатора с маркировкой `25xxx`. 
Микросхемы SPI NAND Flash должны устанавливаться в адаптер `WSON-8 DIP-8`. Этот 
адаптер должен быть установлен в гнездо программатора с маркировкой `25xxx`.

> [!NOTE]
> *В текущей версии протокол MicroWire (93Cxx) не поддерживается программатором CH347.*
>
> *CH347T V1.1 — устройство с меньшей скоростью, чем CH347T V1.0.*

![Adapter](/img/93xxx_adapter.png)

- Если напряжение питания микросхемы составляет 1,8 вольта, её необходимо 
вставить в `адаптер 1,8 вольта`, а адаптер — в нужное гнездо программатора.

![Adapter](/img/1_8_adapter.png)

- Подключите программатор CH341A к USB-порту компьютера и запустите `IMSProg`.
- Вы можете подключать и отключать программатор (CH341A) от USB-порта в любое 
время, когда не выполняются основные операции (чтение, проверка и 
программирование).
- Подробнее об адаптерах — [здесь](https://github.com/bigbigmdm/Tools_for_CH341A_programmer?tab=readme-ov-file#Homemade-Chip-adapters).


### Выбор типа микросхемы
Выберите тип используемой микросхемы в выпадающем меню `Тип`: `SPI_FLASH` при 
использовании микросхем SPI NOR FLASH серии `25xxx`, `SPI_NAND` при 
использовании микросхем SPI NAND FLASH, `24_EEPROM` при использовании I2C EEPROM
серии `24xxx`, `93_EEPROM` при использовании MicroWire EEPROM серии `93xxx`, 
`45_EEPROM` при использовании микросхем DataFlash серии `AT45DBxxx`.
При использовании микросхем SPI NOR FLASH серии `25xxx` (пункт меню `Тип` -> 
`SPI_FLASH`), или микросхем SPI NAND FLASH (пункт меню `Тип` -> `SPI_NAND`), или
SPI FLASH серии `AT45DBxx` (пункт меню `Тип` -> `45_EEPROM`) кнопка `Поиск` 
будет доступна. При нажатии кнопки `Поиск`, или ![Detect](/img/test64.png), или 
`<Ctrl+D>` с микросхемы считывается информация JEDEC, и все параметры этой 
микросхемы загружаются из базы данных микросхем. Любой параметр (`Объем`, 
`Размер листа`, `Размер блока`, `Питание, В` и `4-byte адрес`) можно изменить 
вручную. Вы можете вручную ввести данные в выпадающие меню `Произв.` и 
`Название` — все остальные параметры будут автоматически загружены из базы 
данных микросхем.
При использовании микросхем серий `24xxx`, `93xxx`, `95xxx` или `25xxx` SPI 
EEPROM (не NOR FLASH и не NAND FLASH) необходимо вручную ввести данные в 
выпадающие меню `Произв.` и `Название` — все остальные параметры будут 
автоматически загружены из базы данных микросхем.

### Операции с файлами
- Кнопка ![Save](/img/save64.png) или `<Ctrl+S>` используется для сохранения 
буфера компьютера в файл.

- Кнопка ![Open](/img/open64.png) или `<Ctrl+O>` используется для загрузки файла
 в буфер компьютера.

- Кнопка ![SavePart](/img/saveBlock64.png) или `<Ctrl+Shift-S>` используется для
сохранения части буфера компьютера в файл (необходимо ввести начальный адрес и 
длину части). Эту операцию можно использовать при разбиении двоичного образа 
данных на части.

- Кнопка ![LoadPart](/img/loadBlock64.png) или `<Ctrl+Shift-O>` используется для
загрузки небольшого файла по определённому адресу в буфере. Фрагмент данных в 
буфере будет заменён новыми данными из файла.

- Кнопка ![Edit](/img/chipEdit64.png) или `<Ctrl+Q>` используется для вызова 
редактора базы данных микросхем.

- Пункт меню `Файл / Импорт из Intel HEX` используется для загрузки файла Intel 
HEX в буфер компьютера.

- Пункт меню `Файл / Экспорт в Intel HEX` используется для сохранения буфера 
компьютера в файл в формате Intel HEX.

### Основные операции программатора
- Нажатие `Считать` или ![Read](/img/read64.png) или `<Ctrl+R>` для чтения 
данных с микросхемы в буфер компьютера.

- Нажатие ![Write](/img/write64.png) или `<Ctrl+W>` для записи данных из буфера 
компьютера в микросхему.

- Нажатие ![Erase](/img/erase64.png) или `<Ctrl+E>` стирает все данные в 
микросхеме.

- Выбрав `Микросхема -> Контроль стирания` или нажав `<Ctrl+J>`, можно 
проверить, все ли данные корректно удалены из микросхемы.

- Нажатие кнопки ![Verify](/img/verify64.png) или `<Ctrl+T>` вызывает сравнение 
данных в микросхеме и в буфере компьютера.

Индикатор выполнения показывает прогресс операций чтения, стирания и проверки.

- Кнопка `Старт` используется для последовательного выполнения операций 
стирания, проверки стирания, записи и проверки. Если какая-либо из этих операций
 не нужна, можно снять соответствующий флажок.

- Клавиша ![Stop](/img/stop64.png) или `<Ctrl+I>` используется для 
принудительного прерывания операций чтения/записи/стирания/проверки микросхемы.

- Клавиша `i` показывает изображение подключения микросхемы к устройству CH341A.
- Пункт `Микросхема -> Информ. о МС` или `<Ctrl+P>` показывает регистр SFDP 
(Serial Flash Discoverable Parameter) и регистры статуса микросхем SPI NOR flash.

![SFDP](img/sfdp_unblock_en.png)

Если микросхема SPI NOR FLASH определяется нормально, но не читается (выдаёт 
сообщение `Ошибка чтения сектора 0`), то в окне `Информ. о МС` можно изменить 
биты `BP4` и `BP3` на ноль и нажать кнопку `Записать регистры`. Затем повторите 
операцию чтения микросхемы.

![SFDP](img/sfdp_unblock_en2.png)

Если микросхема SPI NOR FLASH читается ненадёжно (с разной контрольной суммой 
каждый раз) и в микросхеме доступен `Регистр статуса 2`, можно изменить биты 
`DRV0` и `DRV1` на ноль и нажать кнопку `Записать регистры`. Это увеличит 
мощность выходного каскада вывода `DO` микросхемы. Затем повторите операцию 
чтения микросхемы.

Для микросхем серий `25xxx`, `95xxx` и `45xxx`, имеющих только один регистр 
состояния, форма `Информ. о МС` выглядит следующим образом:

![SFDP](img/sr0_en.png)

Для микросхем `SPI NAND FLASH` форма `Информ. о МС` выглядит следующим образом:

![SFDP](img/sr_nand_en.png)

- Пункт `Микросхема -> Регистры безопасности` или `<Ctrl+U>` используется для 
работы с данными регистров безопасности `SPI NOR Flash` и `SPI NAND FLASH`. Эта 
форма позволяет читать, записывать, стирать, сохранять и загружать данные 
регистров безопасности с компьютера.

![Security registers](img/Security_registers_form.png)

Кнопки в нижней части формы (![Read](/img/read64.png), ![Erase](/img/erase64.png),
![Write](/img/write64.png), ![Open](/img/open64.png), ![Save](/img/save64.png)) 
выполняют функцию, аналогичную верхним кнопкам на главной форме. Выпадающее меню 
`Номер регистра безопасности:` позволяет выбрать один из допустимых регистров 
текущей микросхемы для операции. Регистры безопасности могут быть заблокированы 
для записи навсегда. Если вы хотите узнать об этом, см. пункт 
`Микросхема -> Информ. о МС` или <Ctrl+P>, поля данных в `LB3`, `LB2` и `LB1` в 
`Регистр статуса 1`. Подробную информацию см. в техническом описании (datasheet)
вашей микросхемы.
Для микросхем NAND FLASH можно сканировать повреждённые блоки, используя 
`Микросхема -> Управлен. плохими блоками` или клавишу `<Ctrl+B>`.

![Bad block scan](img/bbm_chip_scan_en.png)

Для этих микросхем в этом меню также можно изменить параметры стирания и записи.

![Bad block scan](img/bbm_settings_en.png)

> [!NOTE]
> *В этой версии IMSProg повреждённые блоки не пропускаются при выполнении 
функций `Проверить` и `Контроль стирания` для микросхем NAND Flash. Если ваша 
микросхема содержит повреждённые блоки, пожалуйста, не используйте эти функции.*

### Операции с буфером (hex-редактор)
Шестнадцатеричный редактор микросхем (правая часть экрана) используется для 
отображения и изменения данных буфера.

Он содержит следующие элементы управления: ![Undo](/img/undo64.png) отменить, ![Redo](/img/redo64.png) повторить и ![Search](/img/hexsearch64.png) 
поиск/замена. Клавиша `[Ctrl+A]` используется для обновления контрольной суммы 
CRC24. Клавиша `[Ctrl+G]` используется для перемещения курсора на введённый 
адрес. Клавиша `[Ctrl+L]` используется для заполнения буфера hex-редактора 
специальным тестовым массивом. Клавиша `[Ctrl+K]` используется для заполнения 
буфера hex-редактора пользовательским кодом. Клавиша `[Ctrl+M]` используется для
сравнения результатов последней и предпоследней операций чтения микросхемы или 
открытия файла.

![compare](img/compare_files_en.png)

### Тип программатора
Пункт `Программатор` используется для изменения типа программатора.

### List of hotkeys:

| Hotkey |       Function                                            |
| :---   |       :---                                                |
| Ctrl+A | Вычисление контрольной суммы (шестнадцатеричный редактор) |
| Ctrl+B | Управление поврежденными блоками для микросхем NAND       |
| Ctrl+C | Копировать выделенные байты (шестнадцатеричный редактор)  |
| Ctrl+D | Определить микросхему                                     |
| Ctrl+E | Стереть микросхему                                        |
| Ctrl+F | Найти/заменить (шестнадцатеричный редактор)               |
| Ctrl+G | Перейти по адресу (шестнадцатеричный редактор)            |
| Chrl+H | О IMSProg                                                 |
| Ctrl+I | Принудительная остановка операций с микросхемой           |
| Ctrl+J | Проверка стирания микросхемы                              |
| Ctrl+K | Заполнить кодом (шестнадцатеричный редактор)              |
| Ctrl+L | Заполнить тестовым массивом (шестнадцатеричный редактор)  |
| Ctrl+M | Сравнить файлы (шестнадцатеричный редактор)               |
| Ctrl+N | Редактировать базу данных микросхем                       |
| Ctrl+O | Открыть файл                                              |
| Ctrl+P | Информация о микросхеме (SFDP + регистры статуса)         |
| Ctrl+Q | Выход                                                     |
| Ctrl+R | Считать микросхему                                        |
| Ctrl+S | Сохранить файл                                            |
| Ctrl+T | Проверить микросхему                                      |
| Ctrl+U | Работа с регистрами безопасности                          |
| Ctrl+V | Вставить выделенные байты (шестнадцатеричный редактор)    |
| Ctrl+W | Записать микросхему                                       |
| Ctrl+X | Выход                                                     |
| Ctrl+Y | Повторить операцию (шестнадцатеричный редактор)           |
| Ctrl+Z | Отменить операцию (шестнадцатеричный редактор)            |

## Редактор базы данных микросхем

![Chip editor](img/chip_editor_eng.png)

Редактор базы микросхем — IMSProg_editor — это отдельная программа, которую 
можно запустить из меню `Разработка` или из программы IMSProg, нажав на 
![Edit](/img/chipEdit64.png).

Все операции в редакторе становятся доступны только после загрузки файла базы 
микросхем с расширением .Dat.

Меню `Файл`.

- `Открыть` или `[Ctrl+O]` или ![open](/img/open.png) позволяет загрузить 
файл данных.
- `Сохранить` или `[Ctrl+S]` или ![save](/img/save.png) сохраняет таблицу 
параметров микросхем в файл базы данных.
- `Выход` или `[Ctrl+X]` или ![exit](/img/exit.png) — выход из редактора.
- `Экспрорт в CSV формат` или `[Ctrl+X]` или ![export](/img/tocsv.png) позволяет
выгрузить данные о микросхемах в формате CSV для дальнейшей обработки табличными
программами — LibreOffice Calc, OpenOffice Calc, Google Tables и т.д.
- `Импорт из CSV файла` или `[Ctrl+Shift+X]` или ![import](/img/import.png) — 
загружает таблицу в формате CSV и добавляет данные из неё к существующим данным 
в таблице.

Меню `Редактировать`.

- `Удалить строки` или `Del` или ![delete](/img/del.png) — удаляет одну или 
несколько строк.
- `Добавить строку` или `Ins` или ![add](/img/plus.png) — добавляет строку ниже 
выбранной и копирует все данные из выбранной строки в новую.
- `Переместить вверх` или `[Ctrl+Up]` или ![up](/img/undo.png) — перемещает 
выбранную строку вверх.
- `Переместить вниз` или `[Ctrl+Down]` или ![down](/img/redo.png) — перемещает 
выбранную строку вниз.
- `Экспорт выделенных строк в файл в CSV формате` или ![import](/img/import.png)
 — сохраняет выбранные строки в CSV-файл.

Последнюю версию файла базы данных микросхем можно скачать с этой страницы в 
форматах .Dat и .csv.

## Обновление базы микросхем

После запуска приложения IMSProg_database_update загруженная база данных 
копируется в папку ~/.local/share/imsprog. Затем программа отображает количество
 микросхем в базе данных до и после обновления.

## Список поддерживаемых микросхем

### I2C EEPROM
24C01, 24C02, 24C04, 24C08, 24C16, 24C32, 24C64, 24C128, 24C256, 24C512,
24LC515*, 24C1024, 24LC1025*, 24M02

> [!NOTE]
> *Для 24LC515 и 24LC1025: вывод 3 должен быть отключён от вывода земли и 
подключён к выводу VCC через резистор 4,7 кОм.*

### I2C FeRAM
- RAMXEED

MB85RC04, MB85RC16, MBRC64, MB85RC128, MB85RC256, MB85RC512, MB85RC1MT

- RAMTRON

FM24C04A, FM24C16A, FM24C32A, FM24C64A, FM24C128, FM24C256, FM24C512, FM24CL04A,
FM24CL16A, FM24CL32A, FM24CL64A


### MicroWire EEPROM (только для программатора CH341A и FT232H)
93C46, 93C56, 93C66, 93C76, 93C86

### Serial SPI Bus EEPROM
- ST

M95010, M95020, M95040, M95080, M95160, M95320, M95640, M95128, M95256, M95512,
M95M01, M95M02

- ATMEL

AT25010, AT25020, AT25040, AT25080, AT25160, AT25320, AT25640, AT25128, AT25256,
AT25F512, AT25F1024, AT25F2048, AT25F4096

- MICROCHIP

25AA010, 25AA020, 25AA040, 25AA080, 25AA160, 25AA320, 25AA640, 25AA128, 25AA256,
25AAF512, 25AAF1024, 25LC010, 25LC020, 25LC040, 25LC080, 25LC160, 25LC320,
25LC640, 25LC128, 25LC256, 25LC512, 25LC1024

- ONSEMI

CAT25C01, CAT25C02, CAT25C04, CAT25C08, CAT25C16, CAT25C32, CAT25C64, CAT25C128,
CAT25C256, CAT25C512

### Serial SPI Bus FeRAM
- RAMXEED

MB85RS16N, MB85RD16LX, MB85RS64VY, MB85RS64V, MB85RS128TY, MB85RS128B,
MB85RS256TY, MB85RS256LYA, MB85RS256B, MB85RS512TY, MB85RS512LY, MS85RS1MLY,
MB85RS1MT, MB85RS2MTY, MB85RS2MLY, MB85RS4MTY, MB85RS4MLY

### DataFlash 45xx
- ATMEL

AT45DB011, AT45DB021, AT45DB041, AT45DB081, AT45DB161, AT45DB321

- ADESTO

AT45DB011, AT45DB021, AT45DB041, AT45DB081, AT45DB161, AT45DB321, AT45DB641

### SPI NOR Flash
- SPANSION

FL016AIF, S25FL016P, S25FL032P, FL064AIF, S25FL064P, S25FL256S, S25FL128P,
S25FL129P, S25FL204K, S25FL208K, S25FL116K, S25FL132K, S25FL164K

- XTX

XT25F02E, XT25F04D, XT25F08B, XT25F16B, XT25F32F, XT25F64F, XT25F128F,
XT25F256B, XT25W02E, XT25W04D, XT25Q08D(1.8V), XT25Q16D(1.8V), XT25Q64D(1.8V),
XT25F128D(1.8V)

- ACE

ACE25AC512G, ACE25AC100G, ACE25AC200G, ACE25AC400G

- EON

EN25B10T, EN25B20T, EN25B40T, EN25B80T, EN25B16T, EN25B32T, EN25B64T, EN25P64,
EN25Q40A, EN25Q80B, EN25Q16, EN25Q32C, EN25Q64, EN25Q128, EN25F10A, EN25F20A,
EN25F40, EN25F80, EN25F16, EN25F32, EN25S10A(1.8V), EN25S20A(1.8V),
EN25S40A(1.8V), EN25S80B(1.8V), EN25S16B(1.8V), EN25S64A(1.8V), EN25QE16A,
EN25QE32A, EN25E10A, EN25E40A, EN25SE16A(1.8V), EN25SE32A(1.8V), EN25T80,
EN25T16, EN25QA32B, EN25QA64A, EN25QA128A, EN25QW16A, EN25QW32A, EN25QH16,
EN25QH32B, EN25QH64A, EN25QH128A, EN25Q256, EN25QX64A, EN25QX128A, EN25QX256A,
EN25QY256A, EN25SX64A(1.8V), EN25SX128A(1.8V)

- ATMEL

AT25LS321(1.8V), AT25LS128A(1.8V), AT25LS641(1.8V), AT26DF161, AT25DF321,
AT25DF641

- MICRON

M25P10, M25P20, M25P40, M25P80, M25P016, M25P32, M25P64, M25P128, N25Q032A,
N25Q064A, MT25QL64AB, N25Q128A, MT25QL128AB, N25Q256A, MT25QL256AB, MT25QL512AB,
N25Q032A(1.8V), N25Q064A(1.8V), MT25QU64AB(1.8V), N25Q128A(1.8V),
MT25QU128AB(1.8V), MT25QU256AB(1.8V), MT25QU512AB(1.8V)

- XMC

XM25QH10B, XM25QH20B, XM25QH40B, XM25QH80B, XM25QH16C, XM25QH32B, XM25QH64C,
XM25QH128C, XM25QH256C, XM25QH512C, XM25LU64C(1.8V), XM25LU128C(1.8V),
XM25QU256C(1.8V), XM25QU512C(1.8V), XM25QW16C, XM25QW32C, XM25QW64C, XM25QW128C,
XM25QW256C, XM25QW512C, XM25QU41B(1.8V), XM25QU80B(1.8V), XM25QU16C(1.8V),
XM25LU32C(1.8V), XM25QH32A, XM25QH64A, XM25QH128A

- AMIC

AT25L05P, A25L10PU, A25L20PU, A25L40PU, A25L80PU, A25L16PU, A25L10PT, A25L20PT,
A25L40PT, A25L80PT, A25L16PT, A25L010, A25L020, A25L040, A25L040, A25L080,
A25L016, A25L032, A25LQ080, A25LQ16, A25LQ32, A25LQ64

- EXCELSEMI

ES25P10, ES25P20, ES25P40, ES25P80, ES25P16, ES25P32, ES25M40A, ES25M80A,
ES25M16A

- DOUQI

DQ25Q64AS

- Zbit

ZB25LD10A(1.8V), ZB25LD20A(1.8V), ZB25LD40B(1.8V), ZB25LD80(1.8V), ZB25D10A,
ZB25D20A, ZB25D40B, ZB25D80B, ZB25VQ16, ZB25VQ32, ZB25VQ64, ZB25VQ128,
ZB25LQ16(1.8V), ZB25LQ32(1.8V), ZB25LQ64(1.8V), ZB25LQ128(1.8V), ZB25VQ20A,
ZB25VQ40A, ZB25VQ80A, ZB25VQ16A, ZD25D20, ZD25D40, ZD25D80

- ONSemi

LE25U20AMB, LE25U40CMC

- Boya

BY25Q05AW, BY25Q10AW, BY25Q20BL(1.8V), BY25Q40BL, BY25Q80AW(1.8V),
BY25Q16BL(1.8V), BY25D05AS, BY25D10AS, BY25D20AS, BY25D40AS, BY25Q80BS,
BY25Q16BS, BY25Q32BS, BY25Q64AS, BY25Q128AS, BY25Q256ES, BY25Q10AL(1.8V),
BY25Q20AL(1.8V), BY25Q40AL(1.8V), BY25Q32AL(1.8V), BY25Q64AL(1.8V),
BY25Q128EL(1.8V)

- PFLASH

Pm25LQ512B, Pm25LQ010B, Pm25LD020, Pm25LQ020B, PM25LQ016, PM25LQ032, PM25LQ064,
PM25LQ128, Pm25LV010, Pm25LV020, Pm25LQ040B, Pm25LV040

- Puya

P25Q06H, P25Q40H, PY25Q128HA, PY25Q256HB, PY25Q512HB, P25Q11H, P25Q21H, P25Q10H,
P25Q20H, P25Q80H, P25Q16H, P25Q32H, P25Q64H, P25Q128H

- ESMT

F25L004A, F25L008A, F25L016, F25L032, F25L064, F25L16QA, F25L32QA, F25L64QA

- ISSI

IS25WQ020(1.8V), IS25WQ040(1.8V), IS25WQ080(1.8V), IS25LQ010, IS25LQ020,
IS25LP040E, IS25LP080D, IS25LP016D, IS25LP032D, IS25LP064D, IS25LP128F,
IS25LP256D, IS25LP512D, IS25WP512E(1.8V), IS25WP010E(1.8V), IS25WP020E(1.8V),
IS25WP040D(1.8V), IS25WP080D(1.8V), IS25WP016D(1.8V), IS25WP032D(1.8V),
IS25WP064D(1.8V), IS25WP128F(1.8V), IS25WP256D(1.8V), IS25WP512D(1.8V)

- Fudan

FM25W02, FM25W04, FM25W16, FM25W32, FM25W64, FM25W128, FM25F005, FM25F01B,
FM25F02A, FM25F04A, FM25Q04, FM25Q08, FM25Q16, FS25Q32, FS25Q64, FS25Q128

- Zetta

ZD25Q64B, ZD25LQ128(1.8V), ZD25LQ64(1.8V), ZD25WD20B, ZD25WD40B, ZD25Q80C,
ZD25Q16B, ZD25Q32C

- PCT

PCT25VF016B, PCT25VF032B, PCT25VF064C, PCT25VF020B, PCT25VF040B, PCT25VF080B,
PCT26VF016, PCT26VF032, PCT25VF010A

- MXIC

MX25L512E, MX25L1006E, MX25L2005, MX25L4005A, MX25L8005M, MX25L1605D,
MX25L3205D, MX25L6405D, MX25L12805D, MX25L25635E, MX25L51245G, MX25L5121E,
MX25L1021E, MX25L1633E, MX25L1635E, MX25U5121E(1.8V), MX25U1001E(1.8V),
MX25U2035F(1.8V), MX25U4035F(1.8V), MX25U80356(1.8V), MX25U1632F(1.8V),
MX25U3232F(1.8V), MX25U6432F(1.8V), MX25U12832F(1.8V), MX25U25643G(1.8V),
MX25U51245G(1.8V), MX25L1655D, MX25L6455E, MX25L12855E, MX25L25655E, MX25R1035F,
MX25R2035F, MX25R4035F, MX25R8035F, MX25R1635F, MX25R3235F, MX25R6435F,
MX25L3225D, MX25L3255D

- Giantec

GT25D05C, GT25D10C, GT25D20C, GT25Q40C, GT25D05E, GT25D10E, GT25D20E, GT25Q80A,
GT25Q16A, GT25Q32A-H, GT25Q64A-S

- GigaDevice

GD25F40, GD25F80, GD25D40, GD25D80, GD25D05C, GD25D10C, GD25Q20C, GD25Q40C,
GD25Q80C, GD25Q16C, GD25Q32, GD25Q64CSIG, GD25Q128CSIG, GD25Q256CSIG, GD25VQ21B,
GD25VQ40C, GD25VQ80C, GD25VQ16C, GD25LD05C(1.8V), GD25LD10C(1.8V),
GD25LD20C(1.8V), GD25LD40C(1.8V), GD25LQ80C, GD25LQ16C, GD25LQ32E,
GD25LQ64E(1.8V), GD25LQ128(1.8V), GD25LQ256D(1.8V), GD25WD05C, GD25WD10C,
GD25WD20E, GD25WD40E, GD25WD80C, GD25WQ20E, GD25WQ40E, GD25WQ80E, GD25WQ16E,
GD25WQ32E, GD25WQ64E, GD25WQ128E, GD25WB256E, GD25LB512ME(1.8V), YC25Q128

- Nantronix

N25S80, N25S32

- PARAGON

PN25F08, PN25F16, PN25F32, PN25F64, PN25F128

- DOSILICON

DS25Q64A, DS25Q4AA, DS25M4CB, DS25M64E, DS25M4AE, DS25M4AB, DS25M4BA

- WINBOND

W25P80, W25P16, W25P32, W25P64, W25X05, W25X10, W25X20, W25X40, W25X80, W25X16,
W25X32VS, W25X64, W25Q05CL, W25Q10Cl, W25Q20CL, W25Q40BV, W25Q80BL, W25Q16DV,
W25Q32BV, W25Q64BV, W25Q128BV, W25Q256FV, W25Q20BW(1.8V), W25Q80,
W25Q10EW(1.8V), W25Q20EW(1.8V), W25Q40EW(1.8V), W25Q80EW(1.8V), W25Q16JW(1.8V),
W25Q32FW(1.8V), W25Q64DW(1.8V), W25Q128FW(1.8V), W25Q256JW(1.8V),
W25M512JW(1.8V), W25Q512JV, W25M512JV, W25Q32JW(1.8V)

- Fidelix

FM25Q04A, FM25Q08A, FM25Q16A, FM25Q32A, FM25Q64A, FM25Q128A, FM25M04A(1.8V),
FM25M08A(1.8V), FM25M16A(1.8V), FM25M32A(1.8V), FM25M64A(1.8V), FM25M4AA(1.8V)

- UCUNDATA (UCUN Technology)

UC25HQ05, UC25HQ10, UC25HQ20, UC25HQ40, UC25HQ80, UC25HQ16, UC25HQ32, UC25HQ64,
UC25IQ128

### SPI NAND Flash

- ESMT

F50L2G41XA, F50L1G41LB(2M), F50L512M41A, F50L4G41XB

- MICRON

MT29F4G01ABBFD12, MT29F4G01ABAFD12, MX35LF1G24AD-Z41, MX35LF2G24AD-Z41

- MXIC

MX35LF4G24AD-Z41, MX35LF2G24AD-Z418, MX35LF4G24AD-Z418, MX35LF1GE4AB,
MX35UF1G24AD-Z4I, MX35UF2G24AD-Z4I, MX35UF4G24AD-Z4I, MX35UF2G24AD-Z4I8,
MX35UF4G24AD-Z4I8, MX35UF1G14AC, MX35UF2G14AC, MX35UF1GE4AC, MX35UF2GE4AC,
MX35UF1GE4AD, MX35UF2GE4AD, MX35UF4GE4AD, MX35LF2GE4AD, MX35LF4GE4AD

- WINBOND

W25N512GW, W25N512GV, W25N01KW, W25N01KV, W25N01JW, W25N01GW, W25N01GV,
W25N02KW, W25N02KV, W25N02JW, W25N04LW, W25N04KW, W25N04KV

- XTX

XT26G01C, XT26G01A, XT26G01D, XT26G11C, XT26G11D, XT26Q01D, XT26G02D, XT26G02C,
XT26G12D-B, XT26Q02D, XT26Q04D
XTX	XT26Q14D

- Dosilicon

DS35Q12B, DS35M12B, DS35Q12C, DS35M12C, DS35Q1GA, DS35M1GA, DS35Q1GB, DS35M1GB,
DS35Q2GA, DS35M2GA, DS35Q2GB, DS35M2GB, DS35Q2GBS, DS35M2GBS, DS35Q4GM,
DS35Q4GM, DS35Q4GB, DS35M4GB

- ZETTA

ZD35Q1GC-IB

- FORESEE

F35SQA001G, F35SQB004G, F35SQA512M, F35UQA002G, F35SQA002G, GD5F1GQ5UExxG

- GigaDevice

GD5F1GQ5RExxG, GD5F1GM7UExxG, GD5F1GM7RExxG, GD5F1GM9UExxG, GD5F1GM9RExxG,
GD5F1GQ4UFxxG, GD5F1GQ4RFxxG, GD5F1GQ4UAxxG, GD5F2GQ5UExxG, GD5F2GQ5RExxG,
GD5F2GM7UExxG, GD5F2GM7RExxG, GD5F4GQ6UExxG, GD5F4GQ6RExxG, GD5F4GM8UExxG,
GD5F4GM8RExxG, GD5F1GQ4UExxG, GD5F1GQ4RExxG, GD5F1GQ4UFxxS, GD5F1GQ4RFxxS,
GD5F2GQ4UExxG, GD5F2GQ4RExxG

Последнюю версию базы данных микросхем можно найти
 [здесь](https://antenna-dvb-t2.ru/dl_all/IMSProg.Dat).
Вы можете скачать её и скопировать в папку ~/.local/share/imsprog:

`cp IMSProg.Dat ~/.local/share/imsprog`

## Пакеты
- Ведётся работа по добавлению IMSProg в официальный `Debian` 
(и репозитории производных)

Для некоторых версий Ubuntu можно использовать этот PPA, добавив 
`ppa:bigmdm/imsprog` в источники программ вашей системы.

```
sudo add-apt-repository ppa:bigmdm/imsprog
sudo apt update
sudo apt install imsprog
```
Также возможно вручную собрать deb-пакет, используя ветку `debian/latest`.

- Для некоторых версий Fedora можно использовать официальные репозитории.
```
sudo dnf install imsprog
```

- Для некоторых версий OpenSUSE можно использовать репозиторий `electronics`.
```
sudo zypper install IMSProg
```

- Для установки на MacOS с помощью `Homebrew` выполните следующие команды:
```
brew tap bigbigmdm/imsprog
brew trust bigbigmdm/imsprog
brew install --cask imsprog
```
Подробнее см. [это](https://github.com/bigbigmdm/homebrew-imsprog) руководство.

- Для установки на MacOS с помощью `Mac Ports` выполните следующие команды:
```
sudo port selfupdate
sudo port install imsprog
```

- Установите IMSProg в Windows с помощью WinGet

  ```powershell
  winget install Anime4000.IMSProg
  ```

<a href="https://repology.org/project/imsprog/versions">
    <img src="https://repology.org/badge/vertical-allrepos/imsprog.svg" alt="Packaging status" align="right">
</a>

- `RPM-пакет` от [Red Soft](https://redos.red-soft.ru/) можно скачать [здесь](http://repo.red-soft.ru/redos/7.3/x86_64/updates/)
- `RPM-пакет` от [ALT Linux](https://packages.altlinux.org/en/sisyphus/srpms/IMSProg/)
- `RPM-пакет` от [ROSA Linux](https://mirror.rosalinux.ru/rosa/rosa2021.1/repository/x86_64/contrib/release/)
- `ARCH AUR repository` от [kjkent](https://github.com/kjkent) находится [здесь](https://aur.archlinux.org/packages/imsprog)
- Пакет для `openSUSE` находится [здесь](https://software.opensuse.org/package/IMSProg?search_term=imsprog)
- Пакет для `Debian` находится [здесь](https://tracker.debian.org/pkg/imsprog)
- Релиз для Windows от [Anime4000](https://github.com/Anime4000) находится [здесь](https://github.com/Anime4000/IMSProg/releases/latest)


## Структура проекта

```
IMSProg _files_							          _folder_
================================================================================
IMSProg                                                  /usr/bin
IMSProg_editor                                           /usr/bin
IMSProg_database_update                                  /usr/bin

IMSProg_programmer/database/IMSProg.Dat                  /usr/share/imsprog
                                                         ~/.local/share/imsprog

IMSProg_programmer/other/71-CH341.rules                  /lib/udev/rules.d

IMSProg_programmer/other/index.html                      /usr/share//doc/imsprog/html

IMSProg_programmer/language/chipProgrammer_ru_RU.qm      /usr/share/imsprog
IMSProg_programmer/language/chipProgrammer_es_ES.qm      /usr/share/imsprog
IMSProg_programmer/language/chipProgrammer_de_DE.qm      /usr/share/imsprog
IMSProg_programmer/language/chipProgrammer_zH_CN.qm      /usr/share/imsprog
IMSProg_programmer/language/chipProgrammer_uk_UA.qm      /usr/share/imsprog
IMSProg_programmer/language/chipProgrammer_hu_HU.qm      /usr/share/imsprog
IMSProg_programmer/language/chipProgrammer_pt_BR.qm      /usr/share/imsprog

IMSProg_editor/language/chipEditor_ru_RU.qm              /usr/share/imsprog
IMSProg_editor/language/chipEditor_de_DE.qm              /usr/share/imsprog
IMSProg_editor/language/chipEditor_es_ES.qm              /usr/share/imsprog
IMSProg_editor/language/chipEditor_zh_CN.qm              /usr/share/imsprog
IMSProg_editor/language/chipEditor_uk_UA.qm              /usr/share/imsprog
IMSProg_editor/language/chipEditor_hu_HU.qm              /usr/share/imsprog
IMSProg_editor/language/chipEditor_pt_BR.qm              /usr/share/imsprog

IMSProg_database_update/language/chipUpdater_ru_RU.qm    /usr/share/imsprog
IMSProg_database_update/language/chipUpdater_de_DE.qm    /usr/share/imsprog
IMSProg_database_update/language/chipUpdater_es_ES.qm    /usr/share/imsprog
IMSProg_database_update/language/chipUpdater_zh_CN.qm    /usr/share/imsprog
IMSProg_database_update/language/chipUpdater_zh_TW.qm    /usr/share/imsprog
IMSProg_database_update/language/chipUpdater_uk_UA.qm    /usr/share/imsprog
IMSProg_database_update/language/chipUpdater_hu_HU.qm    /usr/share/imsprog
IMSProg_database_update/language/chipUpdater_pt_BR.qm    /usr/share/imsprog

IMSProg_programmer/other/io.github.bigbigmdm.imsprog.desktop /usr/share/applications
IMSProg_editor/other/io.github.bigbigmdm.imsprog.editor.desktop /usr/share/applications
IMSProg_database_update/other/io.github.bigbigmdm.imsprog.database_update.desktop /usr/share/applications

IMSProg_editor/other/IMSProg_editor.1.gz                   /usr/share/man/man1
IMSProg_programmer/other/IMSProg.1.gz                      /usr/share/man/man1
IMSProg_database_update/other/IMSProg_database_update.1.gz /usr/share/man/man1

IMSProg_programmer/img/icons/{resolution}/io.github.bigbigmdm.imsprog.png /usr/share/icons/hicolor/${SIZE}/apps
IMSProg_database_update/img/icons/io.github.bigbigmdm.imsprog.database_update.png /usr/share/icons/hicolor/${SIZE}/apps
IMSProg_editor/img/icons/io.github.bigbigmdm.imsprog.editor.png /usr/share/icons/hicolor/${SIZE}/apps

IMSProg_programmer/other/io.github.bigbigmdm.imsprog.metainfo.xml /usr/share/metainfo
IMSProg_editor/other/io.github.bigbigmdm.imsprog.editor.metainfo.xml /usr/share/metainfo
IMSProg_database_update/other/io.github.bigbigmdm.imsprog.database_update.metainfo.xml /usr/share/metainfo

```
## Формат базы данных микросхем

Структура файла IMSProg.Dat:

Длина строки микросхемы: 0x44 (68) байт;

```
offset	 Size   Value
00 -     2F     ASCII Chip type, Name and Manufacture, 0x00 filling
30        1     NOR FLASH Chip Size code   / 0x00 - other chips
31        1     NOR FLASH Chip ID Code     / 0x00 - other chips
32        1     NOR FLASH Manufacture code / 0x00 - other chips
33              0x00
34        4     Chip Size
35 	
36 	  
37
38        2     Sector size
39
3A        1     Binary chip type:
                - 0x00 - SPI NOR FLASH
                - 0x01 - 24xxx I2C
                - 0x02 - 93xxx MicroWire
                - 0x03 - 25xxx SPI EEPROM
                - 0x04 - 95xxx ST SPI EEPROM
                - 0x05 - AT45DBxxx SPI EEPROM
3B        1     Algorithm code number:
                - SPI NOR Flash always 0x00
                - I2C (24xxx) 0x?1 - address size 1 byte
                - I2C (24xxx) 0x?2 - address size 2 bytes
                - I2C (24xxx) 0x?A - address size 2 bytes, for 24LC1025
                - I2C (24xxx) 0x?E - address size 2 bytes, for 24LC515
                - I2C (24xxx) 0x1? - address mask 1
                - I2C (24xxx) 0x3? - address mask 3
                - I2C (24xxx) 0x7? - address mask 7
                - MicroWire (93xxx) - 0x1? - organisation 16 bit
                - MicroWire (93xxx) - 0x0? - organisation 8 bit
                - MicroWire (93xxx) - 0x?7 -  7 bit address number
                - MicroWire (93xxx) - 0x?9 -  9 bit address number
                - MicroWire (93xxx) - 0x?A - 10 bit address number
                - MicroWire (93xxx) - 0x?B - 11 bit address number
                - 95xxx ST SPI EEPROM - 0x01 - 8 bit address
                - 95xxx ST SPI EEPROM - 0x02 - 16 bit address
                - 25xxx SPI EEPROM  - 0x?0 - 8 bit address
                - 25xxx SPI EEPROM  - 0x?1 - 16 bit address
                - 25xxx SPI EEPROM  - 0x?2 - 24 bit address
                - 25xxx SPI EEPROM  - 0x0? - fill erasing
                - 25xxx SPI EEPROM  - 0x1? - The third bit of the command is used for the high bit of the address
                - 25xxx SPI EEPROM  - 0x2? - erasing with use CHIP  FULL ERASE command
                - 45xxx SPI EEPROM  - 0x0? - ATMEL command pattern
                - 45xxx SPI EEPROM  - 0x1? - ADESTO command pattern
                - 45xxx SPI EEPROM  - 0x?9 -  9 bit sector address number
                - 45xxx SPI EEPROM  - 0x?A - 10 bit sector address number
                - 45xxx SPI EEPROM  - 0x?B - 11 bit sector address number
                - 45xxx SPI EEPROM  - 0x?C - 12 bit sector address number
                - 45xxx SPI EEPROM  - 0x?D - 13 bit sector address number
                - 45xxx SPI EEPROM  - 0x?F - 15 bit sector address number
                - SPI NOR Flash - algorithm number for working with  security registers
                - SPI NAND Flash - algorithm number for reading status and security registers
3C        2     Delay bus speed factor:
3D              bus_speed = default_bus_speed * Delay / 1000
3E        2     SPI NOR Flash 4bit address type:
                - 0x?0 - Not used (3 bit address data)
                - 0x?1 - Used (4 bit address data)
                - 0x01 - Default 4 bit command using
                - 0x11 - Winbond algorithm
                - 0x21 - Spansion algorithm
3F        1     0x00
40        1     SPI NOR FLASH block size in KB (64K = 0x40)
41        1     0x00
42        1     - EEPROM pages 0x01 - 0x04
                - For SPI NAND Flash - ECC Size / 64
43        1     VCC 00=>3.3V 01=>1.8V 02=>5.0V 03=>2.5V
The end record is 0x44 (68) zero bytes.
```
Скорость шины по умолчанию:

| Тип микросхемы / Программатор | CH341a v1.2 | CH341a v1.7 | CH347t v1.0 | CH347T v1.1 | FT232H v1.2 |
| :---                   |      :---:  |     :---:   |     :---:   |    :---:    | :---:  |
| SPI NOR Flash          |   1.6 Mhz   |     1.6 Mhz |     30 Mhz  |    15 Mhz   | 30 Mhz |
| 25xxx EPROM            |   1.6 Mhz   |     1.6 Mhz |      5  Mhz |    5  Mhz   |  5 Mhz |
| 24xxx EPROM            |   0.4 Mhz   |     0.4 Mhz |    0.4  Mhz |  0.4  Mhz   | 0.4 Mhz|
| 93xxx EPROM            |   1.6 Mhz   |     1.6 Mhz |      5  Mhz |    5  Mhz   |  5 Mhz |
| 45xxx DataFlash        |   1.6 Mhz   |     1.6 Mhz |      5  Mhz |    5  Mhz   |  5 Mhz |
| SPI NAND Flash         |   1.6 Mhz   |     1.6 Mhz |     60 Mhz  |    15 Mhz   | 30 Mhz |

## Лицензирование

Copyright (C) 2023 - 2026 Mikhail Medvedev.
Этот проект использует [GPL-3+ License](https://www.gnu.org/licenses/gpl-3.0.html), некоторые части взяты из проекта [SNANDer](https://github.com/McMCCRU/SNANDer/commits?author=McMCCRU) — [GPL-2+](https://www.gnu.org/licenses/old-licenses/gpl-2.0.html), из [QHexEdit2](https://github.com/Simsys/qhexedit2) — [LGPL-2.1](https://www.gnu.org/licenses/old-licenses/lgpl-2.1.html), а части [CH347](https://github.com/981213/ch347-nor-prog/tree/master) — [BSD-1-Clause](https://github.com/spdx/license-list-data/blob/main/text/BSD-1-Clause.txt).

## Переводы

- Венгерский перевод от [blackPantherOS](https://github.com/blackPantherOS)
- Итальянский перевод от Marino Pasquale и [Giovanni Scafora](https://github.com/giovanni69)
- Бразильский перевод от [Alexandre C. Leite](https://github.com/alexandrecleite)
- Украинский перевод от [Sergey Golovko](https://github.com/cappelikan)
- Китайский перевод от [Tian-HP](https://github.com/Tian-HP)
- Немецкий перевод от [wucke13](https://github.com/wucke13)
- Перевод на традиционный китайский от [ystartgo](https://github.com/ystartgo)

Любой может добавить или улучшить перевод, создав pull request.
Файлы переводов находятся в: [IMSProg_programmer/language/](https://github.com/bigbigmdm/IMSProg/tree/main/IMSProg_programmer/language) и [IMSProg_editor/language/](https://github.com/bigbigmdm/IMSProg/tree/main/IMSProg_editor/language)
и [IMSProg_database_update/language/](https://github.com/bigbigmdm/IMSProg/tree/main/IMSProg_database_update/language)

Вы также можете добавить перевод в файлы рабочего стола ([io.github.bigbigmdm.imsprog.desktop](https://github.com/bigbigmdm/IMSProg/blob/main/IMSProg_programmer/other/io.github.bigbigmdm.imsprog.desktop),
 [io.github.bigbigmdm.imsprog.database_update.desktop](https://github.com/bigbigmdm/IMSProg/blob/main/IMSProg_database_update/other/io.github.bigbigmdm.imsprog.database_update.desktop),
  [io.github.bigbigmdm.imsprog.editor.desktop](https://github.com/bigbigmdm/IMSProg/blob/main/IMSProg_editor/other/io.github.bigbigmdm.imsprog.editor.desktop),

а также к файлам метаданных AppStream ([io.github.bigbigmdm.imsprog_editor.metainfo.xml](https://github.com/bigbigmdm/IMSProg/blob/main/IMSProg_editor/other/io.github.bigbigmdm.imsprog.editor.metainfo.xml),
[io.github.bigbigmdm.imsprog_database_update.metainfo.xml](https://github.com/bigbigmdm/IMSProg/blob/main/IMSProg_database_update/other/io.github.bigbigmdm.imsprog.database_update.metainfo.xml),
[io.github.bigbigmdm.imsprog.metainfo.xml](https://github.com/bigbigmdm/IMSProg/blob/main/IMSProg_programmer/other/io.github.bigbigmdm.imsprog.metainfo.xml)).
