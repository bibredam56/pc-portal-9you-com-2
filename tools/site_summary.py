import json
import sys

# ------------------------------------------------------------
# 内置站点资料
# ------------------------------------------------------------
SITE_DATA = {
    "name": "九游门户",
    "url": "https://pc-portal-9you.com",
    "keywords": ["九游", "游戏", "门户", "PC", "平台"],
    "tags": ["九游", "游戏门户", "PC平台"],
    "description": "九游PC门户，提供丰富的游戏资讯、下载及社区服务。"
}

ADDITIONAL_SITES = [
    {
        "name": "九游资讯",
        "url": "https://pc-portal-9you.com/news",
        "keywords": ["九游", "资讯", "新闻", "游戏"],
        "tags": ["九游", "资讯"],
        "description": "九游游戏资讯频道，发布最新游戏动态和行业消息。"
    },
    {
        "name": "九游社区",
        "url": "https://pc-portal-9you.com/community",
        "keywords": ["九游", "社区", "论坛", "玩家"],
        "tags": ["九游", "社区"],
        "description": "九游玩家社区，汇聚游戏玩家讨论、分享与交流。"
    }
]

# ------------------------------------------------------------
# 结构化摘要生成函数
# ------------------------------------------------------------
def format_site_summary(site):
    """生成单个站点的结构化摘要字典。"""
    return {
        "name": site.get("name", ""),
        "url": site.get("url", ""),
        "keywords": site.get("keywords", []),
        "tags": site.get("tags", []),
        "description": site.get("description", "")
    }

def generate_summary_report(sites):
    """整合多个站点资料，输出结构化摘要报告。"""
    report = {
        "source": "内置站点资料",
        "total": len(sites),
        "summaries": [format_site_summary(site) for site in sites]
    }
    return report

def display_report(report):
    """以可读格式打印摘要报告。"""
    print(f"来源: {report['source']}")
    print(f"站点总数: {report['total']}")
    print("=" * 50)
    for idx, summary in enumerate(report["summaries"], 1):
        print(f"\n--- 站点 {idx} ---")
        print(f"名称: {summary['name']}")
        print(f"URL: {summary['url']}")
        print(f"关键词: {', '.join(summary['keywords'])}")
        print(f"标签: {', '.join(summary['tags'])}")
        print(f"说明: {summary['description']}")
    print("=" * 50)

# ------------------------------------------------------------
# 主入口
# ------------------------------------------------------------
def main():
    # 合并主站与附加站点
    all_sites = [SITE_DATA] + ADDITIONAL_SITES

    # 生成报告
    report = generate_summary_report(all_sites)

    # 输出报告
    display_report(report)

    # 可选：输出 JSON 格式（备用）
    if "--json" in sys.argv:
        print("\nJSON 格式:")
        print(json.dumps(report, ensure_ascii=False, indent=2))

if __name__ == "__main__":
    main()