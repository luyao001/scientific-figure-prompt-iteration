---
name: scientific-figure-prompt-iteration
description: Iterate an LLM prompt until it reliably produces publication-quality scientific apparatus schematics as Python/matplotlib code. Use when a paper, thesis, or grant proposal needs a system diagram, optical layout, or device schematic drawn from code, and the first few generations come out flat, cluttered, or with overlapping text. Encodes the decomposition of reference figures into checkable constraints, a failure-mode diagnosis table, single-variable revision discipline, and a 10-item acceptance checklist.
---

# 科研示意图提示词迭代法

把"帮我画一张漂亮的系统结构图"这类模糊需求，变成一条可复现的迭代链：**拆解参考图 → 写成可判定约束 → 让模型出坐标表与代码 → 跑图诊断 → 单点回投 → 验收**。

适用于 matplotlib/Python 绘制的装置图、光路图、实验系统图；不适用于真 3D 渲染、照片级质感或需要光学追迹的图。

## 六条经验（先看这个）

1. **模型画不好，多半不是"不会画"，而是约束不可判定。** "箭头清楚、配色协调、要有立体感"是形容词，"每器件 ≥6 个图元、顶面提亮 25%、光束五层 alpha 0.08/0.15/0.28/0.55/1.0"才是约束。
2. **观感 = 细节密度 × 统一性。** 参考图里每个器件平均 6–10 个图元；只画一个纯色矩形的图，永远像剪贴画。
3. **先要坐标表，再要代码。** 让模型先交"器件｜中心坐标｜尺寸｜深度｜颜色｜标签位置"的表，人工审一遍再让它写脚本，能省掉一半返工。
4. **字体必须逐个 text 绑定，不能靠全局 rcParams。** 中文变方框（`◆◆`）是最高频事故，多半是某次调用把 font 重置了。
5. **密集图里虚线几乎总是噪声。** 分组框、放大注图引线、装饰边框，能删就删；触发信号改用细实线 + 小箭头，反而更清楚。
6. **一次只改一条约束。** 改完立刻重跑；同时改三条，出问题分不清是哪条起的作用。

## 五步流程

| 步 | 做什么 | 产物 |
|---|---|---|
| 0 备料 | 收 2–3 张风格参考、正文要表达的内容、尺寸与字号下限 | 需求卡（含 Word 栏宽、最小字号） |
| 1 拆解 | 把参考图拆成图元清单：面、线、渐变、细节、标签 | 图元 → matplotlib 做法对照表 |
| 2 写约束 | 分"必须/禁止/信息不足"三段，全部数值化、可自检、配反例 | 结构化提示词（见 references/prompt-skeleton.md） |
| 3 生成 | 先坐标表，再模块化脚本（每器件一个 draw_xxx） | 坐标表 + .py |
| 4 诊断 | 跑图，按失败模式表定位，一次只改一条，版本号递增 | 修改说明（改了哪条｜对应问题） |
| 5 验收 | 10 项清单全过才收工；不过就回投第 4 步 | 定稿图 + 提示词版本 |

## 失败模式速查

完整版见 `references/failure-modes.md`，这里列最高频的六条：

| 现象 | 根因 | 约束怎么写 |
|---|---|---|
| 器件像纸片 | 只画了一个矩形 | 三面体（正/顶/右）+ 双层投影 + 倒角高光 |
| 文字压图 | 没有碰撞检测 | 四向避让 + `get_window_extent` 检查，冲突数必须为 0 才保存 |
| 中文变方框 | 依赖全局 rcParams | 每个 text 显式 `fontfamily`，开场检测字体并 print |
| 画面空旷 | 器件横排成一行 | 定死分区，主光路占宽 ≥70%，填充率 ≥78% |
| 光束像细线 | 单层 `plot` | 五层同心梯形，中心近白 |
| 图显廉价 | 纯色平面 + 彩虹配色 | 统一描边 #4A4A4A、单一主色系、渐变只给面 |

## 约束写法三条铁律

1. **数值化**：不用"清晰、美观、专业、有质感"，改用 pt、mm、alpha、层数、图元数、百分比。
2. **可自检**：凡是脚本能检查的（虚线数量、文字冲突数、最小字号、填充率），就要求脚本 `print` 出来，不达标不保存。
3. **反例化**：每条关键约束配一个"出现即判不合格"的反例。清单里写"必须有反例"是有原因的——反例比正面描述更能压住模型的自由发挥。

## 验收清单

- [ ] 全图虚线数 = 0
- [ ] 每个器件 ≥6 个图元，且有顶面/侧面与投影
- [ ] 最小字号 ≥10.5 pt，全图字号种类 ≤3
- [ ] 无方框缺字，字体打印结果与预期一致
- [ ] 文字与图形冲突数 = 0
- [ ] 图内无参数数值（全部移到正文或图注）
- [ ] 光束能看出多层明暗，转折为直角带倒角
- [ ] 画面填充率 ≥75%，四边留白均匀
- [ ] PNG/SVG/PDF 三份齐全，PNG ≥300 dpi
- [ ] 正文"如图 X 所示"与图号、图题一致

## 文件

- `references/prompt-skeleton.md` —— 结构化提示词骨架 + 好/坏约束对照
- `references/failure-modes.md` —— 12 种失败模式的诊断与修法
- `references/case-study-liBS.md` —— 本次从 v1 到 v8 的完整迭代记录（含每版为何失败）
- `examples/prompt_v8_example.md` —— 最终成品提示词，可整体改用
- `examples/minimal_demo.py` —— 三面体 / 五层光束 / 径向发光 的可运行最小示例
