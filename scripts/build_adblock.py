#!/usr/bin/env python3
"""生成 adblock.list（广告 / 追踪拦截，策略指向 AdBlock 组）。

来源：blackmatrix7/ios_rule_script 的 QuantumultX/AdvertisingLite/AdvertisingLite.list
处理：去掉会误伤业务的条目——凡是和 rules.list 里的域名有重叠的（Google Ads、Microsoft Ads、
Facebook 像素、PayPal、Shopify、Klaviyo 等），以及 Google 统计 / 广告投放相关域名，一律不拦。
用法：python3 scripts/build_adblock.py [本地源文件]   （在仓库根目录运行）
"""
import sys, re, urllib.request, datetime, pathlib

SRC = "https://raw.githubusercontent.com/blackmatrix7/ios_rule_script/master/rule/QuantumultX/AdvertisingLite/AdvertisingLite.list"
ROOT = pathlib.Path(__file__).resolve().parent.parent
# 自己做广告和店铺要用到的，绝不拦
KEEP = re.compile(r"googletagmanager|google-analytics|googleanalytics|doubleclick|googlesyndication|googleadservices|"
                  r"shopify|klaviyo|judge\.me|spoks|clarity\.ms|paypal|stripe|facebook|fbcdn|instagram|"
                  r"microsoft|bing|linkedin|licdn|tiktok|telegram|namecheap|wise\.com|airwallex")
DROP_KEYWORD = {"adwords", "adservice", "analytics", "pixel", "track", "tracking"}
# 上游没有收、自己补的：苹果广告平台（News、股市等自带 App 和部分第三方 App 里的苹果广告）
EXTRA = ["host-suffix, iadsdk.apple.com, AdBlock", "host-suffix, iadcontent.apple.com, AdBlock"]
TYPES = {"HOST": "host", "HOST-SUFFIX": "host-suffix", "HOST-KEYWORD": "host-keyword",
         "HOST-WILDCARD": "host-wildcard", "USER-AGENT": "user-agent",
         "IP-CIDR": "ip-cidr", "IP6-CIDR": "ip6-cidr"}

def sub(d, s):
    return d == s or d.endswith("." + s)

def main():
    src = sys.argv[1] if len(sys.argv) > 1 else None
    text = open(src, encoding="utf-8").read() if src else urllib.request.urlopen(SRC, timeout=90).read().decode()
    mine = []
    for l in (ROOT / "rules.list").read_text(encoding="utf-8").splitlines():
        s = l.strip()
        if not s or s.startswith("#"):
            continue
        t, v, p = [x.strip() for x in s.split(",")]
        if t in ("host", "host-suffix"):
            mine.append(v.lower())
    out, dropped, upstream = [], 0, ""
    for l in text.splitlines():
        s = l.strip()
        if s.startswith("# UPDATED:"):
            upstream = s[len("# UPDATED:"):].strip()
        if not s or s.startswith("#"):
            continue
        a = [x.strip() for x in s.split(",")]
        t, v = a[0].upper(), a[1]
        lv = v.lower()
        bad = t not in TYPES
        if not bad and t in ("HOST", "HOST-SUFFIX", "HOST-WILDCARD"):
            bad = bool(KEEP.search(lv)) or any(sub(lv, m) or sub(m, lv) for m in mine)
        elif not bad and t == "HOST-KEYWORD":
            bad = lv in DROP_KEYWORD or bool(KEEP.search(lv)) or any(lv in m for m in mine)
        elif not bad and t == "USER-AGENT":
            bad = bool(KEEP.search(lv))
        if bad:
            dropped += 1; continue
        out.append(f"{TYPES[t]}, {v}, AdBlock")
    head = [
        "# NAME: 广告拦截（指向 AdBlock 策略组）",
        "# 自动生成，不要手改；要改请改 scripts/build_adblock.py 后重新生成。",
        f"# 来源：blackmatrix7/ios_rule_script AdvertisingLite.list（上游更新于 {upstream}）",
        f"# 生成日期：{datetime.date.today()}　规则数：{len(out)}　为保护业务去掉的条目：{dropped}",
        "# 不拦什么：Google Ads / 统计、Microsoft Ads、Facebook 像素、PayPal、Shopify、Klaviyo 等自己做生意要用的域名。",
        "",
    ]
    out = EXTRA + out
    (ROOT / "adblock.list").write_text("\n".join(head + out) + "\n", encoding="utf-8")
    print(f"规则 {len(out)} 条，去掉 {dropped} 条")

if __name__ == "__main__":
    main()
