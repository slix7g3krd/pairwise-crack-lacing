# pairwise-crack-lacing

## 领域

游戏、图形与多媒体

## 主题

锔瓷裂纹的亚像素脊线与断口配对

## 说明

裂纹按亚像素脊线、断口按轮廓曲率配对、拼对按几何约束求解。

初始状态下 `imaging/cracklace.py` 中所有函数抛出 `NotImplementedError`，测试全部失败。
修复实现后运行：

```bash
python -m pytest -q
```

期望全部通过。
