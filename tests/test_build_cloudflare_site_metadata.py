import json
import re
import subprocess
import sys
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
BUILD_SCRIPT = ROOT / "scripts" / "build_cloudflare_site.py"
DIST = ROOT / "dist"
BASE_URL = "https://takalenny-blip.github.io/ai-project"


class ArticleSeoMetadataTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        subprocess.run([sys.executable, str(BUILD_SCRIPT)], cwd=ROOT, check=True)

    def assert_article_metadata(self, permalink, expected_title):
        html = (DIST / permalink).read_text(encoding="utf-8")
        expected_url = f"{BASE_URL}/{permalink}"
        self.assertIn(f"<title>{expected_title}</title>", html)
        expected_descriptions = {
            "ai-blog-start.html": "AIとのやりとりからブログ制作の仕組みを考え始めた記録。Claudeのブラウザ操作をきっかけに、GeminiやPythonでの自動化、経験を記事として残す発想につながっていく。",
            "vaio-p-again-and-beyond.html": "VAIO Pをもう一度動かすためにDebianを導入し、環境を整えた記録。DIGA／DiMORAの番組予約情報を扱う自動化テストを通して、試行錯誤と次の発想を振り返る。",
            "github-ai-conversation.html": "AIとの会話をそのまま残したい。そんな思いからGitHubを共有場所として試し、保存漏れや確認ミスを経て、直チャットの保存や作業状態を確かめる仕組みを整えていった記録。AIと試行錯誤した過程を紹介する。",
            "ai-trial-and-record.html": "AIと一緒に試し、結果や失敗を確かめ、経験を記録して次の作業につなげる。ブログ制作や古いPCの再活用、GitHubでの作業管理を通して学んだ、AIとの付き合い方を紹介する。",
            "ai-try-music-001.html": "ChatGPTで音楽の方向性や構成、生成指示文を考え、Geminiでオリジナル曲『Piston and Steel』を完成させた制作体験。",
            "ai-try-contact-form.html": "コメント欄の導入を検討して断念し、Tallyでお問い合わせフォームを作成。GitHub Pagesへの設置、表示調整、送信テストまで、AIと一緒に進めた記録。",
            "marutoku-recbox-hdd-expansion-01.html": "RECBOX（HDL-AA4）の保存容量を増やすため、中古のSynology 12TB HDDと玄人志向のHDDケースを選び、購入するまでの経緯を紹介する。",
        }
        self.assertIn(
            f'<meta name="description" content="{expected_descriptions[permalink]}">',
            html,
        )
        self.assertIn(
            f'<meta property="og:description" content="{expected_descriptions[permalink]}">',
            html,
        )
        self.assertNotEqual(expected_descriptions[permalink], expected_title)
        self.assertIn(f'<link rel="canonical" href="{expected_url}">', html)
        self.assertIn(f'<meta property="og:title" content="{expected_title}">', html)
        self.assertIn(f'<meta property="og:url" content="{expected_url}">', html)
        self.assertIn(
            '<meta property="og:image" content="https://takalenny-blip.github.io/ai-project/images/taka-blog-banner.jpg">',
            html,
        )
        self.assertIn('<meta name="twitter:card" content="summary_large_image">', html)

    def test_series_title_and_article_parts_are_rendered_consistently(self):
        expected_parts = {
            "ai-blog-start.html": "第1部｜経験ログ",
            "vaio-p-again-and-beyond.html": "第2部｜VAIO P",
            "github-ai-conversation.html": "第3部｜GitHub",
            "ai-trial-and-record.html": "総括・実践ガイドのご案内",
        }
        for permalink, part in expected_parts.items():
            with self.subTest(permalink=permalink):
                html = (DIST / permalink).read_text(encoding="utf-8")
                self.assertIn("AIと一緒に。無料で試して、残して、育てる", html)
                self.assertIn(f'<p class="eyebrow">{part}</p>', html)
                self.assertIn('<section class="series-banner" aria-labelledby="series-title">', html)
                self.assertIn('<p class="series-kicker">AI実践シリーズ｜全3部作＋総括ガイド</p>', html)
                self.assertIn('<h2 class="series-title" id="series-title">AIと一緒に。無料で試して、残して、育てる</h2>', html)
                series_nav_match = re.search(
                    r'<nav class="series-links" aria-label="シリーズ全記事">(.*?)</nav>',
                    html,
                    re.DOTALL,
                )
                self.assertIsNotNone(series_nav_match)
                series_nav = series_nav_match.group(1)
                self.assertEqual(series_nav.count('aria-current="page"'), 1)
                self.assertIn(f'href="{permalink}" aria-current="page"', series_nav)
                for other_permalink in expected_parts:
                    if other_permalink != permalink:
                        self.assertNotIn(f'href="{other_permalink}" aria-current="page"', series_nav)
                self.assertIn('href="ai-blog-start.html"', html)
                self.assertIn('href="vaio-p-again-and-beyond.html"', html)
                self.assertIn('href="github-ai-conversation.html"', html)
                self.assertIn('href="ai-trial-and-record.html"', html)
        home = (DIST / "index.html").read_text(encoding="utf-8")
        self.assertIn("AIと一緒に。無料で試して、残して、育てる", home)
        self.assertIn('<p class="series-kicker">AI実践シリーズ｜全3部作＋総括ガイド</p>', home)
        self.assertIn('<p class="part">第1章</p><h2>「便利そうだな」から始まった</h2>', home)
        self.assertIn('<p class="part">第2章</p><h2>もう一度動かしてみた――その先で考えたこと</h2>', home)
        self.assertIn('<p class="part">第3章</p><h2>AIとのやりとりを「残るもの」にしていった</h2>', home)
        self.assertIn('<p class="part">総括・実践ガイド</p>', home)
        self.assertNotIn("{SERIES_TITLE}", home)

    def test_blog_0014_recbox_hdd_article_and_affiliate_are_built(self):
        permalink = "marutoku-recbox-hdd-expansion-01.html"
        html = (DIST / permalink).read_text(encoding="utf-8")
        self.assertIn("<title>丸得情報｜RECBOXにHDD増設・第1回｜HDL-AA4に中古12TB HDDを導入する</title>", html)
        disclosure = "※この記事には、楽天アフィリエイト広告が含まれています。"
        self.assertIn(disclosure, html)
        self.assertLess(html.index(disclosure), html.index("<h2>RECBOXの保存容量が足りなくなってきた</h2>"))
        self.assertIn('<p class="eyebrow">丸得情報｜RECBOXにHDD増設・第1回</p>', html)
        self.assertIn("現在の使用量は約3.4TB", html)
        self.assertIn("Synology HAT5300-12T", html)
        self.assertIn("41,580円", html)
        self.assertIn("a8mat=4BGTLL+7HPDTE+2HOM+BWGDT", html)
        self.assertIn("https://thumbnail.image.rakuten.co.jp/@0_mall/biccamera/cabinet/product/6698/00000009537498_a01.jpg?_ex=64x64", html)
        self.assertIn("https://www17.a8.net/0.gif?a8mat=4BGTLL+7HPDTE+2HOM+BWGDT", html)
        self.assertIn('href="https://takalenny-blip.github.io/ai-project/marutoku-recbox-diga.html"', html)
        self.assertIn('href="https://note.com/gifted_iris4353/n/n51d89ed6146c"', html)
        self.assertEqual(html.count("<h2>AIとの協働を、もっと続けていくために</h2>"), 1)
        # BLOG-0017 is now public: canonical page, article lists, and sitemaps
        # must all include the approved permalink.
        blog17_permalink = "marutoku-recbox-hdd-expansion-03.html"
        collection = (DIST / "marutoku.html").read_text(encoding="utf-8")
        self.assertIn(f'href="{blog17_permalink}"', collection)
        article = DIST / blog17_permalink
        self.assertTrue(article.is_file())
        article_html = article.read_text(encoding="utf-8")
        self.assertIn('<link rel="canonical" href="https://takalenny-blip.github.io/ai-project/' + blog17_permalink + '">', article_html)
        self.assertIn('<meta property="og:url" content="https://takalenny-blip.github.io/ai-project/' + blog17_permalink + '">', article_html)
        self.assertNotIn('name="robots" content="noindex', article_html)
        self.assertIn("HVL-RS4に12TBのUSB HDDを増設し", article_html)
        self.assertFalse((DIST / ("preview-" + blog17_permalink)).exists())

        homepage = (DIST / "index.html").read_text(encoding="utf-8")
        collection = (DIST / "marutoku.html").read_text(encoding="utf-8")
        articles = (DIST / "articles.html").read_text(encoding="utf-8")
        html_sitemap = (DIST / "sitemap.html").read_text(encoding="utf-8")
        xml_sitemap = (DIST / "sitemap.xml").read_text(encoding="utf-8")
        # The homepage shows only the three newest cards; BLOG-0020 now
        # naturally displaces BLOG-0017 there, while full indexes retain it.
        for public_index in (collection, articles, html_sitemap, xml_sitemap):
            self.assertIn(blog17_permalink, public_index)

        self.assertIn(blog17_permalink, collection)

        # BLOG-0020 is the newest media-management article and must be
        # generated with its approved title, canonical URL, and category link.
        blog20_permalink = "ai-media-management-03-movie-video.html"
        blog20 = (DIST / blog20_permalink).read_text(encoding="utf-8")
        self.assertIn("<title>生成AIで始めるメディア管理③映画・映像｜DIGAとRECBOXで録画番組を保存・整理する</title>", blog20)
        self.assertIn(f'<link rel="canonical" href="https://takalenny-blip.github.io/ai-project/{blog20_permalink}">', blog20)
        self.assertIn('href="media-management.html">メディア管理の記事一覧を見る</a>', blog20)
        self.assertIn('href="https://takalenny-blip.github.io/ai-project/marutoku-recbox-diga.html"', blog20)
        self.assertEqual(blog20.count('href="https://note.com/gifted_iris4353/n/n51d89ed6146c"'), 1)
        self.assertIn(blog20_permalink, (DIST / "media-management.html").read_text(encoding="utf-8"))
        self.assertIn(blog20_permalink, (DIST / "articles.html").read_text(encoding="utf-8"))
        self.assertIn(blog20_permalink, (DIST / "sitemap.xml").read_text(encoding="utf-8"))

    def test_movie_recommendation_collection_lists_both_public_movies(self):
        collection = (DIST / "recommendations-movie.html").read_text(encoding="utf-8")
        for permalink in (
            "recommended-movies-00001-school-of-rock.html",
            "recommended-movies-00002-makkhi.html",
        ):
            with self.subTest(permalink=permalink):
                self.assertIn(f'href="{permalink}"', collection)

    def test_blog_0004_four_panel_manga_is_rendered(self):
        html = (DIST / "ai-trial-and-record.html").read_text(encoding="utf-8")
        self.assertIn('<figure class="blog4-manga">', html)
        self.assertIn(
            'src="https://raw.githubusercontent.com/takalenny-blip/ai-project/main/docs/%E4%BC%81%E7%94%BB/BLOG-0004/images/blog-0004-four-panel.png"',
            html,
        )
        self.assertIn('alt="AIと試し、結果を確かめ、経験を記録して次につなげる流れを描いた4コマ漫画"', html)
        self.assertIn("試して、確かめて、記録する。AIとの実践で大切にしていること。", html)

    def test_blog_0001_metadata_matches_its_own_url_and_title(self):
        self.assert_article_metadata(
            "ai-blog-start.html",
            "第1部｜AIとのやりとりを残してみる――それは「便利そうだな」から始まった",
        )

    def test_blog_0002_metadata_matches_its_own_url_and_title(self):
        self.assert_article_metadata(
            "vaio-p-again-and-beyond.html",
            "第2部｜もう一度動かしてみた――その先で考えたこと",
        )

    def test_blog_0003_metadata_matches_its_own_url_and_title(self):
        self.assert_article_metadata(
            "github-ai-conversation.html",
            "第3部｜GitHub編：AIとのやりとりを、どうやって「残るもの」にしていったか",
        )

    def test_blog_0004_metadata_matches_its_own_url_and_title(self):
        self.assert_article_metadata(
            "ai-trial-and-record.html",
            "総括・実践ガイドのご案内｜AIを使うなら、会話だけで終わらせない。試行錯誤から学んだこと",
        )

    def test_blog_0012_metadata_matches_its_own_url_and_title(self):
        self.assert_article_metadata(
            "ai-try-contact-form.html",
            "AIとやってみる｜ブログにお問い合わせフォームを設置してみた",
        )

    def test_blog_0009_metadata_matches_its_own_url_and_title(self):
        self.assert_article_metadata(
            "ai-try-music-001.html",
            "AIとやってみる 音楽編｜ChatGPTとGeminiでオリジナル曲を作ってみた",
        )


    def test_blog_0012_contact_form_article_content_and_navigation(self):
        html = (DIST / "ai-try-contact-form.html").read_text(encoding="utf-8")
        self.assertIn("<h1>AIとやってみる｜ブログにお問い合わせフォームを設置してみた</h1>", html)
        self.assertIn("Ziscus", html)
        self.assertIn("Tally", html)
        self.assertIn("Fair Use Policyの範囲内", html)
        self.assertIn('href="https://takalenny-blip.github.io/ai-project/contact.html"', html)
        self.assertIn("名前とE-mailを任意項目に変更", html)
        self.assertIn("問い合わせを公開したい場合も、投稿者の許可なく公開することはしない", html)
        self.assertIn('href="https://note.com/gifted_iris4353/n/n51d89ed6146c"', html)
        self.assertIn('href="ai-try.html">シリーズの入口</a>', html)
        self.assertIn('aria-current="page" href="ai-try-contact-form.html">ブログ運営編</a>', html)

    def test_blog_0009_embeds_the_audio_and_describes_the_chatgpt_to_gemini_pivot(self):
        html = (DIST / "ai-try-music-001.html").read_text(encoding="utf-8")
        self.assertIn('<audio controls preload="metadata"', html)
        self.assertIn('src="audio/Piston_and_Steel.mp3"', html)
        self.assertIn("Piston and Steel（約3分）", html)
        self.assertIn("ChatGPTのファイル制限", html)
        self.assertIn("曲全体も単調", html)
        self.assertNotIn("音楽編①", html)
        self.assertTrue((DIST / "audio" / "Piston_and_Steel.mp3").is_file())

    def test_ai_try_series_has_separate_novel_and_music_entries(self):
        html = (DIST / "ai-try.html").read_text(encoding="utf-8")
        self.assertIn(">小説編</span>", html)
        self.assertIn(">音楽編</span>", html)
        self.assertIn(">ブログ運営編</span>", html)
        self.assertIn('href="ai-try-contact-form.html"', html)
        self.assertIn('href="ai-try-novel.html"', html)
        self.assertIn('href="ai-try-music.html"', html)
        self.assertNotIn('href="manga-to-novel-with-ai.html"', html)
        self.assertNotIn('href="ai-try-music-001.html"', html)
        self.assertNotIn("現在は小説編を公開しています", html)
        self.assertNotIn("小説編①", html)
        self.assertNotIn("音楽編①", html)

    def test_ai_try_category_pages_list_articles_and_link_back_to_series(self):
        novel = (DIST / "ai-try-novel.html").read_text(encoding="utf-8")
        music = (DIST / "ai-try-music.html").read_text(encoding="utf-8")
        self.assertIn("<h1>小説編</h1>", novel)
        self.assertIn('href="manga-to-novel-with-ai.html"', novel)
        self.assertIn("AIとマンガ制作から小説の完成まで", novel)
        self.assertIn('href="ai-try.html">AIとやってみるへ戻る</a>', novel)
        self.assertIn("<h1>音楽編</h1>", music)
        self.assertIn('href="ai-try-music-001.html"', music)
        self.assertIn("Piston and Steel", music)
        self.assertIn('href="ai-try.html">AIとやってみるへ戻る</a>', music)

    def test_canonical_pages_have_consistent_social_metadata_and_valid_json_ld(self):
        expected_types = {
            "index.html": ("website", "WebSite"),
            "ai-blog-start.html": ("article", "BlogPosting"),
            "vaio-p-again-and-beyond.html": ("article", "BlogPosting"),
            "github-ai-conversation.html": ("article", "BlogPosting"),
            "ai-trial-and-record.html": ("article", "BlogPosting"),
            "ai-try-music-001.html": ("article", "BlogPosting"),
            "ai-try-contact-form.html": ("article", "BlogPosting"),
            "ai-try-novel.html": ("website", "WebPage"),
            "ai-try-music.html": ("website", "WebPage"),
            "about.html": ("website", "AboutPage"),
            "privacy.html": ("website", "PrivacyPolicy"),
            "sitemap.html": ("website", "WebPage"),
        }
        for permalink, (og_type, schema_type) in expected_types.items():
            with self.subTest(permalink=permalink):
                html = (DIST / permalink).read_text(encoding="utf-8")
                self.assertIn(f'<meta property="og:type" content="{og_type}">', html)
                self.assertIn('<meta property="og:title" content="', html)
                self.assertIn('<meta property="og:description" content="', html)
                self.assertIn('<meta property="og:url" content="', html)
                self.assertIn(
                    '<meta property="og:image" content="https://takalenny-blip.github.io/ai-project/images/taka-blog-banner.jpg">',
                    html,
                )
                self.assertIn('<meta property="og:image:alt" content="たか’sブログのサイトバナー">', html)
                self.assertIn('<meta name="twitter:card" content="summary_large_image">', html)
                matches = re.findall(
                    r'<script type="application/ld\+json">(.*?)</script>',
                    html,
                    re.DOTALL,
                )
                self.assertEqual(len(matches), 1)
                schema = json.loads(matches[0])
                self.assertEqual(schema["@context"], "https://schema.org")
                self.assertEqual(schema["@type"], schema_type)
                self.assertEqual(schema["inLanguage"], "ja-JP")
                self.assertIn("url", schema)
                self.assertNotIn(r"\n", matches[0])

    def test_homepage_has_website_social_metadata(self):
        html = (DIST / "index.html").read_text(encoding="utf-8")
        self.assertIn('<meta property="og:type" content="website">', html)
        self.assertIn('<meta property="og:title" content="たか’sブログ">', html)
        self.assertIn(
            '<meta property="og:url" content="https://takalenny-blip.github.io/ai-project/">',
            html,
        )
        self.assertIn(
            '<meta property="og:image" content="https://takalenny-blip.github.io/ai-project/images/taka-blog-banner.jpg">',
            html,
        )
        self.assertIn('<meta name="twitter:card" content="summary_large_image">', html)

    def test_html_sitemap_lists_every_canonical_public_html_page(self):
        sitemap = (DIST / "sitemap.html").read_text(encoding="utf-8")
        self.assertIn("<title>サイトマップ｜たか’sブログ</title>", sitemap)
        self.assertIn('rel="canonical" href="https://takalenny-blip.github.io/ai-project/sitemap.html"', sitemap)
        public_page_count = 0
        for page_path in sorted(DIST.glob("*.html")):
            if page_path.name == "sitemap.html":
                continue
            page_html = page_path.read_text(encoding="utf-8")
            canonical = re.search(r'<link rel="canonical" href="([^"]+)"', page_html)
            title = re.search(r"<title>(.*?)</title>", page_html, re.DOTALL)
            if not canonical or not title:
                self.assertNotIn(page_path.name, sitemap)
                continue
            if not canonical.group(1).startswith(BASE_URL):
                self.assertNotIn(page_path.name, sitemap)
                continue
            public_page_count += 1
            expected_href = "./" if page_path.name == "index.html" else page_path.name
            self.assertIn(f'href="{expected_href}">{title.group(1)}</a>', sitemap)
        self.assertGreaterEqual(public_page_count, 4)
        self.assertIn('href="./">たか’sブログ</a>', sitemap)


    def test_robots_txt_has_real_line_breaks_and_xml_sitemap_reference(self):
        robots = (DIST / "robots.txt").read_text(encoding="utf-8")
        self.assertEqual(
            robots,
            "User-agent: *\nAllow: /\n\nSitemap: https://takalenny-blip.github.io/ai-project/sitemap.xml\n",
        )


    def test_xml_sitemap_contains_all_canonical_content_pages_and_excludes_temporary_pages(self):
        sitemap = ET.fromstring((DIST / "sitemap.xml").read_text(encoding="utf-8"))
        namespace = {"sm": "http://www.sitemaps.org/schemas/sitemap/0.9"}
        urls = {
            node.text
            for node in sitemap.findall("sm:url/sm:loc", namespace)
        }
        expected = {
            f"{BASE_URL}/",
            f"{BASE_URL}/ai-blog-start.html",
            f"{BASE_URL}/vaio-p-again-and-beyond.html",
            f"{BASE_URL}/github-ai-conversation.html",
            f"{BASE_URL}/ai-trial-and-record.html",
            f"{BASE_URL}/ai-try.html",
            f"{BASE_URL}/articles.html",
            f"{BASE_URL}/ai-try-novel.html",
            f"{BASE_URL}/manga-to-novel-with-ai.html",
            f"{BASE_URL}/recommend-music-00001-the-street-sliders.html",
            f"{BASE_URL}/recommended-movies-00001-school-of-rock.html",
            f"{BASE_URL}/recommended-manga-anime-001-tate-no-kuni.html",
            f"{BASE_URL}/marutoku-003-choshu-battery-settings.html",
            f"{BASE_URL}/ai-try-music-001.html",
            f"{BASE_URL}/ai-try-music.html",
            f"{BASE_URL}/ai-try-contact-form.html",
            f"{BASE_URL}/marutoku-001-solar-battery-after-fit.html",
            f"{BASE_URL}/recommendations-manga.html",
            f"{BASE_URL}/recommendations-movie.html",
            f"{BASE_URL}/ai-environment.html",
            f"{BASE_URL}/recommendations.html",
            f"{BASE_URL}/marutoku-recbox-diga.html",
            f"{BASE_URL}/recommendations-music.html",
            f"{BASE_URL}/marutoku.html",
            f"{BASE_URL}/marutoku-recbox-hdd-expansion-01.html",
            f"{BASE_URL}/about.html",
            f"{BASE_URL}/contact.html",
            f"{BASE_URL}/privacy.html",
        }
        self.assertEqual(urls, expected)
        self.assertNotIn(f"{BASE_URL}/sitemap.html", urls)
        self.assertNotIn(f"{BASE_URL}/quote-samples.html", urls)

    def test_temporary_quote_samples_page_is_noindex(self):
        html = (DIST / "quote-samples.html").read_text(encoding="utf-8")
        self.assertIn('<meta name="robots" content="noindex,follow">', html)
        xml_sitemap = (DIST / "sitemap.xml").read_text(encoding="utf-8")
        html_sitemap = (DIST / "sitemap.html").read_text(encoding="utf-8")
        self.assertNotIn("quote-samples.html", xml_sitemap)
        self.assertNotIn("quote-samples.html", html_sitemap)

    def test_generated_pages_have_alt_text_for_images_and_valid_local_image_paths(self):
        for page_path in sorted(DIST.glob("*.html")):
            with self.subTest(page=page_path.name):
                html = page_path.read_text(encoding="utf-8")
                for tag in re.findall(r"<img\b[^>]*>", html, re.IGNORECASE):
                    self.assertRegex(tag, r"""\balt=["\'][^"\']*["\']""")
                for image_name in re.findall(r'src="images/([^"]+)"', html):
                    self.assertTrue(
                        (DIST / "images" / image_name).is_file(),
                        f"{page_path.name} references missing image {image_name}",
                    )


    def test_navigation_links_use_accessible_unified_colors_and_keyboard_focus(self):
        for permalink in (
            "index.html",
            "ai-blog-start.html",
            "vaio-p-again-and-beyond.html",
            "github-ai-conversation.html",
            "ai-trial-and-record.html",
            "about.html",
            "contact.html",
            "ai-try-contact-form.html",
            "privacy.html",
            "sitemap.html",
        ):
            html = (DIST / permalink).read_text(encoding="utf-8")
            self.assertIn('<style id="accessible-link-colors">', html)
            self.assertIn("color: #9fd7ff;", html)
            self.assertIn("color: #ffffff;", html)
            self.assertIn("outline: 3px solid #ffd166;", html)
            self.assertNotIn('id="accessible-link-colors"\\n</head>', html)

    def test_sidebar_and_footer_navigation_are_generated(self):
        for permalink in (
            "index.html",
            "ai-blog-start.html",
            "vaio-p-again-and-beyond.html",
            "github-ai-conversation.html",
            "ai-trial-and-record.html",
        ):
            html = (DIST / permalink).read_text(encoding="utf-8")
            self.assertIn('<nav class="sidebar-section" aria-label="記事を探す">', html)
            self.assertIn("最近の記事", html)
            self.assertIn('href="about.html">ブログについて</a>', html)
            self.assertIn('href="contact.html">お問い合わせ</a>', html)
            self.assertIn('href="privacy.html">プライバシーポリシー</a>', html)
            self.assertIn('aria-label="フッターナビゲーション"', html)

    def test_sidebar_limits_recent_posts_and_exposes_theme_indexes(self):
        expected_recent = [
            "recommend-music-00002-trident-continue.html",
            "marutoku-recbox-hdd-expansion-01.html",
            "marutoku-003-choshu-battery-settings.html",
            "ai-try-contact-form.html",
            "marutoku-recbox-diga.html",
        ]
        expected_themes = [
            "ai-environment.html",
            "ai-try.html",
            "marutoku.html",
            "recommendations-music.html",
            "recommendations-movie.html",
            "recommendations-manga.html",
        ]
        for permalink in ("index.html", "marutoku-recbox-hdd-expansion-01.html"):
            with self.subTest(permalink=permalink):
                html = (DIST / permalink).read_text(encoding="utf-8")
                sidebar = re.search(
                    r'<nav class="sidebar-section" aria-label="記事を探す">(.*?)</nav>',
                    html,
                    re.DOTALL,
                )
                self.assertIsNotNone(sidebar)
                recent_section = re.search(
                    r'<h2>最近の記事</h2>\s*<ul>(.*?)</ul>',
                    sidebar.group(1),
                    re.DOTALL,
                )
                self.assertIsNotNone(recent_section)
                recent_links = re.findall(r'href="([^"]+)"', recent_section.group(1))
                self.assertEqual(recent_links, expected_recent)
                self.assertEqual(len(recent_links), 5)
                theme_section = re.search(
                    r'<h2>テーマ別の記事</h2>\s*<ul>(.*?)</ul>',
                    sidebar.group(1),
                    re.DOTALL,
                )
                self.assertIsNotNone(theme_section)
                theme_links = re.findall(r'href="([^"]+)"', theme_section.group(1))
                self.assertEqual(theme_links, expected_themes)
                self.assertIn('href="sitemap.html">記事一覧を見る</a>', sidebar.group(1))

    def test_article_navigation_has_curated_related_links_and_theme_indexes(self):
        expected_neighbors = {
            "ai-blog-start.html": (None, "vaio-p-again-and-beyond.html"),
            "vaio-p-again-and-beyond.html": ("ai-blog-start.html", "github-ai-conversation.html"),
            "github-ai-conversation.html": ("vaio-p-again-and-beyond.html", "ai-trial-and-record.html"),
            "ai-trial-and-record.html": ("github-ai-conversation.html", "manga-to-novel-with-ai.html"),
            "manga-to-novel-with-ai.html": ("ai-trial-and-record.html", "recommend-music-00001-the-street-sliders.html"),
            "recommend-music-00001-the-street-sliders.html": ("manga-to-novel-with-ai.html", "recommended-movies-00001-school-of-rock.html"),
            "recommended-movies-00001-school-of-rock.html": ("recommend-music-00001-the-street-sliders.html", "marutoku-001-solar-battery-after-fit.html"),
            "marutoku-001-solar-battery-after-fit.html": ("recommended-movies-00001-school-of-rock.html", "ai-try-music-001.html"),
            "ai-try-music-001.html": ("marutoku-001-solar-battery-after-fit.html", "recommended-manga-anime-001-tate-no-kuni.html"),
            "recommended-manga-anime-001-tate-no-kuni.html": ("ai-try-music-001.html", "marutoku-recbox-diga.html"),
            "marutoku-recbox-diga.html": ("recommended-manga-anime-001-tate-no-kuni.html", "ai-try-contact-form.html"),
            "ai-try-contact-form.html": ("marutoku-recbox-diga.html", "marutoku-003-choshu-battery-settings.html"),
            "marutoku-003-choshu-battery-settings.html": ("ai-try-contact-form.html", "marutoku-recbox-hdd-expansion-01.html"),
            "marutoku-recbox-hdd-expansion-01.html": ("marutoku-003-choshu-battery-settings.html", "recommend-music-00002-trident-continue.html"),
            "recommend-music-00002-trident-continue.html": ("marutoku-recbox-hdd-expansion-01.html", "marutoku-recbox-hdd-expansion-02.html"),
            "marutoku-recbox-hdd-expansion-02.html": ("recommend-music-00002-trident-continue.html", "marutoku-recbox-hdd-expansion-03.html"),
            "marutoku-recbox-hdd-expansion-03.html": ("marutoku-recbox-hdd-expansion-02.html", "ai-media-management-01-music.html"),
            "ai-media-management-01-music.html": ("marutoku-recbox-hdd-expansion-03.html", "ai-media-management-02-manga.html"),
            "ai-media-management-02-manga.html": ("ai-media-management-01-music.html", "ai-media-management-03-movie-video.html"),
            "ai-media-management-03-movie-video.html": ("ai-media-management-02-manga.html", "ai-media-management-04-memento-database.html"),
            "ai-media-management-04-memento-database.html": ("ai-media-management-03-movie-video.html", "recommend-apps-00001-smartphone-todo-management.html"),
            "recommend-apps-00001-smartphone-todo-management.html": ("ai-media-management-04-memento-database.html", "recommended-movies-00002-makkhi.html"),
            "recommended-movies-00002-makkhi.html": ("recommend-apps-00001-smartphone-todo-management.html", None),
        }
        expected_related = {
            "ai-blog-start.html": ["github-ai-conversation.html", "ai-trial-and-record.html"],
            "vaio-p-again-and-beyond.html": ["ai-trial-and-record.html"],
            "github-ai-conversation.html": ["ai-blog-start.html"],
            "ai-trial-and-record.html": ["ai-blog-start.html"],
            "manga-to-novel-with-ai.html": ["ai-try-music-001.html", "ai-try-contact-form.html"],
            "recommend-music-00001-the-street-sliders.html": ["recommend-music-00002-trident-continue.html"],
            "recommended-movies-00001-school-of-rock.html": ["recommended-manga-anime-001-tate-no-kuni.html"],
            "marutoku-001-solar-battery-after-fit.html": ["marutoku-003-choshu-battery-settings.html"],
            "ai-try-music-001.html": ["manga-to-novel-with-ai.html", "ai-try-contact-form.html"],
            "recommended-manga-anime-001-tate-no-kuni.html": ["recommended-movies-00001-school-of-rock.html"],
            "marutoku-recbox-diga.html": ["marutoku-recbox-hdd-expansion-01.html"],
            "ai-try-contact-form.html": ["manga-to-novel-with-ai.html", "ai-try-music-001.html"],
            "marutoku-003-choshu-battery-settings.html": ["marutoku-001-solar-battery-after-fit.html"],
            "marutoku-recbox-hdd-expansion-01.html": ["marutoku-recbox-diga.html"],
            "recommend-music-00002-trident-continue.html": ["recommend-music-00001-the-street-sliders.html"],
            "marutoku-recbox-hdd-expansion-02.html": ["marutoku-recbox-hdd-expansion-01.html"],
            "marutoku-recbox-hdd-expansion-03.html": ["marutoku-recbox-hdd-expansion-01.html"],
            "ai-media-management-01-music.html": ["recommend-music-00002-trident-continue.html", "ai-media-management-02-manga.html"],
            "ai-media-management-02-manga.html": ["ai-media-management-01-music.html"],
            "ai-media-management-03-movie-video.html": ["marutoku-recbox-hdd-expansion-03.html", "ai-media-management-02-manga.html"],
            "ai-media-management-04-memento-database.html": ["ai-media-management-01-music.html", "ai-media-management-03-movie-video.html"],
            "recommend-apps-00001-smartphone-todo-management.html": [],
            "recommended-movies-00002-makkhi.html": ["recommended-movies-00001-school-of-rock.html"],
        }
        expected_collections = {
            "ai-blog-start.html": "ai-environment.html",
            "vaio-p-again-and-beyond.html": "ai-environment.html",
            "github-ai-conversation.html": "ai-environment.html",
            "ai-trial-and-record.html": "ai-environment.html",
            "manga-to-novel-with-ai.html": "ai-try.html",
            "recommend-music-00001-the-street-sliders.html": "recommendations-music.html",
            "recommended-movies-00001-school-of-rock.html": "recommendations-movie.html",
            "marutoku-001-solar-battery-after-fit.html": "marutoku.html",
            "ai-try-music-001.html": "ai-try.html",
            "recommended-manga-anime-001-tate-no-kuni.html": "recommendations-manga.html",
            "marutoku-recbox-diga.html": "marutoku.html",
            "ai-try-contact-form.html": "ai-try.html",
            "marutoku-003-choshu-battery-settings.html": "marutoku.html",
            "marutoku-recbox-hdd-expansion-01.html": "marutoku.html",
            "recommend-music-00002-trident-continue.html": "recommendations-music.html",
            "marutoku-recbox-hdd-expansion-02.html": "marutoku.html",
            "marutoku-recbox-hdd-expansion-03.html": "marutoku.html",
            "ai-media-management-01-music.html": "media-management.html",
            "ai-media-management-02-manga.html": "media-management.html",
            "ai-media-management-03-movie-video.html": "media-management.html",
            "ai-media-management-04-memento-database.html": "media-management.html",
            "recommend-apps-00001-smartphone-todo-management.html": "recommendations-apps.html",
            "recommended-movies-00002-makkhi.html": "recommendations-movie.html",
        }
        self.assertEqual(set(expected_neighbors), set(expected_related))
        self.assertEqual(set(expected_neighbors), set(expected_collections))
        for permalink, (previous, following) in expected_neighbors.items():
            with self.subTest(permalink=permalink):
                html = (DIST / permalink).read_text(encoding="utf-8")
                self.assertIn('aria-label="記事ナビゲーション"', html)
                self.assertIn("あわせて読みたい", html)
                if previous:
                    self.assertIn(f'<a rel="prev" href="{previous}">', html)
                else:
                    self.assertIn("前の記事はありません", html)
                if following:
                    self.assertIn(f'<a rel="next" href="{following}">', html)
                else:
                    self.assertIn("次の記事はありません", html)

                related_match = re.search(
                    r'<h2>あわせて読みたい</h2>\s*<ul>(.*?)</ul>',
                    html,
                    re.DOTALL,
                )
                self.assertIsNotNone(related_match)
                related_links = re.findall(r'href="([^"]+)"', related_match.group(1))
                self.assertEqual(related_links, expected_related[permalink])
                self.assertLessEqual(len(related_links), 2)
                self.assertNotIn(permalink, related_links)

                self.assertIn("<h2>テーマ別の記事一覧</h2>", html)
                self.assertIn(
                    f'<a href="{expected_collections[permalink]}">',
                    html,
                )

    def test_about_and_privacy_pages_are_generated_and_listed(self):
        about = (DIST / "about.html").read_text(encoding="utf-8")
        privacy = (DIST / "privacy.html").read_text(encoding="utf-8")
        contact = (DIST / "contact.html").read_text(encoding="utf-8")
        sitemap = (DIST / "sitemap.html").read_text(encoding="utf-8")
        self.assertIn('<link rel="canonical" href="https://takalenny-blip.github.io/ai-project/about.html">', about)
        self.assertIn('<link rel="canonical" href="https://takalenny-blip.github.io/ai-project/privacy.html">', privacy)
        self.assertIn("AIとのやりとりをきっかけに生まれた試行錯誤", about)
        self.assertIn("ホスティングサービス", privacy)
        self.assertIn('<link rel="canonical" href="https://takalenny-blip.github.io/ai-project/contact.html">', contact)
        self.assertIn('data-tally-src="https://tally.so/embed/zEDq1M?', contact)
        self.assertIn("Tallyに送信され", privacy)
        self.assertIn("SendGrid", privacy)
        self.assertIn('href="contact.html">お問い合わせ｜たか’sブログ</a>', sitemap)
        self.assertIn('href="about.html">ブログについて｜たか’sブログ</a>', sitemap)
        self.assertIn('href="privacy.html">プライバシーポリシー｜たか’sブログ</a>', sitemap)
        self.assertIn('href="contact.html">お問い合わせ</a>', about)
        self.assertIn('href="contact.html">お問い合わせ</a>', privacy)
        self.assertIn('href="privacy.html">プライバシーポリシー</a>', about)
        self.assertIn('href="about.html">ブログについて</a>', privacy)

    def test_home_and_article_pages_link_to_html_sitemap(self):
        for permalink in (
            "index.html",
            "ai-blog-start.html",
            "vaio-p-again-and-beyond.html",
            "github-ai-conversation.html",
            "ai-trial-and-record.html",
        ):
            html = (DIST / permalink).read_text(encoding="utf-8")
            self.assertIn('href="sitemap.html">記事一覧</a>', html)
            self.assertIn('href="sitemap.html">すべての記事</a>', html)
            if permalink == "index.html":
                self.assertIn('href="contact.html">お問い合わせ</a>', html)


    def test_homepage_groups_entry_cards_and_shows_recent_publication_dates(self):
        home = (DIST / "index.html").read_text(encoding="utf-8")
        self.assertIn("自分が興味を持ったこと、実際に試したこと、好きなもの、日々の暮らしの中で気づいたことを記録するブログです。AIとの創作や実験、音楽・映画・漫画の紹介、暮らしに役立つ情報など、成功も失敗も含めて、自分の経験を残していきます。", home)
        self.assertIn('<h2 class="home-group-title" id="home-ai-title">AIと取り組んだこと</h2>', home)
        self.assertIn('<h2 class="home-group-title" id="home-life-title">好きなもの・暮らしの実体験</h2>', home)
        self.assertIn('href="ai-environment.html"', home)
        self.assertIn('href="ai-try.html"', home)
        self.assertIn('href="recommendations.html"', home)
        self.assertIn('href="marutoku.html"', home)
        self.assertIn('href="articles.html">すべての記事を新着順で見る', home)
        expected_recent = [
            ('2026-11-27', 'ai-try-music-001.html'),
            ('2026-11-27', 'marutoku-001-solar-battery-after-fit.html'),
            ('2026-11-26', 'recommended-movies-00001-school-of-rock.html'),
        ]
        positions = []
        for published_date, permalink in expected_recent:
            self.assertIn(f'<time datetime="{published_date}">', home)
            self.assertIn(f'href="{permalink}"', home)
            positions.append(home.index(f'href="{permalink}"'))
        self.assertEqual(positions, sorted(positions))


    def test_blog_0018_music_article_is_published_and_listed(self):
        permalink = "ai-media-management-01-music.html"
        title = "生成AIで始めるメディア管理①音楽｜ディスコグラフィーのCSV化と音楽ファイル整理"
        article = (DIST / permalink).read_text(encoding="utf-8")
        self.assertIn(f"<title>{title}</title>", article)
        self.assertIn(f'<link rel="canonical" href="{BASE_URL}/{permalink}">', article)
        self.assertIn("好きなアーティスト約70組", article)
        self.assertIn("Gemini", article)
        self.assertIn("DiscMate", article)
        self.assertIn("Audials", article)
        self.assertIn('href="media-management.html">メディア管理の記事一覧を見る</a>', article)
        self.assertEqual(article.count('href="https://note.com/gifted_iris4353/n/n51d89ed6146c"'), 1)

        collection = (DIST / "media-management.html").read_text(encoding="utf-8")
        self.assertIn("<h1>メディア管理</h1>", collection)
        self.assertIn(f'href="{permalink}"', collection)
        self.assertEqual(collection.count('<article class="collection-card">'), 4)
        self.assertIn("生成AIで始めるメディア管理②マンガ", collection)
        self.assertIn("映画・映像管理", collection)
        self.assertIn("Memento Database", collection)
        self.assertEqual(collection.count("公開準備中"), 0)
        self.assertNotIn('href="マンガ管理"', collection)
        self.assertNotIn('href="映画・映像管理"', collection)
        self.assertNotIn('href="Memento Database"', collection)

        home = (DIST / "index.html").read_text(encoding="utf-8")
        self.assertIn('<h2 class="home-group-title" id="home-media-title">メディア管理</h2>', home)
        self.assertIn('href="media-management.html"', home)
        self.assertIn("メディア管理｜全4部作", home)
        self.assertIn('<time datetime="2026-12-20">', home)
        self.assertIn(f'href="{permalink}"', home)
        self.assertLess(home.index(f'href="{permalink}"'), home.index('href="https://takalenny-blip.github.io/ai-project/marutoku-recbox-hdd-expansion-03.html"'))



    def test_blog_0019_manga_article_is_published_and_listed(self):
        permalink = "ai-media-management-02-manga.html"
        title = "生成AIで始めるメディア管理②マンガ｜お気に入り作品の保存・整理と読書環境づくり"
        article = (DIST / permalink).read_text(encoding="utf-8")
        self.assertIn(f"<title>{title}</title>", article)
        self.assertIn(f'<link rel="canonical" href="{BASE_URL}/{permalink}">', article)
        self.assertIn("マンガビューワー", article)
        self.assertIn("DearMob", article)
        self.assertIn("Memento Database", article)
        self.assertIn("Perfect Viewer", article)
        self.assertIn("利用規約や権利関係を確認する必要がある", article)
        self.assertIn('href="media-management.html">メディア管理の記事一覧を見る</a>', article)
        self.assertEqual(article.count('href="https://note.com/gifted_iris4353/n/n51d89ed6146c"'), 1)

        collection = (DIST / "media-management.html").read_text(encoding="utf-8")
        self.assertIn(f'href="{permalink}"', collection)
        self.assertEqual(collection.count("公開準備中"), 0)

        home = (DIST / "index.html").read_text(encoding="utf-8")
        self.assertIn('<h2 class="home-group-title" id="home-media-title">メディア管理</h2>', home)
        self.assertIn('<time datetime="2026-12-20">', home)
        self.assertIn(f'href="{permalink}"', home)



    def test_blog_0020_movie_video_article_is_published_and_listed(self):
        permalink = "ai-media-management-03-movie-video.html"
        title = "生成AIで始めるメディア管理③映画・映像｜DIGAとRECBOXで録画番組を保存・整理する"
        article = (DIST / permalink).read_text(encoding="utf-8")
        self.assertIn(f"<title>{title}</title>", article)
        self.assertIn(f'<link rel="canonical" href="{BASE_URL}/{permalink}">', article)
        self.assertIn("DIGAとRECBOXを使い分ける", article)
        self.assertIn('href="https://takalenny-blip.github.io/ai-project/marutoku-recbox-diga.html"', article)
        self.assertIn('href="https://takalenny-blip.github.io/ai-project/marutoku-recbox-hdd-expansion-01.html"', article)
        self.assertIn('href="https://takalenny-blip.github.io/ai-project/marutoku-recbox-hdd-expansion-02.html"', article)
        self.assertIn('href="https://takalenny-blip.github.io/ai-project/marutoku-recbox-hdd-expansion-03.html"', article)
        self.assertIn('href="media-management.html">メディア管理の記事一覧を見る</a>', article)
        self.assertEqual(article.count('href="https://note.com/gifted_iris4353/n/n51d89ed6146c"'), 1)

        collection = (DIST / "media-management.html").read_text(encoding="utf-8")
        self.assertIn(f'href="{permalink}"', collection)
        self.assertEqual(collection.count("公開準備中"), 0)

        home = (DIST / "index.html").read_text(encoding="utf-8")
        self.assertIn(f'href="{permalink}"', home)
        self.assertIn('<time datetime="2026-12-20">', home)


    def test_blog_0022_todo_article_is_published_and_listed(self):
        permalink = "recommend-apps-00001-smartphone-todo-management.html"
        title = "たかのおすすめ（アプリ等）｜TODO管理はスマホのメモとリマインくんで！日時の有無で使い分ける方法"
        article = (DIST / permalink).read_text(encoding="utf-8")
        self.assertIn(f"<title>{title}</title>", article)
        self.assertIn(f'<link rel="canonical" href="{BASE_URL}/{permalink}">', article)
        self.assertIn("Redmi Note 10T", article)
        self.assertIn("リマインくん", article)
        self.assertIn("Mi Band 5", article)
        self.assertIn('href="recommendations-apps.html">おすすめ（アプリ等）</a>', article)
        self.assertEqual(article.count('href="https://note.com/gifted_iris4353/n/n51d89ed6146c"'), 1)

        collection = (DIST / "recommendations-apps.html").read_text(encoding="utf-8")
        self.assertIn(f'href="{permalink}"', collection)
        self.assertIn(title, collection)
        self.assertEqual(collection.count("公開準備中"), 0)

        recommendations = (DIST / "recommendations.html").read_text(encoding="utf-8")
        self.assertIn('href="recommendations-apps.html"', recommendations)

        home = (DIST / "index.html").read_text(encoding="utf-8")
        self.assertIn(f'href="{permalink}"', home)
        self.assertIn('<time datetime="2026-12-21">', home)

    def test_blog_0021_memento_database_article_is_published_and_listed(self):
        permalink = "ai-media-management-04-memento-database.html"
        title = "生成AIで始めるメディア管理④Memento Database｜自分だけのメディア管理台帳を作る"
        article = (DIST / permalink).read_text(encoding="utf-8")
        self.assertIn(f"<title>{title}</title>", article)
        self.assertIn(f'<link rel="canonical" href="{BASE_URL}/{permalink}">', article)
        self.assertIn("Memento Database", article)
        self.assertIn("DiscMate", article)
        self.assertIn("Booklog", article)
        self.assertIn("TRUE／FALSE", article)
        self.assertIn("2本体", article)
        self.assertIn("2USB", article)
        self.assertIn('href="media-management.html">メディア管理の記事一覧を見る</a>', article)
        self.assertEqual(article.count('href="https://note.com/gifted_iris4353/n/n51d89ed6146c"'), 1)

        collection = (DIST / "media-management.html").read_text(encoding="utf-8")
        self.assertIn(f'href="{permalink}"', collection)
        self.assertIn("生成AIで始めるメディア管理④Memento Database｜自分だけのメディア管理台帳を作る", collection)
        self.assertEqual(collection.count("公開準備中"), 0)
        self.assertEqual(collection.count('<article class="collection-card">'), 4)

        home = (DIST / "index.html").read_text(encoding="utf-8")
        self.assertIn(f'href="{permalink}"', home)
        self.assertIn('<time datetime="2026-12-20">', home)


if __name__ == "__main__":
    unittest.main()
