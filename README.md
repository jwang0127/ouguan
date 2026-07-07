# 欧冠预测看板

基于本机“世界杯预测看板”的底层流程整理出的欧冠版本：

1. 先以官方赛程校验主客队、开球时间和轮次。
2. 再用球队实力、欧战系数/种子身份、主场、赛程路径、市场赔率（有则接入）生成 90 分钟胜平负、总进球和比分矩阵。
3. 最后输出可分享的静态页面与 JSON 数据。

当前预测范围：2026/27 UEFA Champions League 第一轮资格赛首回合，比赛日为 2026-07-07 和 2026-07-08。

## 快速运行

```powershell
python .\scripts\build_predictions.py
```

输出文件：

- `index.html`
- `data\fixtures_20260707_20260708.json`
- `data\predictions_20260707_20260708.json`
- `data\sources.json`

## 数据源

- UEFA 官方资格赛页面：赛程、轮次、晋级规则
- UEFA rankings / club coefficient：欧战系数和种子强弱
- Football Coefficient / Kassiesa：协会强度和欧战背景交叉参考

赔率数据暂未硬编码。若后续拿到体彩、交易所或其他盘口快照，可放入 `data\market_odds.json`，脚本会自动把市场概率纳入模型。

免责声明：本项目仅用于公开信息整理、模型复盘和娱乐分析，不构成任何投注建议。
