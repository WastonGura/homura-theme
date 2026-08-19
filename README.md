# Akemi Homura Theme

一款专为 PyCharm 及 JetBrains IDE 打造的**晓美焰（Akemi Homura / ほむら）**主题插件。

![Icon](src/main/resources/META-INF/pluginIcon.svg)

## 🎨 设计语言与色彩体系

* **底色 (Background)**: `#181520`（深邃黑曜石紫黑，兼具沉浸感与长久护眼效果）
* **关键字 (Keywords)**: `#B886EE`（灵魂宝石紫）
* **类与类型 (Classes & Types)**: `#E5C07B`（时间之盾齿轮金）
* **函数与方法 (Functions)**: `#7EA8F8`（冷冽夜空蓝）
* **字符串 (Strings)**: `#88D49E`（魔法能量绿）
* **数字与常量 (Numbers)**: `#E09F67`（沙漏流沙琥珀）
* **注释 (Comments)**: `#635C75`（记忆灰紫）

---

## 🚀 安装方法

### 方式一：直接在 PyCharm 中离线安装（推荐）

1. 打开 PyCharm，进入设置：
   * **Windows/Linux**: `File` -> `Settings` -> `Plugins`（快捷键 `Ctrl + Alt + S`）
   * **macOS**: `PyCharm` -> `Settings / Preferences` -> `Plugins`
2. 点击右上角的 ⚙️ **齿轮图标** -> 选择 **`Install Plugin from Disk...`**。
3. 选择本项目中的安装包：
   * 路径：`homura-theme/dist/homura-theme-1.0.0.zip` （或 `.jar`）
4. 点击 **OK**，在弹出的提示中切换或重启，随后进入 `Appearance & Behavior` -> `Appearance` -> `Theme` 选择 **`Akemi Homura (Dark)`** 即可！

---

## 🛠️ 自行修改与重新打包

如果你想自定义调整颜色：
1. 修改 UI 配色：[src/main/resources/theme/homura.theme.json](file:///mnt/d/Document/Repositories/homura-theme/src/main/resources/theme/homura.theme.json)
2. 修改代码高亮：[src/main/resources/theme/homura.xml](file:///mnt/d/Document/Repositories/homura-theme/src/main/resources/theme/homura.xml)
3. 重新打包：
   ```bash
   python3 build_theme.py
   ```
   新的插件包会自动更新在 `dist/` 目录下。
