[English](README.md) | [简体中文](README.zh-CN.md) | [العربية](README.ar.md)

# 公开网页目录结构化采集器

[![CI](https://github.com/mrhusiling/public-web-scraper-starter/actions/workflows/ci.yml/badge.svg)](https://github.com/mrhusiling/public-web-scraper-starter/actions/workflows/ci.yml)
[![Live Demo](https://img.shields.io/badge/在线交互演示-mrhusiling.github.io-0284C7?style=flat-square)](https://mrhusiling.github.io/#demo-scraper)

> **把公开的行业名录、商品目录与招聘列表页面，自动采集并去重整理为可分析的成品 Excel 表格，告别手工翻页复制与重复分支数据。**

---

## 执行过程演示与成品预览

![Live Execution Demo](assets/demo.gif)

### 采集前后对比（Before 原始网页卡片 → After 去重成品 Excel）

![Before and After Preview](assets/preview.png)

> **隐私与合规声明**：演示数据中的公司名与域名均采用 `**` 脱敏。本方案**仅面向公开、免登录网页**并控制礼貌请求频率，绝不绕过登录墙、付费墙或验证码。

---

## 适用客户与业务痛点

| 客户场景 | 人工痛点 | 自动化效果 |
| :--- | :--- | :--- |
| **B2B 销售与获客团队** | 手动翻 100+ 页行业名录复制公司、城市与官网，还经常抓到同一家分店 | 按域名自动去重，一键输出干净 `.xlsx` 线索表 |
| **市场与竞品分析** | 定期统计公开产品目录价格与分类 | 输出数值化价格列（`$#,##0.00`）与标准 JSON 数据 |
| **招聘与猎头团队** | 跨多个公开招聘板收集岗位、薪资与区域 | 生成统一表格与可重复运行的 Python 脚本 |

---

## 核心功能与流程图

```mermaid
flowchart LR
    A["公开目录分页 HTML"] --> B["HTML / Playwright 卡片解析"]
    B --> C["域名小写标准化"]
    C --> D{"域名是否已出现?"}
    D -- "是" --> E["剔除重复项并计数"]
    D -- "否" --> F["提取数值报价并写入"]
    F --> G["成品 .xlsx + utf-8-sig .csv + .json"]
```

- **域名级精准去重**：自动剔除相同网站域名的重复分支条目并统计丢弃数量。
- **金额数值标准化**：自动去掉 `$` 和逗号，保证 Excel 可直接排序与求和。
- **多格式一键交付**：同时输出带样式的 `openpyxl` `.xlsx`、`utf-8-sig` `.csv` 与 `.json`。

---

## 核心代码片段

```python
def parse_and_dedupe(html_text: str) -> tuple[list[dict], int]:
    parser = ListingHTMLParser()
    parser.feed(html_text)

    seen_domains: set[str] = set()
    clean_rows: list[dict] = []
    dupes_dropped = 0

    for row in parser.records:
        domain = row.get("domain", "").strip().lower()
        if domain and domain in seen_domains:
            dupes_dropped += 1
            continue
        if domain:
            seen_domains.add(domain)

        rate_num = float(re.sub(r"[^0-9.]", "", row.get("rate", "0")) or 0)
        clean_rows.append({
            "company": row.get("company", ""),
            "city": row.get("city", ""),
            "category": row.get("category", ""),
            "avg_quote_usd": round(rate_num, 2),
            "domain": domain,
        })
    return clean_rows, dupes_dropped
```

---

## 快速运行与单元测试

```bash
pip install -r requirements.txt
python scraper.py
python -m unittest discover -s tests -v
```

---

## 想针对你的目标网址免费试抓 20 行？

通过 [mrhusiling.github.io](https://mrhusiling.github.io/#estimator) 发送公开目录链接与所需字段，即可先免费获得 **20 行实测样例**。
