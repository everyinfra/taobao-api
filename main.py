"""淘宝 API 示例（Taobao API in Python）。

  python main.py search 咖啡机 --out items.csv              # 按关键词搜商品 / search products
  python main.py item "<商品链接>" --out item.json          # 商品详情 / product detail
  python main.py reviews "<商品链接>" --out reviews.csv     # 商品评价 / buyer reviews
  python main.py questions "<商品链接>" --out questions.csv # 问大家 / buyer questions
"""
import argparse

from everyinfra import fetch, report

SORTS = ["relevance", "popular", "price_desc"]


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("search", help="按关键词搜商品 / search products by keyword")
    s.add_argument("keyword")
    s.add_argument("--sort", choices=SORTS, help="排序 / sort order")
    i = sub.add_parser("item", help="商品详情 / one product")
    i.add_argument("url")
    r = sub.add_parser("reviews", help="商品评价 / buyer reviews")
    r.add_argument("url")
    q = sub.add_parser("questions", help="问大家 / buyer questions")
    q.add_argument("url")
    for x in (s, i, r, q):
        x.add_argument("--out", help="存成 .csv 或 .json / write .csv or .json")
    a = p.parse_args()

    if a.cmd == "search":
        params = {"keyword": a.keyword, **({"sort": a.sort} if a.sort else {})}
        rows, charged = fetch("search", params)
    elif a.cmd == "item":
        rows, charged = fetch("product_detail", {"url": a.url})
    elif a.cmd == "reviews":
        rows, charged = fetch("reviews", {"url": a.url})
    else:
        rows, charged = fetch("questions", {"url": a.url})
    report(rows, charged, a.out)


if __name__ == "__main__":
    main()
