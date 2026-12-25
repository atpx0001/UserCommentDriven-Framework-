# ZedSmash 移动端竞品复筛

2026-12-25 UTC · [自研产品](https://apps.apple.com/vn/app/zedsmash/id6739793997) · [自有评论单独归档](zedsmash-ios.md)

**建议首轮拆解 Tower Train、ZED、Dead Ahead 和 TDS。** 四款分别回答沿途招募如何改变阵容、车战升级能否持续有趣、怎样让队伍投资值得、怎样让路上拾取形成可见防线。另用 Zombie Truck 专测选牌。没有一款从商店材料就能确认完全复现“驾驶选择影响下一场定点防守”。

## 如何筛选

以移动端玩家每一段要做的选择为依据。优先考虑移动载具与队伍防守同时出现的产品，其次看沿途决策、波次构筑、跨局培养。核心组优先选择有双语样本可核对的作品。顺序是拆解优先级，安装档位只反映 Google Play 累计覆盖下限，无法推算当前活跃、收入或越南市场份额。

用 google-play-scraper 检索 zombie car survivors roguelike、zombie bus tower defense、zombie convoy survival truck 等七组词，补入近名产品 ZED。核对美区英文介绍和越南区条目。ZED 的开发商是 Appidea，包名不同，仅作竞品。以下均为第三方游戏。

|顺序|Google Play|安装档位|美/越文本数|最值得研究的部分与边界|
|---:|---|---:|---:|---|
|1|[Tower Train: Zombie Defense 2D](https://play.google.com/store/apps/details?id=war.clash.survival.hero)|500,000+|100/100|沿轨道收人、布置英雄、点按技能。对照编队与战中干预，列车路线不等于自由转向。|
|2|[ZED – Zombie Enemy Destruction](https://play.google.com/store/apps/details?id=com.appidea.monster.shooting.drive.game)|50,000+|100/100|改车、招募、撞尸与火力升级，最贴近商店首屏承诺。未验证独立下车守点。|
|3|[Dead Ahead: Zombie Warfare](https://play.google.com/store/apps/details?id=com.mobirate.DeadAheadTactics)|10,000,000+|100/100|像素小队保护巴士并破障，适合看单位投放和长期培养。驾驶选择较弱。|
|4|[TDS - Tower Destiny Survive](https://play.google.com/store/apps/details?id=com.playstrom.hero.tower)|50,000,000+|100/100|行进中收集方块，拼移动防御塔并装武器。对照拾取反馈，载体是塔而非英雄。|
|5|[Zombie Truck: Idle Defence](https://play.google.com/store/apps/details?id=com.zombielord.game)|10,000+|0/0|卡车炮台自动射击，波后三选一、刷新、叠加组合。缺少评论验证，先做机制观察。|
|6|[Z Route: Redemption](https://play.google.com/store/apps/details?id=com.zroute.global)|10,000,000+|100/2|撞选择门、拿补给、招募战士。适合看驾驶预判，联盟经营会分散对照。|
|7|[Earn to Die Rogue](https://play.google.com/store/apps/details?id=com.notdoppler.earntodierogue)|10,000,000+|100/100|驾驶与入楼搜刮切换。观察玩家为了开车愿意接受多少非驾驶内容，楼内以动作闯关为主。|
|8|[Idle Zombie Wave: Survival TD](https://play.google.com/store/apps/details?id=com.ryki.zombie.a)|500,000+|100/100|幸存者站位、自动守波和离线收益。观察放置培养，弱化驾驶。|
|9|[Zombie Survival – Z Road](https://play.google.com/store/apps/details?id=com.SkyJackInteractive.ZRoad)|10,000+|13/0|护车队、建防线、在推进和驻守之间切换。俯视射击更依赖操作。|
|10|[Zombie War Idle Defense Game](https://play.google.com/store/apps/details?id=com.zombie.war.idle.defense)|10,000,000+|100/100|英雄小队和炮塔守避难所。适合看局外成长，缺少公路转移。|

另观察 Zombie Bus: Tower Defense Game，随机召唤、合并座位和三选一很接近，但商店仅显示 5+ 安装，两次请求均无文本，暂不列为成熟对标。上一轮 Bad North、Thronefall 保留为战术和低操作量参考，移出直接竞争组。

## 评论证据与设计验证

按最新顺序分别请求美区英语和越南区越南语各至多 100 条，不限星级。美区 813 条、越南区 702 条，共 1,515 个不同评论 ID。请求地区不证明玩家国籍，0 表示此次未取到。以下为定性抽读与意译，括号内为 ID 前八位。未实际试玩或验证反馈频率。

|维度|第三方反馈|ZedSmash 可做的测试|
|---|---|---|
|核心玩法爽点|Dead Ahead 玩家因美术和玩法多次回归（越 1af82054），另一位喜欢策略和战役（美 ed19f13a）。|在同一关更换英雄组合，观察玩家能否说出阵容改变了哪次防守。|
|挫败感|Tower Train 有玩家觉得难关收益不足以负担升级（越 2df9a149）。Dead Ahead 有玩家后悔早期投资（美 0c132404）。|固定战力提供一次免费换阵重试，观察能否靠决策过关。|
|交互与性能|ZED 有玩家反映后期升级后卡顿，无法施放技能（越 f3fd72c3）。|在满编高特效下记录点按到命中的延迟，分开测量热降频和触控丢失。|
|玩家诉求|TDS 玩家愿意主动看广告换资源，却反感被动打断（越 c77613b7）。另有玩家不满每关重建武器和塔（美 6420754f）。|结算时明确哪些升级保留，避免在驾驶转入备战时插入中断。|

**最优先验证驾驶对下一战的价值。** Earn to Die Rogue 玩家抱怨花很久解锁升级车辆却很少开车（美 03b26280）。先比较两版同一关，保持奖励总量和敌人一致。A 版直接给资源，B 版提前展示敌情，让玩家选生存或输出路线。记录玩家是否能解释路线与防守结果的关系、失败后是否换路线，以及首章完成率。如果只增加耗时而没有增加有意识的选择，优先改进预告和结算反馈。

这些反馈均来自竞品。ZedSmash 的公开 iOS 样本尚不足以验证驾驶与守点的偏好，不能将上述问题直接归因于自研项目。
