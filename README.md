# 山河入卷 · YBH Shanhe

一套可直接换稿的中文 XeLaTeX 模板。编辑 [content.tex](content.tex) 换文章，修改 [settings.json](settings.json) 换纸型、字体与主题。页首山水由 TikZ 绘制，随版心宽度变化。

![三种排版](proofs/styles.png)

[青黛 B5](proofs/jade.pdf) · [靛蓝双栏 A4](proofs/indigo.pdf) · [朱砂 A5](proofs/red.pdf) · [多语言与表情](proofs/languages.pdf) · [原八页样张](proofs/review.pdf) · [公式对照版](proofs/alternate.pdf)

## 字形选集 v0.2.0

[两页实样](proofs/collection.pdf) · [安装、逐款许可与用法](docs/COLLECTION.md)

![手写、台标、展示与西文样张](proofs/collection.png)

通过 --wk iansui 启用芫荽台标，通过 --latin roboto 选择正文西文。可选 13 款字形，均为项目内下载。默认配置不要求安装扩展字体。

## 第一次排版

安装 Python 3.8+ 和带 XeLaTeX、ctex、Fandol、TikZ、unicode-math、TeX Gyre 及 New Computer Modern 的 TeX Live。下载解压仓库，在根目录运行

    python build.py

打开 build/article.pdf。文本通过 XeLaTeX 排两遍。每次覆盖 build 下同名输出，保留成品请另存。若出现缺字、溢出或字体警告，检查 build/article.log 后再使用。只编译可信来源的 TeX。

用 UTF-8 编辑 content.tex，保留开头的刊名、标题、作者、地点和 manuscript 环境。空行分段，使用 \partTitle{2\quad 极值} 插入小标题。TeX 的百分号、井号、下划线等特殊字符需要转义。仅编写文章无需修改脚本。

## 参数

命令行参数名与 JSON 键一致，命令行仅覆盖本次构建。颜色来自主题，可用 accent 单独覆盖。每页按实际纸型排版，纸型与配色用于文章入口，八页设计稿保留固定开本和配色。

| 参数 | 取值或单位 | 默认 |
|---|---|---|
| paper | a4、a5、b5（日规）、iso-b5、letter 或 160x230 这样的毫米宽高 | b5 |
| margin | 四边统一，16 至 55 mm | 22 |
| theme | jade、indigo、cinnabar、plum、mono | jade |
| accent | 六位十六进制，不加井号，留空跟随主题 | 空 |
| titlefont | serif、xiaowei、mashan 或字形选集中的中日文字体 | serif |
| text、math、heading | 各自独立选 serif 或 sans | serif、serif、sans |
| size、leading | 正文 9 至 18 bp，行距为字号的 1.25 至 2.6 倍，填写实际 bp 值 | 12、23 |
| indent、columns | 首行缩进 0 至 4 em，栏数 1 或 2 | 2、1 |
| wk | tc、iansui，使用明确的台湾段落命令 | tc |\n| latin | auto、roboto、ibmplexmono、bebasneue | auto |\n| profile | auto、full、portable | auto |

纸宽 100 至 450 mm，高 140 至 600 mm。版心高至少 90 mm，宽至少为栏数乘 68 mm。长标题、极端字号和特殊公式需检查分页。

## 复现示例

基础模式无需扩展字体。完整字体模式依照 [字体规范](docs/FONTS.md)，在 Windows 上使用思源系列、Inter 与霞鹜文楷。所需目录和精确文件名见 [build.py](build.py) 中的 uf 与 wf。自动模式检测不到这些依赖时会明确切换到 portable，使用 Fandol、TeX Gyre Termes 与 Heros。基础模式的字形和断行会有差异。

可选的马善政、站酷小薇、文楷 TC、KR 和单色 Noto Emoji 通过下列脚本从上游下载并按 SHA-256 校验，仅存放在项目内。首次下载需联网。

    python -m pip install fonttools
    python templates/shanhe/fetch_fonts.py
    python build.py --paper a4 --columns 2 --theme indigo --titlefont xiaowei --math sans --text sans --heading serif
    python build.py --paper a5 --theme cinnabar --titlefont mashan --margin 17 --size 10.5 --leading 17.5
    python build.py --paper 160x230 --accent 805A39 --profile portable --leading 22 --indent 1 --math sans

[原样张](templates/shanhe/review.tex) 与 [多语言试排](templates/shanhe/specimen.tex) 为独立固定版式。完整 Windows 字体环境下运行 python templates/shanhe/build.py 或追加 --specimen。多语言试排还需安装 KleeOne-Regular.ttf 到系统字体目录并获取上述扩展字体。设计稿中的专用合字无独立字体分发，缺少字形时自动打印“只因”两字。

## 验证与授权

已在 Windows、TeX Live 2026 测试完整模式和基础模式，覆盖六种纸型、五套配色、自定义颜色、单双栏及跨页重排。其他系统、实体印刷和特殊 Emoji 组合未验。请保留复现参数与日志中的错误信息，避免上传私人稿件。

独立模板为 [YBH Typesetter](https://github.com/yiwubianjihui/ybh-typesetter) 提供排版参考，后续模板更新以此仓库为准。设计和代码有 AI 参与。原创代码使用 [MITNC-1.0](LICENSE)。字体及 TeX 组件适用各自许可，来源见[字体规范](docs/FONTS.md)。仓库提供样张与获取脚本，不随代码打包独立字体。
