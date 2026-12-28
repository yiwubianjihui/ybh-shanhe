# 字形选集 01 · 手写、展示与西文

[查看两页 PDF](../proofs/collection.pdf) · [下载地址、校验值和样句](../templates/shanhe/catalog.json) · [主字体规范](FONTS.md)

参考 [DrXie/OSFCC](https://github.com/DrXie/OSFCC) 与各字体上游。正文仍沿用 YBH Serif 与 YBH Sans。本次补充台标、手写、圆体、点阵、展示字与西文。字库适合作品的哪些部分，可先看 [collection.tex](../collection.tex)。

## 安装与试排

在仓库根目录运行。需要 Python、完整 TeX Live 和可用网络。下载后的正常排版可离线进行。

    python -m pip install requests fonttools
    python templates/shanhe/fetch_fonts.py
    python templates/shanhe/extras.py
    python build.py --collection

生成 build/collection.pdf。第三行不传参数会下载全部 13 款（含三款按作者条款提供的 851 字体）。仅需要部分字体时，可按下方标识选择，例如

    python templates/shanhe/extras.py smiley roboto xiaolai
    python build.py --titlefont smiley --latin roboto --families xiaolai

在 content.tex 内使用 {\YBHxiaolai 沿着河岸走，看见春天。}。通过 --families 按需启用局部命令。标题支持下表的中日文标识，西文用 --latin 选择。保留 auto 时西文跟随正文。不想改变正文时，按需指定 --families ibmplexmono 后使用 {\YBHibmplexmono 01 / 23}。避免将只覆盖大写的字体用于长段英语。

## 台湾字形

    python templates/shanhe/fetch_fonts.py
    python templates/shanhe/extras.py iansui
    python build.py --wk iansui

在正文写 {\YBHTaiwan 臺灣的山河與遠方汉𠀀 ABC}。用 --wk tc 切回文楷 TC。该开关只作用于明确标记的台湾段落。完整模式中，芫荽缺字先查霞鹜文楷 TC，再查询已安装的 Plangothic P1、P2，最后保留 Fandol Hei。西文采用 Inter Italic。完整模式实测“臺灣的山河與遠方”命中芫荽、“汉”命中文楷 TC、“𠀀”命中以遍黑体，ABC 为 Inter Italic。

便携模式用 TeX Live 字体补足西文与回退，不保证扩展区覆盖。完整模式未安装文楷 TC 时，tc 选项临时使用简中文楷。iansui 选项始终要求项目内有 TC 文件，避免悄悄跳过第一层回退。一般展示字体缺字按以遍黑体和 Fandol Hei 的顺序补足。试排时留意地区用字与缺字提示。

## 使用建议与来源

| 标识 | 字体 | 建议位置 |
|---|---|---|
| iansui | [芫荽](https://github.com/ButTaiwan/iansui) | 台湾规范字形，学习笔记 |
| seto | [瀬戸フォント](https://ftp.jaist.ac.jp/pub/sourceforge.jp/setofont/61995/) | 日文手写原版，短笺 |
| xiaolai | [小赖字体](https://github.com/lxgw/kose-font) | 瀬戸中文衍生，生活随笔与批注 |
| zatsu | [851 手写杂书体](https://pm85122.onamae.jp/851fontpage.html) | 手写信、日记、题签 |
| mkpop | [851 マカポップ](https://pm85122.onamae.jp/851mkpop.html) | 活动名、校园海报 |
| gkktt | [851 ゴチカクット](https://pm85122.onamae.jp/851Gkktt.html) | 几何短标题 |
| huninn | [jf open 粉圓](https://github.com/justfont/open-huninn-font) | 温和的提示、活动页 |
| smiley | [得意黑](https://github.com/atelier-anchor/smiley-sans) | 动感标题，保留原始倾斜角度 |
| unbounded | [无界黑](https://github.com/maoken-fonts/unbounded-sans) | 海报主标与封面短句 |
| unifont | [GNU Unifont](https://unifoundry.com/unifont/index.html) | 16 像素点阵风格的 OpenType 轮廓，复古标签 |
| roboto | [Roboto](https://github.com/google/fonts/tree/main/ofl/roboto) | 常规西文与数字，取 400 字重、100 宽度 |
| ibmplexmono | [IBM Plex Mono](https://github.com/google/fonts/tree/main/ofl/ibmplexmono) | 等宽编号、数据与代码 |
| bebasneue | [Bebas Neue](https://github.com/google/fonts/tree/main/ofl/bebasneue) | 大写英文与年份 |

## 许可和验证

三款 851 遵循[作者自定的使用条件](https://pm85122.onamae.jp/851fontTerm.html)，单独销售字体或修改后销售需留意原条款。其余十款按 [SIL OFL 1.1](https://openfontlicense.org/open-font-license-official-text/) 获取，GNU Unifont 采用其双授权中的 OFL 选项。项目仅提供获取脚本、摘要和嵌入字形的样张。独立字体不随项目许可证重新授权。

下载脚本校验原始文件 SHA-256。对于压缩包只读取清单中指定成员。已在空目录复测 13 个来源，在 Windows 的完整与便携模式下生成两页选集，完整模式核对了 13 个嵌入字体。试排覆盖选集中的样句，其他文字、组合字形及实印需要按稿件复核。
