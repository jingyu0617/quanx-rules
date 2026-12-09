# quanx-rules

Quantumult X 自用分流规则和策略组，由 Claude 维护。

## 文件

| 文件 | 作用 |
|---|---|
| `policy.conf` | 策略组（带图标），整段替换配置文件里的 `[policy]` |
| `rules.list` | 分流规则，作为远程分流引用 |
| `china.list` | 国内应用白名单（3700 多条，全部直连），作为第二个远程分流引用，排在 `rules.list` 下面 |
| `adblock.list` | 广告拦截（约 3.8 万条，指向 AdBlock 组），作为引用放在 `rules.list` 和 `china.list` 之间 |
| `scripts/build_china.py` | 重新生成 `china.list` 的脚本 |
| `scripts/build_adblock.py` | 重新生成 `adblock.list` 的脚本 |
| `icons/` | 自己画的图标（电商、收款） |

## 怎么用

**顺序很重要：先贴策略组，再加规则。** 规则里写的是策略组的名字，配置里没有这些组的话规则会失效。

1. 把 `policy.conf` 的内容整段替换配置文件里的 `[policy]`，保存。
2. 在「分流 → 引用」里添加下面的链接，标签填 `我的规则`，策略偏好保持默认（不要强制），拖到引用列表最上面。

```
https://raw.githubusercontent.com/jingyu0617/quanx-rules/main/rules.list
```

### 国内白名单

再添加一个引用，标签填 `国内白名单`，策略偏好保持默认，放在「我的规则」下面：

```
https://raw.githubusercontent.com/jingyu0617/quanx-rules/main/china.list
```

它来自 blackmatrix7 的 China 名单，但去掉了微软、Outlook、Office 等条目——那份名单把它们算作直连，和这里「微软走代理」的设定冲突。不要直接引用原版。

### 广告拦截

```
https://raw.githubusercontent.com/jingyu0617/quanx-rules/main/adblock.list
```

来自 blackmatrix7 的 AdvertisingLite，去掉了会误伤业务的条目（原版会拦 ads.google.com、bingads.microsoft.com、klaviyo.com、Facebook 像素等）。不要直接引用原版。想临时关掉拦截：把 AdBlock 策略组切到 direct。

## 策略组

原则：**登录账号的走 🏠ISP（固定 IP），看视频、下载这类费流量的走 Proxies。**

| 策略组 | 默认 | 管什么 |
|---|---|---|
| Ecommerce | 🏠ISP | 自己的店、Shopify 后台、Klaviyo、Spoks、Judge.me、Namecheap |
| Finance | 🏠ISP | PayPal、Stripe、Wise、Airwallex、Capital One |
| Facebook | 🏠ISP | Facebook / Instagram / Messenger、广告后台，含 Meta IP 段 |
| Google | 🏠ISP | Google 账号、Google Ads、Merchant Center、Gmail、Google 翻译 |
| Microsoft | 🏠ISP | 微软账号、Microsoft Ads、Bing、Office、OneDrive、GitHub、LinkedIn |
| Outlook | 🏠ISP | Outlook / Hotmail / Office 365 邮箱收发 |
| iCloudMail | Proxies | Apple 邮箱（iCloud 邮件收发服务器） |
| AI | 🏠ISP | ChatGPT、Claude、Gemini、Copilot、Perplexity、Grok 等 |
| Telegram | Proxies | 纸飞机，含官方 IP 段 |
| TikTok | 🏠ISP | （由其他远程规则分配） |
| YouTube | Proxies | （由其他远程规则分配） |
| Apple | 🎯Direct | （由其他远程规则分配） |
| 局域网 | 直连 | 路由器、内网设备 |

收款和银行类（Finance）一旦选定一个出口就不要来回换。如果某个账户一直是用国内网络登录的，就把 Finance 切到 🎯Direct 并保持不变。

## 设计原则（参考别人的仓库后定下的）

1. 只放自己用得到的。广告拦截、国内网站、流媒体这类大分类，直接引用 blackmatrix7 这类有人天天维护的公共列表，不抄进来。
2. 公共列表不照搬。有些列表夹带范围很大的规则（例如把整个云服务器机房的 IP 都划给某个 AI 服务），或者带了 Quantumult X 自己内部要用的地址段，这些都不收。
3. 更具体的域名写在前面，保证例如 Outlook 邮箱不会被更宽的微软规则抢走。

参考：[blackmatrix7/ios_rule_script](https://github.com/blackmatrix7/ios_rule_script)、[curtinp118/QuantumultX](https://github.com/curtinp118/QuantumultX)、[limbopro/Profiles4limbo](https://github.com/limbopro/Profiles4limbo)；图标来自 [Koolson/Qure](https://github.com/Koolson/Qure)。

## 怎么维护

遇到打不开或很慢的网站 / App，把名字和截图（Quantumult X 请求记录里搜它）发给 Claude，Claude 改 `rules.list` 并推送。手机上在「分流 → 引用」里下拉更新一次即可生效。

## 不要做的事

- 不要拦截 `connect.facebook.net`、`googletagmanager.com` 这类域名，会影响自己店铺的像素和广告后台。
- 不要在这里放节点、服务器地址或密码——这个仓库是公开的。
