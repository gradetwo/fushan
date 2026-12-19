# 啬庐支离体 & 啬庐狂放体 · Fu Shan SeLu Fonts (V8.1)

> **宁拙毋巧，宁丑毋媚，宁支离毋轻滑，宁真率毋安排。**
> —— 清·傅山（青主）《作字示儿孙》

以明末清初思想家、医学家、书法家**傅山（1607–1684）**《啬庐妙翰》《支离小楷·周易》《丹枫阁记》《傅山书札》的“支离”美学与“作字先作人”精神内核打造的双路线开源中文字体家族（TrueType TTF + WOFF2）。

---

## 字体家族（4 款版本 / 8 个文件）

| 字体名称 | 字重 | 气韵定位 | 总字形 | 汉字数 | WOFF2 |
| :--- | :---: | :--- | :---: | :---: | :---: |
| `SeLuZhiliKai-Regular` | 400 | **啬庐支离行楷·常规** — 日常立骨、竖排古籍与长文兼具 | 11,345 | 9,534 | 6.20 MB |
| `SeLuZhiliKai-Bold` | 700 | **啬庐支离行楷·粗体** — 浓墨沉雄、金石顿挫、章节标题 | 11,345 | 9,534 | 6.12 MB |
| `SeLuKuangfang-Regular` | 400 | **啬庐狂放展示·淡墨秃颖** — 枯瘦老辣、涩笔苍茫、书札风神 | 11,345 | 9,534 | 6.36 MB |
| `SeLuKuangfang-Display` | 700 | **啬庐狂放展示·狂放飞白** — 大幅题字、多丝枯笔飞白、跌宕支离 | 11,345 | 9,534 | 6.56 MB |

## 核心美学与工程特性

- **124 枚精选傅山真迹原字 + 38 组 `ss01` 古帖原字模式**：主字库直接融合经逐字核验的傅山真迹原字，并与算法字精准对齐墨重；开启 OpenType `ss01` 后，38 组常用简体字自动呈现对应傅山繁体真迹。
- **真毫骨肉与篆籀圆转**：融合“写字先写篆”圆转折肩、颜体方折重顿、汉隶波磔捺尾与饱满墨点，保留 29 画繁字（如「鬱」）的清透留白。
- **全套毛笔手写中文标点与直排排版**：原创有机毛笔空心句号 `。` 与顿撇逗号 `，`，完整支持 `vert` / `vhal` / `vpal` / `halt` / `palt` / `calt` / `ss01` / `tnum`。
- **45,380 字形全量逐字体检（V8.1）**：四版本共清理 1,321 处微白针孔与 16 处原字杂质，实测空字 `0`、针孔 `0`、杂点 `0`、纵界越界 `0`、直排冒号/分号 `yMax ≤ 745`。

## 网页快速引入

```html
<link rel="stylesheet" href="./css/selu-fonts.css">
```

```css
/* 日常竖排古籍 + 开启 ss01 古帖原字模式 */
.scroll {
  font-family: "SeLuZhiliKai", serif;
  writing-mode: vertical-rl;
  font-feature-settings: "ss01" 1, "calt" 1, "vpal" 1;
}
```

## 开源验证脚本

仓库内置 `scripts/audit_glyphs.py` 与 GitHub Actions 工作流（`.github/workflows/verify-fonts.yml`），随时可对 `fonts/ttf/` 下全部字体执行逐字轮廓与边界核验：

```bash
pip install fonttools numpy
python3 scripts/audit_glyphs.py
```

## 许可协议

本字体家族汉字骨架衍生自 Make Me a Hanzi，遵循 **Arphic Public License (1999)**（详见 `LICENSE` 与 `NOTICE`）。拉丁字母与数字来自 DejaVu Serif（Bitstream Vera / Public Domain），中文毛笔标点为原创矢量绘制。

> **协议一句话**：汉字 Arphic PL 1999，西文 DejaVu Serif（Bitstream Vera 条款）。嵌入 app 免授权，商用亦可，保留 LICENSE 与版权声明即可。改字体再分发，须同协议开放并注明改动。只用不改，你的 app 代码协议不受影响。
