# -*- coding: utf-8 -*-
"""最小可运行示例：三面体 + 双层投影 + 五层光束 + 径向发光。

运行后在本文件同级目录生成 demo.png（300 dpi）。
代码只演示提示词里最关键的 4 个技巧，完整系统图请按 examples/prompt_v8_example.md 生成。
"""
from pathlib import Path

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager
from matplotlib.patches import Rectangle, Polygon
from matplotlib.colors import to_rgb

W_MM, H_MM = 150, 100          # 画布 15 x 10 cm，坐标单位 mm


def pick_cjk_font():
    """中文字体必须显式绑定：逐个试，命中即返回；否则中文会变成方框。"""
    wanted = ["SimHei", "Microsoft YaHei", "SimSun"]
    available = {f.name for f in font_manager.fontManager.ttflist}
    for name in wanted:
        if name in available:
            print(f"使用字体：{name}")
            return name
    print("警告：未找到中文字体，中文可能显示为方框")
    return "DejaVu Sans"


FONT_CN = pick_cjk_font()


def lighten(c, t):
    r, g, b = to_rgb(c)
    return (r + (1 - r) * t, g + (1 - g) * t, b + (1 - b) * t)


def darken(c, t):
    r, g, b = to_rgb(c)
    return (r * (1 - t), g * (1 - t), b * (1 - t))


def box3d(ax, x, y, w, h, fc, z=3, dxf=0.16, dyf=0.20):
    """三面体 + 双层投影 + 倒角高光。x,y 为正面左下角，w,h 为正面宽高。"""
    dx, dy = w * dxf, h * dyf
    ec = "#4A4A4A"
    # 双层投影
    ax.add_patch(Rectangle((x + 2.2, y - 3.0), w, h, fc="k", alpha=0.08, lw=0, zorder=z - 2))
    ax.add_patch(Rectangle((x + 1.0, y - 1.5), w, h, fc="k", alpha=0.18, lw=0, zorder=z - 1))
    # 正面 / 顶面 / 右侧面
    ax.add_patch(Rectangle((x, y), w, h, fc=fc, ec=ec, lw=0.9, zorder=z))
    ax.add_patch(Polygon([[x, y + h], [x + dx, y + h + dy], [x + dx + w, y + h + dy], [x + w, y + h]],
                         fc=lighten(fc, 0.25), ec=ec, lw=0.9, zorder=z))
    ax.add_patch(Polygon([[x + w, y], [x + w + dx, y + dy], [x + w + dx, y + h + dy], [x + w, y + h]],
                         fc=darken(fc, 0.30), ec=ec, lw=0.9, zorder=z))
    # 倒角高光
    ax.plot([x + 0.6, x + 0.6], [y + 0.6, y + h - 0.6], color="white", lw=0.6, alpha=0.5, zorder=z + 1)
    ax.plot([x + 0.6, x + w - 0.6], [y + h - 0.6, y + h - 0.6], color="white", lw=0.6, alpha=0.5, zorder=z + 1)


def beam5(ax, x0, x1, y, z=1.5):
    """五层同心光束：外淡内亮，中心近白。"""
    layers = [
        (2.6, 0.55, "#FFCDD2"),
        (1.9, 0.85, "#EF5350"),
        (1.2, 1.00, "#E53935"),
        (0.6, 1.00, "#FF8A65"),
        (0.28, 1.00, "#FFF3E0"),
    ]
    for half, alpha, color in layers:
        ax.add_patch(Rectangle((x0, y - half), x1 - x0, 2 * half,
                               fc=color, alpha=alpha, lw=0, zorder=z))
    ax.add_patch(Polygon([[x1, y], [x1 - 2.2, y + 1.1], [x1 - 2.2, y - 1.1]],
                         fc="#FFF3E0", ec="none", zorder=z + 0.1))


def glow(ax, cx, cy, r=6.0, z=6):
    """径向衰减发光：RGBA 自定义，边缘 alpha 归零，避免出现方形底色。"""
    n = 240
    gx, gy = np.meshgrid(np.linspace(-1, 1, n), np.linspace(-1, 1, n))
    a = np.exp(-4 * (gx ** 2 + gy ** 2))                 # 衰减曲线即 alpha
    core = np.array([1.00, 0.97, 0.80])                 # 中心近白
    edge = np.array([0.85, 0.18, 0.02])                 # 边缘橙红
    rgb = core[None, None, :] * a[..., None] + edge[None, None, :] * (1 - a[..., None])
    rgba = np.dstack([rgb, a[..., None]])
    ax.imshow(rgba, extent=[cx - r, cx + r, cy - r, cy + r], origin="lower", zorder=z)


def main():
    fig, ax = plt.subplots(figsize=(W_MM / 25.4, H_MM / 25.4), dpi=300)
    ax.set_xlim(0, W_MM)
    ax.set_ylim(0, H_MM)
    ax.set_aspect("equal")
    ax.axis("off")

    # 激光器 → 光束 → 样品 → 等离子体
    box3d(ax, 14, 58, 26, 16, "#9FB6C8")
    beam5(ax, 40, 86, 66)
    box3d(ax, 86, 58, 20, 14, "#C8B49F")
    glow(ax, 96, 84, r=6)

    # 标签放在器件下方，避开光束
    ax.text(27, 54, "激光器", ha="center", va="top", fontsize=10.5, fontfamily=FONT_CN)
    ax.text(96, 54, "样品台", ha="center", va="top", fontsize=10.5, fontfamily=FONT_CN)

    out = Path(__file__).with_name("demo.png")
    fig.savefig(out, dpi=300, bbox_inches="tight", pad_inches=0.05)
    print(f"saved {out}")


if __name__ == "__main__":
    main()
