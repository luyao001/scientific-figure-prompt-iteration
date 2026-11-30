# scientific-figure-prompt-iteration

一个用于 **迭代"科研示意图"提示词** 的 Skill：把参考图拆成可判定约束，用失败模式表定位问题，一次只改一条，最后按清单验收。

最终目标是让模型输出可直接运行的 Python/matplotlib 脚本，生成能进论文、学位论文、申报书的**伪立体系统结构图**（矢量、字号达标、文字不压图）。

## 效果预览

![minimal demo](examples/demo.png)

上面这张图由 `examples/minimal_demo.py` 生成，只演示四个核心技法：三面体、双层投影、五层光束、径向发光。

## 结构

```
.
├── SKILL.md                          # 方法论：六条经验 → 五步流程 → 失败速查 → 验收清单
├── references/
│   ├── prompt-skeleton.md            # 八段式提示词骨架 + 好/坏约束对照
│   ├── failure-modes.md              # 18 种失败模式：现象 → 根因 → 修法
│   └── case-study-liBS.md            # 真实案例：v1 → v8，每版为什么失败
└── examples/
    ├── prompt_v8_example.md          # 成品提示词（可直接改用）
    └── minimal_demo.py               # 三面体 / 五层光束 / 径向发光 的可运行示例
```

## 快速开始

1. 读 `SKILL.md` 的"六条经验"，确认你卡在哪一步。
2. 按 `references/prompt-skeleton.md` 写约束，数值化、可自检、配反例。
3. 跑图后对照 `references/failure-modes.md` 定位，一次只改一条。
4. 验收清单全过再收工。

## 适用与不适用

- 适用：装置示意图、光路图、实验系统结构图、流程框图（matplotlib 可画的一切）
- 不适用：真 3D 透视渲染、照片级质感、需要光学追迹的图（Zemax/FRED 的活）

## 说明

这套经验来自一张 LIBS 双形态检测系统图的真实迭代：从"纯色块 + 细线 + 压字"到"三面体 + 五层光束 + 零重叠"，共 8 版。案例记录在 `references/case-study-liBS.md`，失败原因与修法可直接迁移到其他科研制图任务。
