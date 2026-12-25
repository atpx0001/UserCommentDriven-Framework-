# BeaconWar 游戏定位与 Steam 竞品研究

2026-12-25 08:15 UTC 采集 · 依据项目方提供的类型与受众说明，尚未试玩原型。

**建议定位为竖屏小队守点塔防，主打在路上决定下一战的打法。** 驾驶时选资源，备战时组武器，守点时决定集火对象。英雄自动攻击，让玩家把注意力放在何时改变优先级。局内随机强化提供重试空间，局外养成承接跨章目标。用 Roguelite 描述随机构筑部分，宣传时优先展示守点，避免引发自由铺路或全程手动射击的预期。

核心受众愿意失败后换打法。像素末日题材和角色培养可能吸引收集玩家，合作与排名则需要另行验证。建议 Steam 类比标签按 Tower Defense、Real Time Tactics、Roguelite、Zombies、Pixel Graphics 排列。

## 热门竞品十款

在 [塔防与僵尸](https://store.steampowered.com/search/?tags=1645,1659) 和 [塔防与轻度 Rogue](https://store.steampowered.com/search/?tags=1645,3959) 等搜索基础上补入机制相邻作品。选择围绕据点防守、波次备战或移动防御，且包含尸潮、随机构筑或跨地点转移的作品。排除以自由走位清怪、开放世界求生或回合战斗为主的作品。

以全语言累计评论量衡量长期关注，系列保留评论最多的一作。在线为单次快照，好评率为推荐数除以总数，两者不参与排序。此为 27 款候选内的比较，非 Steam 官方全站榜。上市年限、免费模式和地区会影响评论量。

|排名|Steam 游戏|评论|好评率|在线|可借鉴的决策与主要差异|
|---:|---|---:|---:|---:|---|
|1|[Plants vs. Zombies GOTY Edition](https://store.steampowered.com/app/3590/)|158,452|97.7%|2,808|用敌人外形预告克制关系。固定分路比自由集火更易读。|
|2|[They Are Billions](https://store.steampowered.com/app/644930/)|51,842|85.1%|2,109|从小规模漏防到连锁崩盘。大型殖民地管理远重于手机短局。|
|3|[Kingdom Two Crowns](https://store.steampowered.com/app/701160/)|42,922|89.6%|1,757|移动募兵、部署与迁岛。横版间接指挥适合对照触控负担。|
|4|[Thronefall](https://store.steampowered.com/app/2239150/)|24,389|95.9%|400|日间花钱、夜间调兵。直接操控君主提供更多操作空间。|
|5|[Dome Keeper](https://store.steampowered.com/app/1637320/)|23,623|92.2%|3,201|在采集和返防间取舍。下矿可主动折返，驾驶阶段需另设选择窗口。|
|6|[Infection Free Zone](https://store.steampowered.com/app/1465460/)|19,290|80.9%|666|派队搜物与守夜争夺人手。城市尺度和管理深度更高。|
|7|[Bad North: Jotunn Edition](https://store.steampowered.com/app/688420/)|14,691|93.3%|117|带队逐岛撤离，靠兵种克制应对登陆。直接调位比点选目标更复杂。|
|8|[Dungeon of the ENDLESS™](https://store.steampowered.com/app/249050/)|14,095|85.2%|25|开门前配电布防，撤离时保护水晶。探索由开门触发。|
|9|[Wall World](https://store.steampowered.com/app/2187290/)|13,040|90.4%|104|移动堡垒兼顾采矿与抗敌。载具本身也是战场。|
|10|[Yet Another Zombie Defense](https://store.steampowered.com/app/270550/)|12,396|86.8%|5|夜间打尸潮，间歇买装备和路障。射击操作占比更高。|

## 四款重点对照与玩家反馈

每款按最新排序各取 50 条推荐、50 条不推荐，共 400 个不同评论 ID。语言标签为 schinese，全购买渠道。下表为定性抽读，编号为 recommendationid。长时组要求正文非空且发评时超过 600 分钟，共 186 条。两组固定配额，不据此估算抱怨比例。

|游戏|长时组|体验证据与启示|
|---|---:|---|
|Thronefall|66|244390649 肯定塔兵组合，242901823 认为难度跳变让尝试变成背板。让玩家在备战时看到下一波威胁，失败后指出漏防来源。|
|Bad North|41|243875209 欣赏清晰的兵种克制，232557793 不满路径与操作。重点检查集火切换后玩家能否看清指令生效、失效和恢复自动攻击的时机。|
|Dome Keeper|16|短时样本 244287492 在继续挖矿和撤退之间犹豫，244419501 却认为战斗打断采集。驾驶段要让玩家主动权衡，再通过守点结果兑现选择。235539256 希望改善多人网络错误，合作模式应测试掉线恢复。|
|[鸡械绿洲](https://store.steampowered.com/app/2453360/)|63|虽仅有 3,690 条全语言评论，随机构筑却高度相关。241669187 肯定塔的组合但认为地图重复，238598701 认为天赋差距过大。检查弱势开局是否仍有调整路线。|

## 立项建议

1. **先验证驾驶的价值。** 固定阵容和敌人，比较纯资源收集与能针对下一波做选择的两个版本。询问玩家为什么选择该路线，观察下一次是否根据敌人改变选择。只看通关率无法区分策略和数值优势。
2. **让集火可读。** 给精英目标加锁定标识，目标死亡时显示自动回切。记录首次正确锁定耗时、误触和漏怪，尤其检查特效密集场景。
3. **保留失败后的打法选择。** 固定局外战力允许立即重试，比较更换武器、调整集火与直接退出的比例。若多数玩家只能等待战力提升，应先调整可选强化和敌人预告。

Steam 的 PC 玩家反馈用于提出设计假设。移动端留存、触控容错和付费意愿需由真机测试验证。

## 数据复核

[评论接口](https://partner.steamgames.com/doc/webapi/IUserReviewsService#GetAppReviews) 汇总使用 languages=["all"]、purchase_type=1、num_per_page=1，读取 query_summary。抽样改用 languages=["schinese"]、filter=1、review_type=1 或 2、num_per_page=50。[当前在线接口](https://api.steampowered.com/ISteamUserStats/GetNumberOfCurrentPlayers/v1/?appid=1637320) 按 App ID 逐一查询。

其余候选及累计评论量（含同系列去重项）：

[Kingdom: Classic](https://store.steampowered.com/app/368230/) 22,870、[Kingdom: New Lands](https://store.steampowered.com/app/496300/) 12,544、[The King is Watching](https://store.steampowered.com/app/2753900/) 11,240、[Rise to Ruins](https://store.steampowered.com/app/328080/) 7,781、[Tower Dominion](https://store.steampowered.com/app/3226530/) 5,826、[Ratropolis](https://store.steampowered.com/app/1108370/) 5,556、[Necrosmith](https://store.steampowered.com/app/1949190/) 5,393、[Ultimate Zombie Defense](https://store.steampowered.com/app/1035510/) 4,864、[Emberward](https://store.steampowered.com/app/2459550/) 4,861、[The Perfect Tower II](https://store.steampowered.com/app/1197260/) 4,575、[Heretic's Fork](https://store.steampowered.com/app/2181610/) 4,157、[Cluckmech Oasis](https://store.steampowered.com/app/2453360/) 3,690、[From Glory To Goo](https://store.steampowered.com/app/2607060/) 1,955、[Grim Nights](https://store.steampowered.com/app/947300/) 1,561、[Necrosmith 2](https://store.steampowered.com/app/2277320/) 1,557、[Lumencraft](https://store.steampowered.com/app/1713810/) 1,296、[Warlords Under Siege](https://store.steampowered.com/app/2091500/) 491
