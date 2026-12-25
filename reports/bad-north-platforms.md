# Bad North 三平台评论抽样与 BeaconWar 测试建议

2026-12-25 UTC。三平台共保留 283 个平台内唯一评论 ID。建议把**中断后恢复战局**和**点选目标后立即反馈**放进移动端首轮测试。

| 来源 | 筛选规则 | 结果 |
|---|---|---|
| [Steam](https://store.steampowered.com/app/688420/) | 简中标签，最新推荐和不推荐各请求最多 100 条，本地筛发评时超过 600 分钟 | 推荐 42，不推荐 26 |
| [Google Play](https://play.google.com/store/apps/details?id=com.PlausibleConcept.BadNorthFull) | 美区英语请求，按星级单独抓取最新评价 | 2 星 100，3 星 100 |
| [App Store](https://apps.apple.com/us/app/id1367121168) | 美区按最新排序，首批 50 条，第二页为空，本地筛选 | 2 星 3，3 星 12 |

每个平台按评论 ID 去重并排除空正文，Steam 有两条相同文本但 ID 不同。Google 样本跨 2021–2026 年，Apple 样本跨 2024–2026 年。定向抽样不能比较平台满意度，也不能判断问题在当前版本是否仍存在。

## 四类反馈

- **玩法爽点**　Steam 243875209 肯定兵种克制与短促战斗反馈。让 BeaconWar 玩家看清切换集火后阻止了哪次攻击。
- **挫败来源**　Steam 225171312 认为重复地形削弱技能价值。可用同一阵容轮换狭口与开阔据点，检查玩家是否主动改变升级顺序。
- **交互问题**　Google Play 16ebd960 反馈选中后队伍没有移动。为点按集火设计目标标记，区分已执行、超出射程和目标已死亡。
- **玩家诉求**　Google Play f93784c3 请求修复存档，Apple 12236553498 提到坏档阻断通关。建议在抵达据点和结算时保存，覆盖切后台、断网重连、强制退出，验证奖励不丢失且不重复发放。

Google 编号取评论 ID 前八位。Google 样本中正文不区分大小写包含 save 或 progress 的有 61 条，包含 crash 或 freez 的有 28 条，包含 touch 或 control 的有 11 条。关键词会重叠且有误命中，仅用作抽读线索。

## 复跑

从仓库根目录执行，实测 Python 3.12 和 Node 24。脚本覆盖 collectors/data 下本次游戏的三个 JSON，不提交用户原文。Steam 统计项目随环境安装，采集使用其依赖 steamreviews。

```sh
cd collectors
sh setup.sh
REQUESTS_CA_BUNDLE=/etc/ssl/certs/ca-certificates.crt .venv/bin/python bad_north.py
```
