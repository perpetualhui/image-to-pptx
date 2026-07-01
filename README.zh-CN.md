# Image To PPTX

把幻灯片截图、流程图、扫描页、PDF 页面和信息图重建成原生可编辑的 PowerPoint `.pptx`。

这个 skill 不走 SVG 转形状路线。文字直接生成 PowerPoint 原生文本框，形状、连接线和常见图标尽量生成可编辑对象。

只保留一个 skill 主入口：`$image-to-pptx`。`image-to-ppt-for-web.md` 是 ChatGPT 网页版上传提示词，不是第二个 skill。

## 默认规则

- 输出 `.pptx`
- 默认目录：`pptx_native/`
- 不输出 SVG
- 不默认打包 ZIP
- 多页验收报告必须先询问用户
- 转换前必须询问 icon 保留策略
- 文字规则：一段语义文字对应一个可编辑 PowerPoint 文本框
- 字号体系：`18 / 13.5 / 12 / 10.5 / 9 / 7.5 / 6 pt`

## 使用示例

```text
使用 $image-to-pptx，把这些幻灯片截图重建为原生可编辑 PowerPoint。
不要使用 SVG。每个说明段落都必须是真正的 PowerPoint 文本框。
```

ChatGPT 网页版使用时，上传或粘贴 `image-to-ppt-for-web.md` 作为提示词指南。

必问：

```text
icon 保留策略：preserve_all、balanced，还是 minimal？
```

如果是多页任务，还要询问是否需要生成验收/交付报告。

## 工具

验证 PPTX：

```bash
python tools/validate_native_pptx.py path/to/deck.pptx
```

匹配常见 icon：

```bash
python tools/match_native_icon.py "automated approval workflow" --name-only
```

## 协议

MIT License。详见 [LICENSE](LICENSE)。
