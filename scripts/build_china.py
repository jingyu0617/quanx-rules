#!/usr/bin/env python3
"""生成 china.list（国内应用白名单，全部直连）。

来源：blackmatrix7/ios_rule_script 的 QuantumultX/China/China.list
处理：去掉和 rules.list 里「走代理」的域名冲突的条目（那份名单把微软、Outlook 等算作直连），策略统一改成 direct。
用法：python3 scripts/build_china.py   （在仓库根目录运行，需要联网）
"""
import sys, urllib.request, datetime, pathlib

SRC = "https://raw.githubusercontent.com/blackmatrix7/ios_rule_script/master/rule/QuantumultX/China/China.list"
ROOT = pathlib.Path(__file__).resolve().parent.parent
# 来源名单里和本仓库策略冲突、需要整条去掉的后缀 / 关键词
DROP_SUFFIX = {"ms", "me.com"}
DROP_KEYWORD = {"microsoft", "officecdn", "beplay"}
# 这些公司的域名由 rules.list 或配置里的专门策略组管，不放进白名单
DROP_CONTAINS = ("microsoft", "windows", "office", "outlook", "hotmail", "xbox", "msft", "skype",
                 "bing.", "msn.", "azure", "onedrive", "github", "linkedin", "google", "gstatic")
TYPES = {"HOST": "host", "HOST-SUFFIX": "host-suffix", "HOST-KEYWORD": "host-keyword",
         "HOST-WILDCARD": "host-wildcard", "USER-AGENT": "user-agent",
         "IP-CIDR": "ip-cidr", "IP6-CIDR": "ip6-cidr"}

def sub(d, suf):
    return d == suf or d.endswith("." + suf)

def main():
    src = sys.argv[1] if len(sys.argv) > 1 else None
    text = open(src, encoding="utf-8").read() if src else urllib.request.urlopen(SRC, timeout=60).read().decode()
    proxied = []
    for l in (ROOT / "rules.list").read_text(encoding="utf-8").splitlines():
        s = l.strip()
        if not s or s.startswith("#"):
            continue
        t, v, p = [x.strip() for x in s.split(",")]
        if t in ("host", "host-suffix") and p != "direct":
            proxied.append(v.lower())
    out, dropped, upstream = [], [], ""
    for l in text.splitlines():
        s = l.strip()
        if s.startswith("# UPDATED:"):
            upstream = s[len("# UPDATED:"):].strip()
        if not s or s.startswith("#"):
            continue
        a = [x.strip() for x in s.split(",")]
        t, v = a[0].upper(), a[1]
        if t not in TYPES:
            dropped.append(s); continue
        lv = v.lower()
        bad = False
        if t in ("HOST", "HOST-SUFFIX", "HOST-WILDCARD"):
            bad = (lv in DROP_SUFFIX or any(sub(lv, p) or sub(p, lv) for p in proxied)
                   or any(k in lv for k in DROP_CONTAINS))
        elif t == "HOST-KEYWORD":
            bad = lv in DROP_KEYWORD or any(lv in p for p in proxied)
        if bad:
            dropped.append(s); continue
        out.append(f"{TYPES[t]}, {v}, direct")
    head = [
        "# NAME: 国内应用白名单（全部直连）",
        "# 自动生成，不要手改；要改请改 scripts/build_china.py 后重新生成。",
        f"# 来源：blackmatrix7/ios_rule_script China.list（上游更新于 {upstream}）",
        f"# 生成日期：{datetime.date.today()}　规则数：{len(out)}　去掉的冲突条目：{len(dropped)}",
        "# 去掉了什么：微软 / Outlook / Office / Xbox / GitHub 等在 rules.list 里走代理的域名，以及 me.com、.ms 这类过宽的后缀。",
        "",
    ]
    (ROOT / "china.list").write_text("\n".join(head + out) + "\n", encoding="utf-8")
    print(f"规则 {len(out)} 条，去掉 {len(dropped)} 条")
    for d in dropped:
        print("  去掉:", d)

if __name__ == "__main__":
    main()
