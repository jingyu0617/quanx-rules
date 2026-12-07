# quanx-rules

Quantumult X 自用分流规则，由 Claude 维护。

## 怎么用

在 Quantumult X 里：右下角风车 →「分流」→「引用」→ 右上角 ＋，粘贴下面的链接，标签填 `我的规则`，策略偏好保持默认（不要强制，每条规则自己写了走代理还是直连）。

```
https://raw.githubusercontent.com/jingyu0617/quanx-rules/main/rules.list
```

## 里面有什么

| 分组 | 策略 |
|---|---|
| 国外 AI 服务（ChatGPT、Claude、Gemini 等） | 代理 |
| 跨境电商后台（Shopify、PayPal、Stripe、Google / Microsoft 广告后台、vseeboxeast.com） | 代理 |
| Facebook / Messenger / Instagram，含 Meta 的 IP 段 | 代理 |
| 被误判的国内站点 | 直连（暂无） |
| 广告 / 追踪 | 拦截（暂无） |

## 怎么维护

遇到打不开或很慢的网站 / App，把名字和截图（Quantumult X 请求记录里搜它）发给 Claude，Claude 改 `rules.list` 并推送。手机上在「分流 → 引用」里下拉更新一次即可生效。

## 不要做的事

- 不要拦截 `connect.facebook.net`、`googletagmanager.com` 这类域名，会影响自己店铺的像素和广告后台。
- 不要在这里放节点、服务器地址或密码——这个仓库是公开的。
