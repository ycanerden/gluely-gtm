from test_campaign import Case, TODAY, rows, write_csv
from visibility import ANSWERS, PAGES, geo, inspect_html, seo


class Visibility(Case):
    def test_domain_and_mention_counts(self):
        group = geo(self.base / "search/answers.csv", "Harborline", "harborline.example", TODAY)["groups"][0]
        self.assertEqual(group["samples"], 4)
        self.assertEqual(group["mentions"]["count"], 2)
        self.assertEqual(group["citations"], dict(count=1, of=3, percent=33.33))
        self.assertEqual(group["unknown_citations"], 1)

    def test_domain_boundary_and_repeated_links(self):
        f = self.base / "search/answers.csv"
        captures = rows(f, ANSWERS)
        captures[0]["citations"] = "https://harborline.example.fake.example|https://notharborline.example"
        captures[0]["answer"] = "https://harborline.example"
        captures[1]["citations"] = "https://docs.harborline.example/a|https://harborline.example/b"
        captures[2]["model"] = "other"
        write_csv(f, ANSWERS, captures)
        g = geo(f, "Harborline", "www.harborline.example", TODAY)["groups"]
        self.assertEqual(len(g), 2)
        x = next(r for r in g if r["samples"] == 3)
        self.assertEqual(x["mentions"]["count"], 1)
        self.assertEqual(x["citations"]["count"], 1)
        self.assertFalse(x["runs"][0]["cited"])
        self.assertEqual(len(x["runs"][1]["own_urls"]), 2)

    def test_invalid_captures(self):
        f = self.base / "search/answers.csv"
        base = rows(f, ANSWERS)
        for kw in ({"source": base[1]["source"]}, {"answer": ""}, {"date": "2027-01-01"},
                   {"run_id": base[2]["run_id"]}, {"citations": "javascript:alert(1)"}, {"citations": ""}):
            write_csv(f, ANSWERS, [dict(base[0], **kw)] + base[1:])
            with self.assertRaises(ValueError):
                geo(f, "Harborline", "harborline.example", TODAY)

    def test_all_citations_missing(self):
        f = self.base / "search/answers.csv"
        write_csv(f, ANSWERS, [dict(row, citations="unknown") for row in rows(f, ANSWERS)])
        self.assertIsNone(geo(f, "Harborline", "harborline.example", TODAY)["groups"][0]["citations"]["percent"])

    def test_peer_comparison(self):
        d = seo(self.base / "search/pages.csv")
        self.assertEqual(d["impressions"], 2500)
        self.assertEqual(d["pages"][0]["peer_ctr"], 4.5)
        self.assertIsNone(d["pages"][1]["peer_ctr"])

    def test_bad_pages_export(self):
        f = self.base / "search/pages.csv"
        items = rows(f, PAGES)
        for bad in ({"Position": "nan"}, {"Impressions": "0"}, {"Clicks": "5000"},
                    {"Top pages": items[1]["Top pages"]}):
            write_csv(f, PAGES, [dict(items[0], **bad)] + items[1:])
            with self.assertRaises(ValueError):
                seo(f)

    def test_inspect_saved_html(self):
        f = self.base / "search/territories.html"
        result = inspect_html(f, "https://harborline.example/territories")
        self.assertEqual(result["inspect"], ["noindex_in_meta"])
        self.assertEqual(result["other_internal_links"], ["https://harborline.example/handoffs"])
        f.write_text('<meta name="googlebot" content="index, max-snippet: 0"><h1>x</h1>'
                     '<link rel="canonical" href="/other"><a href="javascript:alert(1)">hello</a>')
        result = inspect_html(f, "https://harborline.example/")
        self.assertEqual(result["inspect"], ["missing_title_in_snapshot", "snippet_restricted_in_meta",
                                             "canonical_points_elsewhere"])
        self.assertFalse(result["other_internal_links"])
