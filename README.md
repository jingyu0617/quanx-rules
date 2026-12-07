# quanx-rules

Quantumult X 自用分流规则，由 Claude 维护。

## 怎么用

在 Quantumult X 里：右下角风车 →「分流」→「引用」→ 右上角 ＋，粘贴下面的链接，标签填 `我的规则`，策略偏好保持默认（不要强制，每条规则自己写了走代理还是直连）。加好后把它拖到引用列表最上面。

```
https://raw.githubusercontent.com/jingyu0617/quanx-rules/main/rules.list
```

## 里面有什么

| 分组 | 策略 |
|---|---|
| 局域网（路由器、内网设备） | 直连 |
| 国外 AI 服务（ChatGPT、Claude、Gemini、Copilot、Perplexity、Grok 等），以及它们共用的登录 / 验证服务 | 代理 |
| 微软全家（账号、Outlook、Office 365、OneDrive、Teams、Bing、Azure、Xbox），以及 GitHub、LinkedIn | 代理 |
| 跨境电商后台（vseeboxeast.com、Shopify、PayPal、Stripe、Google 广告后台） | 代理 |
| Facebook / Messenger / Instagram，含 Meta 的 IP 段 | 代理 |
| 被误判的国内站点 | 直连（暂无） |
| 广告 / 追踪 | 拦截（暂无） |

## 设计原则（参考别人的仓库后定下的）

1. 只放自己用得到的。广告拦截、国内网站、流媒体这类大分类，直接引用 blackmatrix7 这类有人天天维护的公共列表，不抄进来。
2. 公共列表不照搬。有些列表夹带范围很大的规则（例如把整个云服务器机房的 IP 都划给某个 AI 服务），或者带了 Quantumult X 自己内部要用的地址段，这些都不收。
3. 每条规则自带策略，一个链接就能用，不需要建策略组。

参考：[blackmatrix7/ios_rule_script](https://github.com/blackmatrix7/ios_rule_script)、[curtinp118/QuantumultX](https://github.com/curtinp118/QuantumultX)、[limbopro/Profiles4limbo](https://github.com/limbopro/Profiles4limbo)

## 怎么维护

遇到打不开或很慢的网站 / App，把名字和截图（Quantumult X 请求记录里搜它）发给 Claude，Claude 改 `rules.list` 并推送。手机上在「分流 → 引用」里下拉更新一次即可生效。

## 不要做的事

- 不要拦截 `connect.facebook.net`、`googletagmanager.com` 这类域名，会影响自己店铺的像素和广告后台。
- 不要在这里放节点、服务器地址或密码——这个仓库是公开的。
