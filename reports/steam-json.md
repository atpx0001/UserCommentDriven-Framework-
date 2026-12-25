# 《星露谷物语》Steam JSON 接口迁移与分页实测

2026-12-25 UTC · App ID 413150

[旧接口](https://partner.steamgames.com/doc/store/getreviews)已弃用，实测返回 302 跳转商店首页。[新版 GetAppReviews](https://partner.steamgames.com/doc/webapi/IUserReviewsService#GetAppReviews) 匿名请求三次均返回 HTTP 200 和有效 JSON。匿名结果可能缓存 10 分钟，遇到 429 应暂停并退避。

## 复现第一批不推荐评论

```bash
curl -fsSG 'https://api.steampowered.com/IUserReviewsService/GetAppReviews/v1/' \
  --data-urlencode 'input_json={"appid":413150,"languages":["schinese"],"filter":1,"review_type":2,"purchase_type":1,"num_per_page":100}'
```

按创建时间倒序，包含全部购买来源。读取 response.reviews，把 response.cursor 原值作为下一次 input_json 的 cursor 字段，仍由 curl 整体编码。切换推荐组时删除 cursor，把 review_type 改为 1。动态排序会影响复测样本。

| 组别 | 返回 | 非空正文 | 非空且发评时超过 600 分钟 |
| --- | ---: | ---: | ---: |
| 不推荐第一页 | 100 | 100 | 67 |
| 不推荐第二页 | 100 | 99 | 56 |
| 推荐第一页 | 100 | 100 | 71 |
| 合计 | 300 | 299 | 194 |

300 个 recommendationid 均唯一，language 均为 schinese，voted_up 与请求分组一致。时长使用 author.playtime_at_review。语言标签不保证正文语言，分组采样无法推算整体好评率。仅验证两页衔接，未抓取全量。

## 体验线索

以下编号为评论 ID，按非空样本抽查。建议先验证可选引导，兼顾喜欢探索与容易迷失的玩家。

- **核心玩法爽点**　244587388 提到工作后种田养鸡很放松。244585558 喜欢自行摸索和 NPC 剧情。
- **挫败感来源**　244012061 认为引导过深。可测试在玩家长时间没有进展时提供可关闭的提示，观察首次独立完成目标的时间。
- **UI 与交互**　244449601 批评操控和攻击反馈。241708501 反馈联机进屋黑屏，需单独复现联机场景切换。
- **玩家许愿**　244195811、231951188、230376903 希望支持创意工坊。可先测试从查找模组到首次启动的操作成本。

240854748 虽标为不推荐，正文却在赞扬游戏。分析痛点前应核对正文，避免把推荐标签直接当作情绪。
