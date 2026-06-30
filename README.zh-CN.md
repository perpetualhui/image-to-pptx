# Image To PPTX

将幻灯片截图、扫描页、流程图、业务图表和信息图重建为原生可编辑 PowerPoint `.pptx`。

这个 skill 用来替代 SVG 转形状路线。它不再让 PowerPoint 从 SVG 的 `<text>` / `<tspan>` 去猜文本框，而是直接生成原生 PPTX：真正的 PowerPoint 文本框、真实换行、原生形状、连接线和可编辑对象。

它借鉴了旧 `image-to-shape-safe-svg` 和 `ppt-master` 里真正有价值的部分：语义 icon 匹配、icon 保留确认、spec lock、样式锚点、质量门和固定字体体系。但它不借用 SVG 输出路线。

## 为什么废除 SVG 路线

PowerPoint 可以插入 SVG，也可以把 SVG 图形转换为 Office 形状，但这不等于 SVG 多行文本会稳定转换成 PowerPoint 原生多行文本框。浏览器里看起来正确的 SVG 文本，在 PowerPoint 转换后可能被展平成单行、拆分，或丢失换行语义。

所以，可编辑 PPT 的正确路线是直接生成原生 PPTX。

## 默认规则

- 输出：`.pptx`
- 默认目录：`pptx_native/`
- 不输出 SVG
- 不默认 ZIP
- 多页验收报告必须先询问
- 文本必须是 PowerPoint 原生文本框
- 一段语义段落一个可编辑文本框
- 字体：Microsoft YaHei
- 字号体系：`18 / 13.5 / 12 / 10.5 / 9 / 7.5 / 6 pt`
- 常见 icon 统一放在 `assets/icons/`
- 质量指标：像不像、文本块是否完整、PPT365 原生可编辑性、人工编辑便利性

## 使用示例

```text
使用 $image-to-pptx，把这些幻灯片截图重建为原生可编辑 PowerPoint。
不要使用 SVG。每个说明段落都必须是真正的 PowerPoint 文本框。
```

转换前必须询问 icon 保留策略。多页转换时，生成验收报告前也必须询问。

## 验证

```bash
python tools/validate_native_pptx.py path/to/deck.pptx
```

## 协议

MIT License。详见 [LICENSE](LICENSE)。
