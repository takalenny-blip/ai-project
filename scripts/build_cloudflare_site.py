#!/usr/bin/env python3
"""Build the GitHub Pages site and all configured article pages."""

from pathlib import Path
from datetime import date
import html as html_module
import json
import re
import shutil

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "docs/企画/BLOG-0003/BLOG-0003_Blogger掲載用.html"
BLOG4_SOURCE = ROOT / "docs/企画/BLOG-0004/BLOG-0004_Blogger掲載用.html"
BLOG5_SOURCE = ROOT / "docs/企画/BLOG-0005/BLOG-0005_Blogger掲載用.html"
BLOG6_SOURCE = ROOT / "docs/企画/BLOG-0006/BLOG-0006_Blogger掲載用.html"
BLOG7_SOURCE = ROOT / "docs/企画/BLOG-0007/BLOG-0007_Blogger掲載用.html"
BLOG8_SOURCE = ROOT / "docs/企画/BLOG-0008/BLOG-0008_本文_作業稿.md"
BLOG9_SOURCE = ROOT / "docs/企画/BLOG-0009/BLOG-0009_本文_作業稿.md"
BLOG10_SOURCE = ROOT / "docs/企画/BLOG-0010/BLOG-0010_GitHub_Pages用.html"
BLOG11_SOURCE = ROOT / "docs/企画/BLOG-0011/BLOG-0011_GitHub_Pages用.html"
BLOG12_SOURCE = ROOT / "docs/企画/BLOG-0012/BLOG-0012_GitHub_Pages用.md"
BLOG13_SOURCE = ROOT / "docs/企画/BLOG-0013/BLOG-0013_本文_作業稿.md"
BLOG14_SOURCE = ROOT / "docs/企画/BLOG-0014/BLOG-0014_GitHub_Pages用.html"
BLOG15_SOURCE = ROOT / "docs/企画/BLOG-0015/BLOG-0015_GitHub_Pages用.html"
BLOG16_SOURCE = ROOT / "docs/企画/BLOG-0016/BLOG-0016_GitHub_Pages用.html"
BLOG17_SOURCE = ROOT / "docs/企画/BLOG-0017/BLOG-0017_GitHub_Pages用.html"
BLOG18_SOURCE = ROOT / "docs/企画/BLOG-0018/BLOG-0018_GitHub_Pages用.html"
BLOG19_SOURCE = ROOT / "docs/企画/BLOG-0019/BLOG-0019_GitHub_Pages用.html"
BLOG20_SOURCE = ROOT / "docs/企画/BLOG-0020/BLOG-0020_GitHub_Pages用.html"
BLOG21_SOURCE = ROOT / "docs/企画/BLOG-0021/BLOG-0021_GitHub_Pages用.html"
BLOG22_SOURCE = ROOT / "docs/企画/BLOG-0022/BLOG-0022_GitHub_Pages用.html"
BLOG23_SOURCE = ROOT / "docs/企画/BLOG-0023/BLOG-0023_GitHub_Pages用.html"
BLOG8_IMAGE_DIR = ROOT / "docs/企画/BLOG-0008/images"
IMAGE_DIR = ROOT / "docs/企画/BLOG-0003/images"
DIST = ROOT / "dist"

SERIES_TITLE = "AIと一緒に。無料で試して、残して、育てる"
TITLE = "第3部｜GitHub編：AIとのやりとりを、どうやって「残るもの」にしていったか"
PERMALINK = "github-ai-conversation.html"
BLOG1_SOURCE = ROOT / "docs/企画/BLOG-0001_Blogger掲載用.html"
BLOG2_SOURCE = ROOT / "docs/企画/BLOG-0002/BLOG-0002_Blogger掲載用.html"
BLOG2_IMAGE_DIR = ROOT / "docs/企画/BLOG-0002/images"
BLOG1_TITLE = "第1部｜AIとのやりとりを残してみる――それは「便利そうだな」から始まった"
BLOG2_TITLE = "第2部｜もう一度動かしてみた――その先で考えたこと"
BLOG1_PERMALINK = "ai-blog-start.html"
BLOG2_PERMALINK = "vaio-p-again-and-beyond.html"
BLOG1_DESCRIPTION = "AIとのやりとりを記録し、ブログ制作や作業の自動化につなげていった記録。Claudeのブラウザ操作をきっかけに、GeminiやPythonを使った試行錯誤を通して、経験を記事として残す発想が生まれていく。"
BLOG2_DESCRIPTION = "古いVAIO PにDebianを導入し、Wi-Fi設定などを試しながら再び動かした記録。DIGAの録画管理をきっかけに、DiMORAの番組情報を取得する方法をAIと一緒に探っていった過程も紹介する。"
BLOG3_DESCRIPTION = "AIとの会話をそのまま残したい。そんな思いからGitHubを共有場所として試し、保存漏れや確認ミスを経て、直チャットの保存や作業状態を確かめる仕組みを整えていった記録。AIと試行錯誤した過程を紹介する。"
BLOG4_TITLE = "総括・実践ガイドのご案内｜AIを使うなら、会話だけで終わらせない。試行錯誤から学んだこと"
BLOG4_PERMALINK = "ai-trial-and-record.html"
BLOG4_DESCRIPTION = "AIと一緒に試し、結果や失敗を確かめ、経験を記録して次の作業につなげる。ブログ制作や古いPCの再活用、GitHubでの作業管理を通して学んだ、AIとの付き合い方を紹介する。"
BLOG5_TITLE = "AIとやってみる 小説編｜マンガを作るつもりが、小説を書き上げることになった"
BLOG5_PERMALINK = "manga-to-novel-with-ai.html"
BLOG5_LIST_PERMALINK = "ai-try-novel.html"
BLOG5_DESCRIPTION = "マンガ制作、シナリオ、小説へ。AIと試行錯誤しながらスター・ウォーズの二次創作小説を書き上げるまでの経験と、AIとの創作の進め方を紹介する。"
BLOG6_TITLE = "俺にロックの面白さを教えてくれた、ザ・ストリート・スライダーズ"
BLOG6_PERMALINK = "recommend-music-00001-the-street-sliders.html"
BLOG6_DESCRIPTION = "オープンGやボトルネック奏法、2本のギターの絡み、力強いリズム隊。ザ・ストリート・スライダーズから教わったロックと楽器の面白さを紹介する。"
BLOG7_TITLE = "『スクール・オブ・ロック』ジャック・ブラックとラストライブに鳥肌！"
BLOG7_PERMALINK = "recommended-movies-00001-school-of-rock.html"
BLOG7_DESCRIPTION = "ジャック・ブラック演じるロック好きの教師と子どもたちがバンドを結成する映画『スクール・オブ・ロック』。最後のライブに鳥肌が立つ、掘り出し物の一本を紹介する。"
BLOG8_TITLE = "丸得情報・第1回｜卒FIT後、パワコン故障を機に蓄電池を導入。電力会社も見直した"
BLOG8_PERMALINK = "marutoku-001-solar-battery-after-fit.html"
BLOG8_DESCRIPTION = "卒FIT後のパワコン故障を機に蓄電池を導入し、電力会社や料金プランも見直してきた実体験を紹介する。"
BLOG9_TITLE = "AIとやってみる 音楽編｜ChatGPTとGeminiでオリジナル曲を作ってみた"
BLOG9_PERMALINK = "ai-try-music-001.html"
BLOG9_LIST_PERMALINK = "ai-try-music.html"
BLOG9_DESCRIPTION = "ChatGPTでのMIDI制作は単調でファイル制限にも直面。音楽の設計はChatGPT、実際の音源生成はGeminiと役割を分け、オリジナル曲『Piston and Steel』を完成させた体験。"
BLOG10_TITLE = "マンガ・アニメ編｜こんな世界を考えた作者がすごい！『タテの国』"
BLOG10_PERMALINK = "recommended-manga-anime-001-tate-no-kuni.html"
BLOG10_DESCRIPTION = "田中空さんの漫画『タテの国』を紹介。天空から下界へと縦に伸びる独特な世界の発想に驚かされた作品。"
BLOG11_TITLE = "録画番組は我が家の財産！DIGAとRECBOXで作る保存環境"
BLOG11_PERMALINK = "marutoku-recbox-diga.html"
BLOG11_DESCRIPTION = "DIGA 2台とプライベート・ビエラ、RECBOXを使って録画番組を保存・整理し、DIGAから直接再生している我が家の録画環境を紹介する。"
BLOG12_TITLE = "AIとやってみる｜ブログにお問い合わせフォームを設置してみた"
BLOG12_PERMALINK = "ai-try-contact-form.html"
BLOG12_DESCRIPTION = "コメント欄の導入を検討して断念し、Tallyでお問い合わせフォームを作成。GitHub Pagesへの設置、表示調整、送信テストまで、AIと一緒に進めた記録。"
BLOG13_TITLE = "丸得情報・第3回｜長州産業の蓄電池、我が家の設定と使い方を調べてみた"
BLOG13_PERMALINK = "marutoku-003-choshu-battery-settings.html"
BLOG13_DESCRIPTION = "長州産業の蓄電池の取扱説明書とアプリ設定を照らし合わせ、グリーン・経済・安心モードの違いや、我が家の運用方法を整理した。"
BLOG14_TITLE = "丸得情報｜RECBOXにHDD増設・第1回｜HDL-AA4に中古12TB HDDを導入する"
BLOG14_PERMALINK = "marutoku-recbox-hdd-expansion-01.html"
BLOG14_DESCRIPTION = "RECBOX（HDL-AA4）の保存容量を増やすため、中古のSynology 12TB HDDと玄人志向のHDDケースを選び、購入するまでの経緯を紹介する。"
BLOG15_TITLE = "たかのおすすめ｜TRiDENT「Continue」—活動休止を前に、もう一度聴いてほしい一曲"
BLOG15_PERMALINK = "recommend-music-00002-trident-continue.html"
BLOG15_DESCRIPTION = "TRiDENTの活動休止発表を受け、初めて聴いたときに「このバンド、いいね！」と思った「Continue」を紹介。ギター、ベース、ドラム、ボーカルが絡み合う魅力と、前身バンドの頃から感じる良さを綴る。"
BLOG16_TITLE = "丸得情報｜RECBOXにHDD増設・第2回｜保存容量を増やすための試行錯誤"
BLOG16_PERMALINK = "marutoku-recbox-hdd-expansion-02.html"
BLOG16_DESCRIPTION = "HDL-AA4の保存容量不足をきっかけに、別のRECBOX・HVL-RS4を追加。内蔵4TB HDDを12TBへクローンし、Linux MintとGPartedで容量を拡張、DIGAからのダビングと再生まで確認した試行錯誤を紹介する。"
BLOG17_TITLE = "丸得情報｜RECBOXにHDD増設・第3回｜USB HDDを増設して録画番組を移動・再生する"
BLOG17_PERMALINK = "marutoku-recbox-hdd-expansion-03.html"
BLOG17_DESCRIPTION = "HVL-RS4に12TBのUSB HDDを増設し、本体HDDとの番組移動や再生、DIGAからの直接保存、旧RECBOXからの移動まで実機で検証。録画番組の保存先を広げる方法と注意点を紹介する。"
BLOG18_TITLE = "生成AIで始めるメディア管理①音楽｜ディスコグラフィーのCSV化と音楽ファイル整理"
BLOG18_PERMALINK = "ai-media-management-01-music.html"
BLOG18_DESCRIPTION = "生成AIで作成したCSVを使い、好きなアーティスト約70組のディスコグラフィーを整理。Memento DatabaseとDiscMateの使い分けや、Audialsでの音楽ファイル管理など、楽曲情報と音楽ファイルを整理する方法を紹介する。"
BLOG19_TITLE = "生成AIで始めるメディア管理②マンガ｜お気に入り作品の保存・整理と読書環境づくり"
BLOG19_PERMALINK = "ai-media-management-02-manga.html"
BLOG19_DESCRIPTION = "お気に入りのマンガを選び、iPad・iPhoneで保存。DearMobでPCへ移し、作品別フォルダやMemento Databaseで整理し、SDカードとAndroidでも読める環境を整える方法を紹介する。"
BLOG20_TITLE = "生成AIで始めるメディア管理③映画・映像｜DIGAとRECBOXで録画番組を保存・整理する"
BLOG20_PERMALINK = "ai-media-management-03-movie-video.html"
BLOG20_DESCRIPTION = "映画・アニメ・ドラマなどの映像作品を、自分の評価で選び、DIGAとRECBOXに保存。録画作品の探し方、予約、視聴、長期保管まで、現在の映像管理の方法を紹介する。"
BLOG21_TITLE = "生成AIで始めるメディア管理④Memento Database｜自分だけのメディア管理台帳を作る"
BLOG21_PERMALINK = "ai-media-management-04-memento-database.html"
BLOG21_DESCRIPTION = "Memento Databaseを使い、音楽アルバム、マンガ、TV音楽、番組や映画の視聴履歴、保存場所を自分で設計した台帳で管理。RECBOXが2台になった際の保存先項目の拡張例も紹介する。"
BLOG22_TITLE = "たかのおすすめ（アプリ等）｜TODO管理はスマホのメモとリマインくんで！日時の有無で使い分ける方法"
BLOG22_PERMALINK = "recommend-apps-00001-smartphone-todo-management.html"
BLOG22_DESCRIPTION = "スマホのメモとLINEのリマインくんを日時の有無で使い分け、Mi Band 5の通知も活用。専用TODOアプリに頼らない、実体験に基づく管理方法を紹介する。"
BLOG23_TITLE = "たかのおすすめ（映画）｜マッキー｜理屈抜きに面白い！とにかく一度観てみてほしいインド映画"
BLOG23_PERMALINK = "recommended-movies-00002-makkhi.html"
BLOG23_DESCRIPTION = "人間がハエに生まれ変わって復讐するという奇想天外な設定のインド映画『マッキー』。細かな筋書きを超えて、理屈抜きに面白いと感じた一本を紹介する。"
SITE_IMAGE_URL = "https://takalenny-blip.github.io/ai-project/images/taka-blog-banner.jpg"
ARTICLES = [
    # Keep publication dates for the homepage's recent-post display in sync with the Pages publication commits.
    {"title": BLOG1_TITLE, "permalink": BLOG1_PERMALINK, "part": "第1部｜経験ログ", "description": BLOG1_DESCRIPTION},
    {"title": BLOG2_TITLE, "permalink": BLOG2_PERMALINK, "part": "第2部｜VAIO P", "description": BLOG2_DESCRIPTION},
    {"title": TITLE, "permalink": PERMALINK, "part": "第3部｜GitHub", "description": BLOG3_DESCRIPTION},
    {"title": BLOG4_TITLE, "permalink": BLOG4_PERMALINK, "part": "総括・実践ガイドのご案内", "description": BLOG4_DESCRIPTION},
    {"title": BLOG5_TITLE, "permalink": BLOG5_PERMALINK, "part": "創作・AIとの協働", "description": BLOG5_DESCRIPTION},
    {"title": BLOG6_TITLE, "permalink": BLOG6_PERMALINK, "part": "たかのおすすめ｜音楽", "description": BLOG6_DESCRIPTION},
    {"title": BLOG7_TITLE, "permalink": BLOG7_PERMALINK, "part": "たかのおすすめ｜映画", "description": BLOG7_DESCRIPTION, "published_date": "2026-11-26"},
    {"title": BLOG8_TITLE, "permalink": BLOG8_PERMALINK, "part": "丸得情報｜第1回", "description": BLOG8_DESCRIPTION, "published_date": "2026-11-27"},
    {"title": BLOG9_TITLE, "permalink": BLOG9_PERMALINK, "part": "AIとやってみる｜音楽編", "description": BLOG9_DESCRIPTION, "published_date": "2026-11-27"},
    {"title": BLOG10_TITLE, "permalink": BLOG10_PERMALINK, "part": "たかのおすすめ｜漫画", "description": BLOG10_DESCRIPTION, "published_date": "2026-11-30"},
    {"title": BLOG11_TITLE, "permalink": BLOG11_PERMALINK, "part": "丸得情報｜第2回", "description": BLOG11_DESCRIPTION, "published_date": "2026-12-01"},
    {"title": BLOG12_TITLE, "permalink": BLOG12_PERMALINK, "part": "AIとやってみる｜ブログ運営編", "description": BLOG12_DESCRIPTION, "published_date": "2026-12-02"},
    {"title": BLOG13_TITLE, "permalink": BLOG13_PERMALINK, "part": "丸得情報｜第3回", "description": BLOG13_DESCRIPTION, "published_date": "2026-12-03"},
    {"title": BLOG14_TITLE, "permalink": BLOG14_PERMALINK, "part": "丸得情報｜RECBOXにHDD増設・第1回", "description": BLOG14_DESCRIPTION, "published_date": "2026-12-07"},
    {"title": BLOG15_TITLE, "permalink": BLOG15_PERMALINK, "part": "たかのおすすめ｜音楽", "description": BLOG15_DESCRIPTION, "published_date": "2026-12-08"},
    {"title": BLOG16_TITLE, "permalink": BLOG16_PERMALINK, "part": "丸得情報｜RECBOXにHDD増設・第2回", "description": BLOG16_DESCRIPTION, "published_date": "2026-12-16"},
    {"title": BLOG17_TITLE, "permalink": BLOG17_PERMALINK, "part": "丸得情報｜RECBOXにHDD増設・第3回", "description": BLOG17_DESCRIPTION, "published_date": "2026-12-19"},
    {"title": BLOG18_TITLE, "permalink": BLOG18_PERMALINK, "part": "メディア管理｜第1部・音楽", "description": BLOG18_DESCRIPTION, "published_date": "2026-12-20"},
    {"title": BLOG19_TITLE, "permalink": BLOG19_PERMALINK, "part": "メディア管理｜第2部・マンガ", "description": BLOG19_DESCRIPTION, "published_date": "2026-12-20"},
    {"title": BLOG20_TITLE, "permalink": BLOG20_PERMALINK, "part": "メディア管理｜第3部・映画・映像", "description": BLOG20_DESCRIPTION, "published_date": "2026-12-20"},
    {"title": BLOG21_TITLE, "permalink": BLOG21_PERMALINK, "part": "メディア管理｜第4部・Memento Database", "description": BLOG21_DESCRIPTION, "published_date": "2026-12-20"},
    {"title": BLOG22_TITLE, "permalink": BLOG22_PERMALINK, "part": "たかのおすすめ｜アプリ等", "description": BLOG22_DESCRIPTION, "published_date": "2026-12-21"},
    {"title": BLOG23_TITLE, "permalink": BLOG23_PERMALINK, "part": "たかのおすすめ｜映画", "description": BLOG23_DESCRIPTION, "published_date": "2026-12-22"},
]

# BLOG-0017 is a public article and is included in ARTICLES with its publication date.
ARTICLE_NAVIGATION = ARTICLES

# Legacy articles without a verified publication date are excluded from the homepage's dated
# recent-post cards. Newly published articles must include a verified publication date.
LEGACY_ARTICLES_WITHOUT_PUBLICATION_DATE = {
    BLOG1_PERMALINK,
    BLOG2_PERMALINK,
    PERMALINK,
    BLOG4_PERMALINK,
    BLOG5_PERMALINK,
    BLOG6_PERMALINK,
}
for article in ARTICLES:
    published_date = article.get("published_date")
    if published_date is None:
        if article["permalink"] not in LEGACY_ARTICLES_WITHOUT_PUBLICATION_DATE:
            raise SystemExit(
                f"missing published_date for article: {article['permalink']}"
            )
        continue
    try:
        parsed_date = date.fromisoformat(published_date)
    except (TypeError, ValueError):
        raise SystemExit(
            f"invalid published_date for article: {article['permalink']}: {published_date}"
        )
    if parsed_date.isoformat() != published_date:
        raise SystemExit(
            f"published_date must use YYYY-MM-DD for article: {article['permalink']}"
        )

SERIES_ARTICLES = ARTICLES[:4]

# Each article points to its existing theme index and a small, curated set of
# genuinely related articles. Keep chronological neighbors separate.
ARTICLE_COLLECTIONS = {
    BLOG1_PERMALINK: ("AI環境構築", "ai-environment.html"),
    BLOG2_PERMALINK: ("AI環境構築", "ai-environment.html"),
    PERMALINK: ("AI環境構築", "ai-environment.html"),
    BLOG4_PERMALINK: ("AI環境構築", "ai-environment.html"),
    BLOG5_PERMALINK: ("AIとやってみる", "ai-try.html"),
    BLOG6_PERMALINK: ("おすすめ（音楽）", "recommendations-music.html"),
    BLOG7_PERMALINK: ("おすすめ（映画）", "recommendations-movie.html"),
    BLOG8_PERMALINK: ("丸得情報", "marutoku.html"),
    BLOG9_PERMALINK: ("AIとやってみる", "ai-try.html"),
    BLOG10_PERMALINK: ("おすすめ（漫画）", "recommendations-manga.html"),
    BLOG11_PERMALINK: ("丸得情報", "marutoku.html"),
    BLOG12_PERMALINK: ("AIとやってみる", "ai-try.html"),
    BLOG13_PERMALINK: ("丸得情報", "marutoku.html"),
    BLOG14_PERMALINK: ("丸得情報", "marutoku.html"),
    BLOG15_PERMALINK: ("おすすめ（音楽）", "recommendations-music.html"),
    BLOG16_PERMALINK: ("丸得情報", "marutoku.html"),
    BLOG17_PERMALINK: ("丸得情報", "marutoku.html"),
    BLOG18_PERMALINK: ("メディア管理", "media-management.html"),
    BLOG19_PERMALINK: ("メディア管理", "media-management.html"),
    BLOG20_PERMALINK: ("メディア管理", "media-management.html"),
    BLOG21_PERMALINK: ("メディア管理", "media-management.html"),
    BLOG22_PERMALINK: ("おすすめ（アプリ等）", "recommendations-apps.html"),
    BLOG23_PERMALINK: ("おすすめ（映画）", "recommendations-movie.html"),
}

RELATED_ARTICLE_PERMALINKS = {
    BLOG1_PERMALINK: (PERMALINK, BLOG4_PERMALINK),
    BLOG2_PERMALINK: (BLOG4_PERMALINK,),
    PERMALINK: (BLOG1_PERMALINK,),
    BLOG4_PERMALINK: (BLOG1_PERMALINK,),
    BLOG5_PERMALINK: (BLOG9_PERMALINK, BLOG12_PERMALINK),
    BLOG6_PERMALINK: (BLOG15_PERMALINK,),
    BLOG7_PERMALINK: (BLOG10_PERMALINK,),
    BLOG8_PERMALINK: (BLOG13_PERMALINK,),
    BLOG9_PERMALINK: (BLOG5_PERMALINK, BLOG12_PERMALINK),
    BLOG10_PERMALINK: (BLOG7_PERMALINK,),
    BLOG11_PERMALINK: (BLOG14_PERMALINK,),
    BLOG12_PERMALINK: (BLOG5_PERMALINK, BLOG9_PERMALINK),
    BLOG13_PERMALINK: (BLOG8_PERMALINK,),
    BLOG14_PERMALINK: (BLOG11_PERMALINK,),
    BLOG15_PERMALINK: (BLOG6_PERMALINK,),
    BLOG16_PERMALINK: (BLOG14_PERMALINK,),
    BLOG17_PERMALINK: (BLOG14_PERMALINK,),
    BLOG18_PERMALINK: (BLOG15_PERMALINK, BLOG19_PERMALINK),
    BLOG19_PERMALINK: (BLOG18_PERMALINK,),
    BLOG20_PERMALINK: (BLOG17_PERMALINK, BLOG19_PERMALINK),
    BLOG21_PERMALINK: (BLOG18_PERMALINK, BLOG20_PERMALINK),
    BLOG22_PERMALINK: (),
    BLOG23_PERMALINK: (BLOG7_PERMALINK,),
}


def render_series_banner(current_permalink=None):
    if current_permalink is None:
        return f"""<section class="series-banner" aria-labelledby="series-title">
  <div class="series-banner-inner">
    <p class="series-kicker">AIとやってみる｜小説編</p>
    <h2 class="series-title" id="series-title">AIとやってみる</h2>
    <p class="series-description">マンガを作るつもりが、AIと小説を書き上げることになった。AIとの創作の試行錯誤を記録したシリーズです。</p>
    <nav class="series-links" aria-label="シリーズ記事"><a class="series-link" href="{BLOG5_PERMALINK}" aria-current="page">小説編</a><a class="series-link series-link-all" href="articles.html">すべての記事</a></nav>
  </div>
</section>"""
    links = []
    for item in SERIES_ARTICLES:
        is_current = item["permalink"] == current_permalink
        label = "総括・実践ガイド" if item["permalink"] == BLOG4_PERMALINK else item["part"]
        current_attr = ' aria-current="page"' if is_current else ""
        links.append(
            f'<a class="series-link" href="{item["permalink"]}"{current_attr}>'
            f'{html_module.escape(label)}</a>'
        )
    return f"""<section class="series-banner" aria-labelledby="series-title">
  <div class="series-banner-inner">
    <p class="series-kicker">AI実践シリーズ｜全3部作＋総括ガイド</p>
    <h2 class="series-title" id="series-title">{html_module.escape(SERIES_TITLE)}</h2>
    <p class="series-description">第1部から第3部まで実体験をたどり、最後に総括・実践ガイドで学びを整理します。</p>
    <nav class="series-links" aria-label="シリーズ記事と全記事一覧">{''.join(links)}<a class="series-link series-link-all" href="articles.html">すべての記事（新着順）</a></nav>
  </div>
</section>"""

def render_recommendation_banner():
    return """<section class="series-banner" aria-labelledby="recommendation-title">
  <div class="series-banner-inner">
    <p class="series-kicker">たかのおすすめ｜音楽</p>
    <h2 class="series-title" id="recommendation-title">自分が出会った、いいものを紹介</h2>
    <p class="series-description">流行や知名度だけではなく、自分の中に何かを残してくれた音楽を紹介します。</p>
    <nav class="series-links" aria-label="おすすめカテゴリー">
      <a class="series-link" href="recommendations-music.html">おすすめ（音楽）</a>
      <a class="series-link" href="recommendations-movie.html">おすすめ（映画）</a>
      <a class="series-link" href="recommendations-manga.html">おすすめ（漫画）</a>
      <a class="series-link" href="recommendations-apps.html">おすすめ（アプリ等）</a>
      <a class="series-link series-link-all" href="articles.html">すべての記事</a>
    </nav>
  </div>
</section>"""


def render_movie_recommendation_banner():
    return """<section class="series-banner" aria-labelledby="recommendation-title">
  <div class="series-banner-inner">
    <p class="series-kicker">たかのおすすめ｜映画</p>
    <h2 class="series-title" id="recommendation-title">自分が出会った、いいものを紹介</h2>
    <p class="series-description">心に残った映画や、誰かにすすめたくなった作品を自分の言葉で紹介します。</p>
    <nav class="series-links" aria-label="おすすめカテゴリー">
      <a class="series-link" href="recommendations-music.html">おすすめ（音楽）</a>
      <a class="series-link" href="recommendations-movie.html" aria-current="page">おすすめ（映画）</a>
      <a class="series-link" href="recommendations-manga.html">おすすめ（漫画）</a>
      <a class="series-link" href="recommendations-apps.html">おすすめ（アプリ等）</a>
      <a class="series-link series-link-all" href="articles.html">すべての記事</a>
    </nav>
  </div>
</section>"""


def render_manga_recommendation_banner():
    return """<section class="series-banner" aria-labelledby="recommendation-title">
  <div class="series-banner-inner">
    <p class="series-kicker">たかのおすすめ｜漫画</p>
    <h2 class="series-title" id="recommendation-title">自分が出会った、いいものを紹介</h2>
    <p class="series-description">印象に残った漫画や、読んで驚かされた作品を紹介します。</p>
    <nav class="series-links" aria-label="おすすめカテゴリー">
      <a class="series-link" href="recommendations-music.html">おすすめ（音楽）</a>
      <a class="series-link" href="recommendations-movie.html">おすすめ（映画）</a>
      <a class="series-link" href="recommendations-manga.html" aria-current="page">おすすめ（漫画）</a>
      <a class="series-link" href="recommendations-apps.html">おすすめ（アプリ等）</a>
      <a class="series-link series-link-all" href="articles.html">すべての記事</a>
    </nav>
  </div>
</section>"""


def render_apps_recommendation_banner():
    return """<section class="series-banner" aria-labelledby="recommendation-title">
  <div class="series-banner-inner">
    <p class="series-kicker">たかのおすすめ｜アプリ等</p>
    <h2 class="series-title" id="recommendation-title">自分が使ってよかったものを紹介</h2>
    <p class="series-description">実際に使って便利だと感じたアプリやサービスを紹介します。</p>
    <nav class="series-links" aria-label="おすすめカテゴリー">
      <a class="series-link" href="recommendations-music.html">おすすめ（音楽）</a>
      <a class="series-link" href="recommendations-movie.html">おすすめ（映画）</a>
      <a class="series-link" href="recommendations-manga.html">おすすめ（漫画）</a>
      <a class="series-link" href="recommendations-apps.html" aria-current="page">おすすめ（アプリ等）</a>
      <a class="series-link series-link-all" href="articles.html">すべての記事</a>
    </nav>
  </div>
</section>"""


def render_ai_try_series_banner(current_permalink=None):
    novel_current = ' aria-current="page"' if current_permalink in (BLOG5_PERMALINK, BLOG5_LIST_PERMALINK) else ""
    music_current = ' aria-current="page"' if current_permalink in (BLOG9_PERMALINK, BLOG9_LIST_PERMALINK) else ""
    contact_current = ' aria-current="page"' if current_permalink == BLOG12_PERMALINK else ""
    return f"""<section class="series-banner" aria-labelledby="ai-try-series-title">
  <div class="series-banner-inner">
    <p class="series-kicker">AIとやってみる</p>
    <h2 class="series-title" id="ai-try-series-title">AIとやってみる</h2>
    <p class="series-description">AIと一緒に、創作や新しいことに挑戦してみる。うまくいったことも、試行錯誤した過程も記録するシリーズです。</p>
    <nav class="series-links" aria-label="AIとやってみるシリーズ全記事">
      <a class="series-link" href="ai-try.html">シリーズの入口</a>
      <a class="series-link"{novel_current} href="{BLOG5_LIST_PERMALINK}">小説編</a>
      <a class="series-link"{music_current} href="{BLOG9_LIST_PERMALINK}">音楽編</a>
      <a class="series-link"{contact_current} href="{BLOG12_PERMALINK}">ブログ運営編</a>
      <a class="series-link series-link-all" href="articles.html">すべての記事</a>
    </nav>
  </div>
</section>"""


def render_sidebar():
    recent_links = "\n".join(
        f'<li><a href="{item["permalink"]}">{html_module.escape(item["title"])}</a></li>'
        for item in reversed(ARTICLES[-5:])
    )
    theme_links = """<li><a href="ai-environment.html">AI環境構築</a></li>
      <li><a href="ai-try.html">AIとやってみる</a></li>
      <li><a href="marutoku.html">丸得情報</a></li>
      <li><a href="recommendations-music.html">おすすめ（音楽）</a></li>
      <li><a href="recommendations-movie.html">おすすめ（映画）</a></li>
      <li><a href="recommendations-manga.html">おすすめ（漫画）</a></li>
      <li><a href="recommendations-apps.html">おすすめ（アプリ等）</a></li>"""
    return f"""<aside class="profile" aria-label="ブログ案内">
  <p class="profile-label">PROFILE</p>
  <div class="profile-icon" aria-hidden="true">た</div>
  <p><strong>たか</strong></p>
  <p>AIとのやりとりと、その過程を記録しています。</p>
  <nav class="sidebar-section" aria-label="記事を探す">
    <h2>最近の記事</h2>
    <ul>{recent_links}</ul>
    <h2>テーマ別の記事</h2>
    <ul>{theme_links}</ul>
    <h2>すべての記事</h2>
    <ul><li><a href="sitemap.html">記事一覧を見る</a></li></ul>
  </nav>
</aside>"""


def render_footer():
    return """<footer class="site-footer">
  <nav aria-label="フッターナビゲーション">
    <a href="./">トップページ</a> ·
    <a href="sitemap.html">記事一覧</a> ·
    <a href="about.html">ブログについて</a> ·
    <a href="contact.html">お問い合わせ</a> ·
    <a href="privacy.html">プライバシーポリシー</a>
  </nav>
  <p>たか’sブログ</p>
</footer>"""


def render_article_navigation(permalink):
    navigation_articles = ARTICLE_NAVIGATION if permalink == BLOG17_PERMALINK else ARTICLES
    index = next(i for i, item in enumerate(navigation_articles) if item["permalink"] == permalink)
    previous_item = navigation_articles[index - 1] if index > 0 else None
    next_item = navigation_articles[index + 1] if index + 1 < len(navigation_articles) else None
    previous_link = (
        f'<a rel="prev" href="{previous_item["permalink"]}">← 前の記事：{html_module.escape(previous_item["title"])}</a>'
        if previous_item else '<span class="nav-unavailable">前の記事はありません</span>'
    )
    next_link = (
        f'<a rel="next" href="{next_item["permalink"]}">次の記事：{html_module.escape(next_item["title"])} →</a>'
        if next_item else '<span class="nav-unavailable">次の記事はありません</span>'
    )
    article_by_permalink = {item["permalink"]: item for item in navigation_articles}
    related_items = [
        article_by_permalink[related_permalink]
        for related_permalink in RELATED_ARTICLE_PERMALINKS[permalink]
    ]
    related_links = "\n".join(
        f'<li><a href="{item["permalink"]}">{html_module.escape(item["title"])}</a></li>'
        for item in related_items
    )
    collection_label, collection_permalink = ARTICLE_COLLECTIONS[permalink]
    return f"""<nav class="article-navigation" aria-label="記事ナビゲーション">
  <p class="nav-label">記事ナビゲーション</p>
  <div class="article-neighbors">{previous_link}{next_link}</div>
  <h2>あわせて読みたい</h2>
  <ul>{related_links}</ul>
  <h2>テーマ別の記事一覧</h2>
  <p><a href="{collection_permalink}">{html_module.escape(collection_label)}の記事一覧を見る</a></p>
</nav>"""


def render_blog8_markdown(markdown_text):
    """Render the deliberately small Markdown subset used by BLOG-0008."""
    lines = markdown_text.splitlines()
    output = []
    paragraph = []
    in_list = False
    in_table = False

    def flush_paragraph():
        if paragraph:
            raw = " ".join(part.strip() for part in paragraph)
            escaped = html_module.escape(raw)
            escaped = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", escaped)
            escaped = re.sub(r"\[(.+?)\]\((https?://[^ )]+)\)", r'<a href="\2" target="_blank" rel="noopener">\1</a>', escaped)
            output.append(f"<p>{escaped}</p>")
            paragraph.clear()

    def close_list():
        nonlocal in_list
        if in_list:
            output.append("</ul>")
            in_list = False

    for line in lines:
        stripped = line.strip()
        if not stripped:
            flush_paragraph()
            close_list()
            if in_table:
                output.append("</tbody></table>")
                in_table = False
            continue
        if stripped.startswith("# "):
            flush_paragraph()
            close_list()
            continue
        if stripped.startswith("## "):
            flush_paragraph()
            close_list()
            if in_table:
                output.append("</tbody></table>")
                in_table = False
            output.append(f"<h2>{html_module.escape(stripped[3:])}</h2>")
            continue
        if stripped.startswith("|") and stripped.endswith("|"):
            flush_paragraph()
            close_list()
            cells = [cell.strip() for cell in stripped.strip("|").split("|")]
            if all(re.fullmatch(r":?-{3,}:?", cell) for cell in cells):
                continue
            if not in_table:
                output.append("<table><thead><tr>" + "".join(f"<th>{html_module.escape(cell)}</th>" for cell in cells) + "</tr></thead><tbody>")
                in_table = True
            else:
                output.append("<tr>" + "".join(f"<td>{html_module.escape(cell)}</td>" for cell in cells) + "</tr>")
            continue
        image_match = re.fullmatch(r"!\[([^]]*)\]\(([^)]+)\)", stripped)
        if image_match:
            flush_paragraph()
            close_list()
            alt, src = image_match.groups()
            safe_src = html_module.escape(src, quote=True)
            output.append(f'<figure><img src="{safe_src}" alt="{html_module.escape(alt, quote=True)}" loading="lazy"><figcaption>{html_module.escape(alt)}</figcaption></figure>')
            continue
        if stripped.startswith("- "):
            flush_paragraph()
            if not in_list:
                output.append("<ul>")
                in_list = True
            output.append(f"<li>{html_module.escape(stripped[2:])}</li>")
            continue
        flush_paragraph()
        close_list()
        paragraph.append(stripped)
    flush_paragraph()
    close_list()
    if in_table:
        output.append("</tbody></table>")
    return "\n".join(output)

for required_source in (SOURCE, BLOG1_SOURCE, BLOG2_SOURCE, BLOG4_SOURCE, BLOG5_SOURCE, BLOG6_SOURCE, BLOG7_SOURCE, BLOG8_SOURCE, BLOG9_SOURCE, BLOG10_SOURCE, BLOG11_SOURCE, BLOG12_SOURCE, BLOG13_SOURCE, BLOG14_SOURCE, BLOG15_SOURCE, BLOG16_SOURCE, BLOG17_SOURCE, BLOG18_SOURCE, BLOG19_SOURCE, BLOG20_SOURCE, BLOG21_SOURCE, BLOG22_SOURCE, BLOG23_SOURCE):

    if not required_source.is_file():
        raise SystemExit(f"missing source: {required_source}")

if DIST.exists():
    shutil.rmtree(DIST)
(DIST / "images").mkdir(parents=True)
BANNER = ROOT / "docs/assets/taka-blog-banner.jpg"
if not BANNER.is_file():
    raise SystemExit(f"missing banner: {BANNER}")
(DIST / "images" / "blog-0002").mkdir(parents=True)

html = SOURCE.read_text(encoding="utf-8")
blog1_html = BLOG1_SOURCE.read_text(encoding="utf-8")
blog2_html = BLOG2_SOURCE.read_text(encoding="utf-8")
blog4_html = BLOG4_SOURCE.read_text(encoding="utf-8")
blog5_html = BLOG5_SOURCE.read_text(encoding="utf-8")
blog6_html = BLOG6_SOURCE.read_text(encoding="utf-8")
blog7_html = BLOG7_SOURCE.read_text(encoding="utf-8")
blog10_html = BLOG10_SOURCE.read_text(encoding="utf-8")
blog11_html = BLOG11_SOURCE.read_text(encoding="utf-8")
blog12_markdown = BLOG12_SOURCE.read_text(encoding="utf-8")
blog12_body = render_blog8_markdown(blog12_markdown)
blog13_markdown = BLOG13_SOURCE.read_text(encoding="utf-8")
# The shared note-guide footer is appended centrally by article_variant().
blog13_markdown = blog13_markdown.split("\\n---\\n\\n## AIとの協働を、もっと続けていくために", 1)[0]
blog13_body = render_blog8_markdown(blog13_markdown)
blog14_html = BLOG14_SOURCE.read_text(encoding="utf-8")
blog15_html = BLOG15_SOURCE.read_text(encoding="utf-8")
blog16_html = BLOG16_SOURCE.read_text(encoding="utf-8")
blog17_html = BLOG17_SOURCE.read_text(encoding="utf-8")
blog18_html = BLOG18_SOURCE.read_text(encoding="utf-8")
blog19_html = BLOG19_SOURCE.read_text(encoding="utf-8")
blog20_html = BLOG20_SOURCE.read_text(encoding="utf-8")
blog21_html = BLOG21_SOURCE.read_text(encoding="utf-8")
blog22_html = BLOG22_SOURCE.read_text(encoding="utf-8")
blog23_html = BLOG23_SOURCE.read_text(encoding="utf-8")
blog9_markdown = BLOG9_SOURCE.read_text(encoding="utf-8")
blog9_body = render_blog8_markdown(blog9_markdown)
audio_player = (
    '<figure class="audio-player" style="margin:1.5em 0;padding:1em;border:1px solid #786342;'
    'border-radius:8px;background:#2d2b28;">'
    '<audio controls preload="metadata" style="display:block;width:100%;">'
    '<source src="audio/Piston_and_Steel.mp3" type="audio/mpeg">'
    'お使いのブラウザーは音声再生に対応していません。'
    '</audio><figcaption style="margin-top:.6em;color:#aaa093;font-size:.85rem;">'
    'Piston and Steel（約3分）</figcaption></figure>'
)
song_intro = '<p>Geminiで生成された曲を聴いてみる。タイトルは「Piston and Steel」。長さは約3分だ。</p>'
if song_intro not in blog9_body:
    raise SystemExit("BLOG-0009 audio insertion point not found")
blog9_body = blog9_body.replace(song_intro, song_intro + audio_player, 1)

raw_base = "https://raw.githubusercontent.com/takalenny-blip/ai-project/main/docs/%E4%BC%81%E7%94%BB/BLOG-0003/images/"
html = html.replace(raw_base, "images/")
blog2_raw_base = "https://raw.githubusercontent.com/takalenny-blip/ai-project/main/docs/%E4%BC%81%E7%94%BB/BLOG-0002/images/"
blog2_html = blog2_html.replace(blog2_raw_base, "images/blog-0002/")

for image in sorted(IMAGE_DIR.iterdir()):
    if image.is_file():
        shutil.copy2(image, DIST / "images" / image.name)
shutil.copy2(BANNER, DIST / "images" / "taka-blog-banner.jpg")
for image in sorted(BLOG2_IMAGE_DIR.iterdir()):
    if image.is_file():
        shutil.copy2(image, DIST / "images" / "blog-0002" / image.name)
for image in sorted(BLOG8_IMAGE_DIR.iterdir()):
    if image.is_file():
        shutil.copy2(image, DIST / "images" / image.name)

AUDIO_FILE = ROOT / "assets/audio/Piston_and_Steel.mp3"
if not AUDIO_FILE.is_file():
    raise SystemExit(f"missing audio file: {AUDIO_FILE}")
(DIST / "audio").mkdir(parents=True, exist_ok=True)
shutil.copy2(AUDIO_FILE, DIST / "audio" / AUDIO_FILE.name)

page = f"""<!doctype html>
<html lang="ja">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{TITLE}</title>
<meta name="description" content="{BLOG3_DESCRIPTION}">
<meta name="google-site-verification" content="Iaufdzv8o8vilCmpJ1WqXyjSyYZtNh13gEXbhYTgV0Y">
<link rel="canonical" href="https://takalenny-blip.github.io/ai-project/{PERMALINK}">
<meta property="og:type" content="article">
<meta property="og:title" content="{TITLE}">
<meta property="og:description" content="{BLOG3_DESCRIPTION}">
<meta property="og:url" content="https://takalenny-blip.github.io/ai-project/{PERMALINK}">
<meta property="og:image" content="{SITE_IMAGE_URL}">
<meta property="og:image:alt" content="たか’sブログのサイトバナー">
<meta name="twitter:card" content="summary_large_image">
<style>
* {{ box-sizing: border-box; }}
html {{ scroll-behavior: smooth; }}
:root {{ --ink:#eee7db; --muted:#aaa093; --paper:#363636; --cream:#2d2b28; --line:#3d3933; --accent:#b3945a; }}
body {{ margin:0; background:var(--paper); color:var(--ink); font-family:-apple-system,BlinkMacSystemFont,"Segoe UI","Noto Sans JP","Hiragino Kaku Gothic ProN","Yu Gothic",sans-serif; line-height:1.95; }}
.site-header {{ background:var(--paper); }}
.header-inner {{ max-width:1120px; margin:0 auto; padding:30px 28px 26px; }}
.site-signboard {{ display:block; border:0; text-decoration:none; }}
.site-signboard img {{ display:block; width:100%; height:auto; max-height:300px; object-fit:cover; border:1px solid var(--line); }}
.blog-name {{ margin:0; font-family:Georgia,"Times New Roman","Noto Serif JP",serif; font-size:1.55rem; letter-spacing:.08em; font-weight:500; }}
.header-kicker {{ margin:.55rem 0 0; color:var(--muted); font-size:.72rem; letter-spacing:.18em; text-transform:uppercase; }}
.banner {{ border-top:1px solid var(--line); border-bottom:1px solid var(--line); background:var(--cream); }}
.banner-inner {{ max-width:1120px; margin:0 auto; padding:13px 28px; color:var(--muted); font-size:.78rem; letter-spacing:.08em; }}
.banner-inner {{ max-width:1120px; margin:0 auto; padding:13px 28px; color:var(--muted); font-size:.78rem; letter-spacing:.08em; }}
.series-banner {{ border-top:1px solid #786342; border-bottom:1px solid #786342; background:linear-gradient(115deg,#292722 0%,#3a342a 55%,#292722 100%); }}
.series-banner-inner {{ max-width:1120px; margin:0 auto; padding:30px 28px 27px; }}
.series-kicker {{ margin:0 0 8px; color:#d8b979; font-size:.76rem; font-weight:700; letter-spacing:.12em; }}
.series-title {{ margin:0; color:#fff4df; font-family:Georgia,"Times New Roman","Noto Serif JP",serif; font-size:clamp(1.7rem,3.7vw,2.8rem); font-weight:600; line-height:1.35; letter-spacing:.015em; }}
.series-description {{ margin:10px 0 18px; color:#e1d5c1; font-size:.9rem; }}
.series-links {{ display:flex; flex-wrap:wrap; gap:9px; margin:0; padding:0; border:0; background:transparent; }}
.series-links .series-link {{ display:inline-flex; align-items:center; min-height:42px; padding:8px 14px; border:1px solid #796b53; border-radius:4px; color:#f5e8d0; background:#353128; font-size:.84rem; font-weight:600; text-decoration:none; }}
.series-links .series-link[aria-current="page"] {{ border-color:#f0ca77; background:#5a492d; box-shadow:inset 0 0 0 1px #f0ca77; }}
.series-links .series-link-all {{ margin-left:12px; border-color:#c4a46a; background:#282722; }}
.series-links .series-link:hover {{ border-color:#f0ca77; background:#51442f; }}
main {{ max-width:1120px; margin:0 auto; padding:58px 28px 90px; }}
.layout {{ display:grid; grid-template-columns:minmax(0,1fr) 250px; gap:54px; align-items:start; }}
article {{ min-width:0; }}
.article-intro {{ border-bottom:1px solid var(--line); padding:0 0 34px; margin-bottom:38px; }}
.eyebrow {{ margin:0 0 13px; color:var(--accent); font-size:.74rem; font-weight:600; letter-spacing:.18em; }}
article h1 {{ font-family:Georgia,"Times New Roman","Noto Serif JP",serif; font-weight:500; font-size:clamp(2rem,4.4vw,3.35rem); line-height:1.35; letter-spacing:.01em; margin:0; }}
.post-meta {{ margin:17px 0 0; color:var(--muted); font-size:.78rem; letter-spacing:.04em; }}
article h2 {{ margin-top:3.4em; padding-bottom:.45em; border-bottom:1px solid var(--line); font-family:Georgia,"Times New Roman","Noto Serif JP",serif; font-weight:500; line-height:1.5; }}
article h3 {{ margin-top:2.4em; line-height:1.55; }}
article p {{ margin:1.15em 0; }}
.dialogue {{ margin:1.2em 0; padding:.85em 1.1em; border-radius:1.1em; max-width:88%; }}
.dialogue.human {{ margin-right:auto; background:#f3ead8; color:#3f392f; }}
.dialogue.ai {{ margin-left:auto; background:#dfeaf4; color:#2f3b46; }}
pre {{ margin:1.2em 0; padding:1em 1.15em; overflow-x:auto; background:#242424; border:1px solid var(--line); border-radius:.45em; color:#eee7db; line-height:1.6; }}
pre code {{ display:block; background:transparent; padding:0; color:inherit; white-space:pre; font-family:"SFMono-Regular",Consolas,"Liberation Mono","Courier New",monospace; }}
.flow-diagram {{ display:flex; flex-direction:column; align-items:center; gap:.5em; margin:1.5em 0; }}
.flow-box {{ width:90%; max-width:42em; box-sizing:border-box; padding:.7em 1em; text-align:center; border:1px solid #999; border-radius:.7em; background:#2b2926; }}
.flow-arrow {{ line-height:1.2; text-align:center; color:var(--muted); }}
.flow-comparison {{ display:grid; grid-template-columns:repeat(2,minmax(0,1fr)); gap:1.2em; margin:1.5em 0; }}
.flow-comparison-column {{ box-sizing:border-box; padding:1em; border:1px solid var(--line); border-radius:.7em; background:#2b2926; }}
.flow-comparison-column h4 {{ margin:.1em 0 1em; text-align:center; }}
.flow-comparison-column .flow-box {{ width:100%; max-width:none; background:#302e2a; }}
@media (max-width:700px) {{ .flow-comparison {{ grid-template-columns:1fr; }} }}
blockquote p {{ transform:skewX(-8deg); transform-origin:left center; }}
blockquote {{ margin:2em 0; padding:1.1em 1.4em; background:#302e2a; border-left:3px solid var(--accent); font-style:italic; }}
nav {{ margin:2.4em 0; padding:1.25em 1.4em; background:#2b2926; border:1px solid var(--line); }}
nav ul {{ margin:0; padding-left:1.4em; }}
nav li {{ margin:.35em 0; }}
a {{ color:#c4a46a; }}
figure {{ margin:2.8em auto !important; }}
figure img {{ display:block; height:auto; max-width:100%; }}
figcaption {{ margin-top:.65em; color:var(--muted); font-size:.82em; }}
.flow-box {{ background:#2b2926; }}
code {{ background:#35322e; padding:.1em .3em; border-radius:2px; }}
.profile {{ position:sticky; top:28px; padding:25px 0 0 26px; border-left:1px solid var(--line); color:var(--muted); }}
.sidebar-section {{ margin-top:30px; padding-top:22px; border-top:1px solid var(--line); }}
.sidebar-section h2 {{ margin:0 0 10px; color:var(--accent); font-size:.76rem; font-family:inherit; font-weight:600; letter-spacing:.08em; }}
.sidebar-section ul {{ margin:0 0 22px; padding-left:1.1em; }}
.sidebar-section li {{ margin:.55em 0; font-size:.84rem; }}
.article-navigation {{ margin:3em 0 0; padding:1.3em; border:1px solid var(--line); background:#2b2926; }}
.article-navigation .nav-label {{ margin:0 0 1em; color:var(--accent); font-size:.72rem; letter-spacing:.12em; font-weight:600; }}
.article-navigation .article-neighbors {{ display:flex; flex-wrap:wrap; justify-content:space-between; gap:1em; }}
.article-navigation .nav-unavailable {{ color:var(--muted); font-size:.86em; }}
.article-navigation h2 {{ margin:1.7em 0 .6em; padding:0; border:0; font-family:inherit; font-size:.9rem; font-weight:600; }}
.article-navigation ul {{ margin:0; padding-left:1.2em; }}
.article-navigation li {{ margin:.4em 0; }}
.profile-label {{ margin:0 0 18px; color:var(--accent); font-size:.68rem; letter-spacing:.2em; font-weight:600; }}
.profile-icon {{ width:58px; height:58px; margin-bottom:14px; border:1px solid #806b4a; border-radius:50%; display:grid; place-items:center; background:transparent; color:var(--ink); font-family:Georgia,serif; font-size:1.25rem; }}
.profile-name {{ color:var(--ink); font-family:Georgia,"Noto Serif JP",serif; font-size:1.05rem; }}
.site-footer {{ border-top:1px solid var(--line); background:var(--paper); color:var(--muted); text-align:center; padding:34px 18px; font-size:.76rem; letter-spacing:.1em; }}
@media (max-width:760px) {{
  .header-inner {{ padding:22px 18px 18px; }}
  .site-signboard img {{ max-height:180px; }}
  .banner-inner {{ padding:11px 18px; }}
  .series-banner-inner {{ padding:24px 18px 22px; }}
  .series-title {{ font-size:1.7rem; }}
  .series-description {{ font-size:.84rem; }}
  .series-links {{ gap:7px; }}
  .series-links .series-link {{ min-height:40px; padding:7px 10px; font-size:.8rem; }}
  main {{ padding:38px 18px 60px; }}
  .layout {{ grid-template-columns:1fr; gap:42px; }}
  article h1 {{ font-size:2rem; }}
  .profile {{ position:static; padding:24px 0 0; border-left:0; border-top:1px solid var(--line); }}
}}
</style>
</head>
<body>
<header class="site-header">
  <div class="header-inner">
    <a class="site-signboard" href="./" aria-label="たか’sブログ ホーム">
      <img src="images/taka-blog-banner.jpg" alt="たか’sブログ">
    </a>
  </div>
</header>
<!--SERIES_BANNER_PLACEHOLDER -->
<main>
  <div class="layout">
    <article>
      <div class="article-intro">
        <p class="eyebrow">THIRD PART / GITHUB</p>
        <h1>{TITLE}</h1>
        <p class="post-meta">固定ページ：{PERMALINK}</p>
      </div>
      {html}
    </article>
    {render_sidebar()}
  </div>
</main>
{render_footer()}
</body>
</html>
"""

home = """<!doctype html>
<html lang="ja">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>たか’sブログ</title>
<meta name="description" content="自分が興味を持ったこと、実際に試したこと、好きなもの、日々の暮らしの中で気づいたことを記録するブログです。AIとの創作や実験、音楽・映画・漫画の紹介、暮らしに役立つ情報など、成功も失敗も含めて、自分の経験を残していきます。">
<meta property="og:type" content="website">
<meta property="og:title" content="たか’sブログ">
<meta property="og:description" content="自分が興味を持ったこと、実際に試したこと、好きなもの、日々の暮らしの中で気づいたことを記録するブログです。AIとの創作や実験、音楽・映画・漫画の紹介、暮らしに役立つ情報など、成功も失敗も含めて、自分の経験を残していきます。">
<meta property="og:url" content="https://takalenny-blip.github.io/ai-project/">
<meta property="og:image" content="https://takalenny-blip.github.io/ai-project/images/taka-blog-banner.jpg">
<meta property="og:image:alt" content="たか’sブログのサイトバナー">
<meta name="twitter:card" content="summary_large_image">
<meta name="google-site-verification" content="Iaufdzv8o8vilCmpJ1WqXyjSyYZtNh13gEXbhYTgV0Y">
<link rel="canonical" href="https://takalenny-blip.github.io/ai-project/">
<style>
* { box-sizing:border-box; }
:root { --ink:#eee7db; --muted:#aaa093; --paper:#363636; --cream:#2d2b28; --line:#3d3933; --accent:#b3945a; }
body { margin:0; background:var(--paper); color:var(--ink); font-family:-apple-system,BlinkMacSystemFont,"Segoe UI","Noto Sans JP",sans-serif; line-height:1.8; }
.site-header { background:var(--paper); }
.header-inner { max-width:1120px; margin:0 auto; padding:30px 28px 26px; }
.site-signboard { display:block; border:0; text-decoration:none; }
.site-signboard img { display:block; width:100%; height:auto; max-height:300px; object-fit:cover; border:1px solid var(--line); }
.blog-name { margin:0; font-family:Georgia,"Times New Roman","Noto Serif JP",serif; font-size:clamp(2rem,4vw,3rem); font-weight:500; letter-spacing:.08em; }
.header-kicker { margin:.7rem 0 0; color:var(--muted); font-size:.72rem; letter-spacing:.2em; }
.banner { border-top:1px solid var(--line); border-bottom:1px solid var(--line); background:var(--cream); }
.banner-inner { max-width:1120px; margin:0 auto; padding:13px 28px; color:var(--muted); font-size:.78rem; letter-spacing:.08em; }
.series-banner { border-top:1px solid #786342; border-bottom:1px solid #786342; background:linear-gradient(115deg,#292722 0%,#3a342a 55%,#292722 100%); }
.series-banner-inner { max-width:1120px; margin:0 auto; padding:30px 28px 27px; }
.series-kicker { margin:0 0 8px; color:#d8b979; font-size:.76rem; font-weight:700; letter-spacing:.12em; }
.series-title { margin:0; color:#fff4df; font-family:Georgia,"Times New Roman","Noto Serif JP",serif; font-size:clamp(1.7rem,3.7vw,2.8rem); font-weight:600; line-height:1.35; letter-spacing:.015em; }
.series-description { margin:10px 0 18px; color:#e1d5c1; font-size:.9rem; }
.series-links { display:flex; flex-wrap:wrap; gap:9px; margin:0; padding:0; border:0; background:transparent; }
.series-links .series-link { display:inline-flex; align-items:center; min-height:42px; padding:8px 14px; border:1px solid #796b53; border-radius:4px; color:#f5e8d0; background:#353128; font-size:.84rem; font-weight:600; text-decoration:none; }
.series-links .series-link[aria-current="page"] { border-color:#f0ca77; background:#5a492d; box-shadow:inset 0 0 0 1px #f0ca77; }
.series-links .series-link-all { margin-left:12px; border-color:#c4a46a; background:#282722; }
.series-links .series-link:hover { border-color:#f0ca77; background:#51442f; }
.home-main { max-width:1120px; margin:0 auto; padding:58px 28px 90px; }
.home-intro { margin:0 0 34px; text-align:center; }
.home-intro h1 { margin:0; font-family:Georgia,"Times New Roman","Noto Serif JP",serif; font-size:clamp(1.8rem,3.6vw,2.6rem); font-weight:500; letter-spacing:.06em; }
.home-intro p { margin:12px auto 0; max-width:720px; color:var(--muted); font-size:.92rem; }
.home-navigation { display:grid; grid-template-columns:repeat(2,minmax(0,1fr)); gap:18px; }
.home-group { margin-top:34px; }
.home-group-title { margin:0; color:var(--accent); font-family:Georgia,"Times New Roman","Noto Serif JP",serif; font-size:1.3rem; font-weight:500; }
.home-group-description { margin:7px 0 16px; color:var(--muted); font-size:.86rem; }
.home-all-link { margin:28px 0 0; text-align:right; font-size:.9rem; }
.home-all-link a { color:#c4a46a; }
.home-recent { margin-top:62px; padding-top:30px; border-top:1px solid var(--line); }
.home-recent-title { margin:0 0 22px; color:var(--accent); font-family:Georgia,"Times New Roman","Noto Serif JP",serif; font-size:1.45rem; font-weight:500; }
.home-recent-list { display:grid; grid-template-columns:repeat(3,minmax(0,1fr)); gap:18px; }
.home-recent-item { display:block; min-height:170px; padding:20px; border:1px solid #66563d; border-radius:4px; background:#302d27; color:var(--ink); text-decoration:none; }
.home-recent-item:hover { border-color:#e0bd78; background:#40392d; }
.home-recent-part { margin:0 0 4px; color:#d8b979; font-size:.72rem; letter-spacing:.08em; }
.home-recent-date { margin:0 0 8px; color:#aaa093; font-size:.72rem; }
.home-recent-item h3 { margin:0; color:#f0d59c; font-family:Georgia,"Times New Roman","Noto Serif JP",serif; font-size:1.05rem; font-weight:500; line-height:1.55; }
.home-recent-item p:last-child { margin:10px 0 0; color:var(--muted); font-size:.82rem; line-height:1.65; }
.home-recent-more { margin:20px 0 0; text-align:right; font-size:.88rem; }
.home-recent-more a { color:#c4a46a; }
.home-button { display:flex; min-height:160px; flex-direction:column; justify-content:center; padding:26px 24px; border:1px solid #8f7548; border-radius:5px; background:linear-gradient(145deg,#39352d,#2d2b28); color:var(--ink); text-decoration:none; transition:border-color .15s ease,background .15s ease,transform .15s ease; }
.home-button:hover { border-color:#e0bd78; background:#40392d; transform:translateY(-2px); }
.home-button-label { display:block; color:#f0d59c; font-family:Georgia,"Times New Roman","Noto Serif JP",serif; font-size:clamp(1.2rem,2vw,1.55rem); font-weight:600; line-height:1.4; }
.home-button-status { display:inline-block; align-self:flex-start; margin:0 0 12px; padding:3px 9px; border:1px solid #8f7548; border-radius:3px; color:#f0d59c; font-size:.7rem; font-weight:700; letter-spacing:.06em; }
.home-button-description { display:block; margin-top:12px; color:#c9c0b2; font-size:.84rem; line-height:1.7; }
.layout { display:grid; grid-template-columns:minmax(0,1fr) 250px; gap:54px; align-items:start; max-width:1120px; margin:0 auto; padding:62px 28px 90px; }
.content h1 { margin:0 0 36px; font-family:Georgia,"Times New Roman","Noto Serif JP",serif; font-size:1rem; font-weight:500; letter-spacing:.18em; color:var(--accent); }
.feature { position:relative; display:block; padding:42px 0 40px; border-top:1px solid var(--line); border-bottom:1px solid var(--line); color:inherit; text-decoration:none; }
.feature .part, .card .part { margin:0 0 14px; color:var(--accent); font-size:.72rem; letter-spacing:.16em; font-weight:600; }
.feature h2 { max-width:760px; margin:0; font-family:Georgia,"Times New Roman","Noto Serif JP",serif; font-weight:500; font-size:clamp(1.9rem,4vw,3rem); line-height:1.45; }
.feature p { max-width:650px; margin:18px 0 0; color:var(--muted); font-size:.92rem; }
.feature-arrow { position:absolute; right:4px; bottom:38px; color:var(--accent); font-size:1.4rem; }
.archive-heading { margin:54px 0 0; padding-top:26px; border-top:1px solid var(--line); font-family:Georgia,"Times New Roman","Noto Serif JP",serif; font-size:1.15rem; font-weight:500; color:var(--accent); }
.others { display:grid; grid-template-columns:1fr 1fr; gap:34px; margin-top:34px; }
.card { display:block; min-height:210px; padding:28px 0 10px; border-top:1px solid var(--line); color:inherit; text-decoration:none; }
.card h2 { margin:0 0 14px; font-family:Georgia,"Times New Roman","Noto Serif JP",serif; font-weight:500; font-size:1.35rem; line-height:1.55; }
.card p { margin:0; color:var(--muted); font-size:.88rem; }
.card-new { padding:22px 18px 18px; border:1px solid #8f7548; border-radius:4px; background:#302d27; }
.card-new .new-label { display:inline-block; margin:0 0 10px; padding:3px 9px; border:1px solid #b3945a; border-radius:3px; color:#f0d59c; background:#443824; font-size:.7rem; font-weight:700; letter-spacing:.1em; }
.card:hover h2, .feature:hover h2 { color:#c4a46a; }
.profile { position:sticky; top:28px; padding:25px 0 0 26px; border-left:1px solid var(--line); color:var(--muted); }
.profile-label { margin:0 0 18px; color:var(--accent); font-size:.68rem; letter-spacing:.2em; font-weight:600; }
.profile-icon { width:58px; height:58px; margin-bottom:14px; border:1px solid #c9bda9; border-radius:50%; display:grid; place-items:center; background:transparent; color:var(--ink); font-family:Georgia,serif; font-size:1.25rem; }
.profile p { margin:0 0 .35em; }
.sidebar-section { margin-top:30px; padding-top:22px; border-top:1px solid var(--line); }
.sidebar-section h2 { margin:0 0 10px; color:var(--accent); font-size:.76rem; font-family:inherit; font-weight:600; letter-spacing:.08em; }
.sidebar-section ul { margin:0 0 22px; padding-left:1.1em; }
.sidebar-section li { margin:.55em 0; font-size:.84rem; }
.site-footer { border-top:1px solid var(--line); background:var(--paper); color:var(--muted); text-align:center; padding:34px 18px; font-size:.76rem; letter-spacing:.1em; }
@media (max-width:760px) {
  .header-inner { padding:22px 18px 18px; }
  .site-signboard img { max-height:180px; }
  .banner-inner { padding:11px 18px; }
  .series-banner-inner { padding:24px 18px 22px; }
  .series-title { font-size:1.7rem; }
  .series-description { font-size:.84rem; }
  .series-links { gap:7px; }
  .series-links .series-link { min-height:40px; padding:7px 10px; font-size:.8rem; }
  .home-main { padding:42px 18px 60px; }
  .home-intro { margin-bottom:26px; }
  .home-navigation { grid-template-columns:1fr; gap:12px; }
  .home-group { margin-top:28px; }
  .home-all-link { margin-top:20px; }
  .home-recent { margin-top:44px; }
  .home-recent-list { grid-template-columns:1fr; gap:12px; }
  .home-recent-item { min-height:0; padding:18px; }
  .home-button { min-height:112px; padding:22px 20px; }
  .layout { grid-template-columns:1fr; gap:42px; padding:42px 18px 60px; }
  .feature { padding:30px 0 34px; }
  .feature h2 { font-size:1.8rem; }
  .feature-arrow { display:none; }
  .others { grid-template-columns:1fr; gap:0; }
  .profile { position:static; padding:24px 0 0; border-left:0; border-top:1px solid var(--line); }
}
</style>
</head>
<body>
<header class="site-header"><div class="header-inner"><a class="site-signboard" href="./" aria-label="たか’sブログ ホーム"><img src="images/taka-blog-banner.jpg" alt="たか’sブログ"></a></div></header>
<main class="home-main">
  <section class="home-intro">
    <h1>たか’sブログ</h1>
    <p>自分が興味を持ったこと、実際に試したこと、好きなもの、日々の暮らしの中で気づいたことを記録するブログです。AIとの創作や実験、音楽・映画・漫画の紹介、暮らしに役立つ情報など、成功も失敗も含めて、自分の経験を残していきます。</p>
  </section>
  <section class="home-group" aria-labelledby="home-ai-title">
    <h2 class="home-group-title" id="home-ai-title">AIと取り組んだこと</h2>
    <p class="home-group-description">AIを使う環境づくりと、AIと一緒に形にした作品。</p>
    <nav class="home-navigation" aria-label="AIと取り組んだ記事">
      <a class="home-button" href="ai-environment.html">
        <span class="home-button-label">AI環境構築</span>
        <span class="home-button-description">AIとの会話を残し、GitHubで作業を再開できる環境を整えた記録。</span>
      </a>
      <a class="home-button" href="ai-try.html">
        <span class="home-button-label">AIとやってみる</span>
        <span class="home-button-description">小説や音楽など、AIと実際に作ってみた過程と完成した作品を紹介。</span>
      </a>
    </nav>
  </section>
  <section class="home-group" aria-labelledby="home-life-title">
    <h2 class="home-group-title" id="home-life-title">好きなもの・暮らしの実体験</h2>
    <p class="home-group-description">自分が気に入った作品や、日々の生活で試した工夫。</p>
    <nav class="home-navigation" aria-label="おすすめ・暮らしの記事">
      <a class="home-button" href="recommendations.html">
        <span class="home-button-label">たかのおすすめ</span>
        <span class="home-button-description">ロックや映画など、心に残った作品を自分の言葉で紹介。</span>
      </a>
      <a class="home-button" href="marutoku.html">
        <span class="home-button-label">丸得情報</span>
        <span class="home-button-description">電気料金や蓄電池など、暮らしの中で試した見直し・節約の実体験。</span>
      </a>
    </nav>
  </section>
  <section class="home-group" aria-labelledby="home-media-title">
    <h2 class="home-group-title" id="home-media-title">メディア管理</h2>
    <p class="home-group-description">音楽・マンガ・写真・映画など、好きなメディアを保存・整理・記録する方法。</p>
    <nav class="home-navigation" aria-label="メディア管理の記事">
      <a class="home-button" href="media-management.html">
        <span class="home-button-label">メディア管理｜全4部作</span>
        <span class="home-button-description">音楽、マンガ、映画・映像、Memento Databaseを使った管理方法を紹介。</span>
      </a>
    </nav>
  </section>
  <p class="home-all-link"><a href="articles.html">すべての記事を新着順で見る →</a> · <a href="contact.html">お問い合わせ</a></p>
  <section class="home-recent" aria-labelledby="home-recent-title">
    <h2 class="home-recent-title" id="home-recent-title">新着記事</h2>
    <div class="home-recent-list">{home_recent_cards}</div>
    <p class="home-recent-more"><a href="articles.html">すべての記事を見る →</a></p>
  </section>
</main>
{render_footer()}
</body>
</html>
"""
home_recent_cards = "\n".join(
    f"""<a class="home-recent-item" href="{html_module.escape(item['permalink'], quote=True)}">
  <p class="home-recent-part">{html_module.escape(item['part'])}</p>
  <p class="home-recent-date"><time datetime="{item['published_date']}">{item['published_date'].replace('-', '.')} 公開</time></p>
  <h3>{html_module.escape(item['title'])}</h3>
  <p>{html_module.escape(item['description'])}</p>
</a>"""
    for item in [item for item in reversed(ARTICLES) if item.get("published_date")][:3]
)
home = home.replace('{home_recent_cards}', home_recent_cards)
home = home.replace('{render_footer()}', render_footer())

quote_samples = """<!doctype html>
<html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>引用表示サンプル</title><meta name="robots" content="noindex,follow">
<style>
*{box-sizing:border-box} body{margin:0;background:#363636;color:#eee7db;font-family:-apple-system,BlinkMacSystemFont,"Segoe UI","Noto Sans JP",sans-serif;line-height:1.9}
main{max-width:900px;margin:auto;padding:50px 28px 80px} h1{font-family:Georgia,"Noto Serif JP",serif;font-weight:500} h2{font-size:1rem;color:#b3945a;margin-top:42px}
.sample{margin:18px 0 44px} .label{color:#aaa093;font-size:.72rem;letter-spacing:.12em;margin-bottom:8px}
blockquote{margin:0;font-size:1rem;color:#eee7db}
.v1{padding:18px 22px;background:#302e2a;border-left:3px solid #b3945a}
.v2{padding:18px 0;border-top:1px solid #5a554d;border-bottom:1px solid #5a554d}
.v3{padding:18px 22px;background:#403e3a}
.v4{padding:20px 24px;border:1px solid #5a554d;border-radius:4px;background:#2d2b28}
.v5{padding:10px 0 10px 22px;color:#d8d1c5;font-style:italic}
.note{color:#aaa093;font-size:.8rem;margin-top:8px}
a{color:#c4a46a}
</style></head><body><main>
<h1>引用表示サンプル</h1>
<p>現在のブログ背景色 <strong>#363636</strong> に合わせた5パターン。これは比較用の一時ページ。</p>
<h2>01｜現在の左縦線</h2><div class="sample"><div class="label">BLOCKQUOTE</div><blockquote class="v1">AIとのやりとりは、その場で消えてしまうものではなく、あとから読み返せる経験として残していく。</blockquote></div>
<h2>02｜上下線</h2><div class="sample"><div class="label">BLOCKQUOTE</div><blockquote class="v2">AIとのやりとりは、その場で消えてしまうものではなく、あとから読み返せる経験として残していく。</blockquote></div>
<h2>03｜背景だけ</h2><div class="sample"><div class="label">BLOCKQUOTE</div><blockquote class="v3">AIとのやりとりは、その場で消えてしまうものではなく、あとから読み返せる経験として残していく。</blockquote></div>
<h2>04｜カード型</h2><div class="sample"><div class="label">BLOCKQUOTE</div><blockquote class="v4">AIとのやりとりは、その場で消えてしまうものではなく、あとから読み返せる経験として残していく。</blockquote></div>
<h2>05｜線なし・インデント</h2><div class="sample"><div class="label">BLOCKQUOTE</div><blockquote class="v5">AIとのやりとりは、その場で消えてしまうものではなく、あとから読み返せる経験として残していく。</blockquote></div>
<p class="note">※ 本番の引用表示はまだ変更していません。</p>
</main></body></html>
"""
(DIST / "quote-samples.html").write_text(quote_samples, encoding="utf-8")

robots_txt = "User-agent: *\nAllow: /\n\nSitemap: https://takalenny-blip.github.io/ai-project/sitemap.xml\n"
(DIST / "robots.txt").write_text(robots_txt, encoding="utf-8")


(DIST / "index.html").write_text(home, encoding="utf-8")
# The canonical article is written after article_variant adds the shared article navigation.

COMMON_NOTE_URL = "https://note.com/gifted_iris4353/n/n51d89ed6146c"
COMMON_NOTE_LABEL = "AIと一緒に作る！自分専用のAI作業環境構築ガイド（note）"


def ensure_common_collaboration_footer(body_html):
    """Normalize every article's final AI-collaboration CTA to the shared note guide."""
    heading = '<h2>AIとの協働を、もっと続けていくために</h2>'

    # Remove the older BLOG-0004 CTA section before locating the note link.
    body_html = re.sub(
        r'<section\b[^>]*class=["\']note-guide["\'][^>]*>.*?</section>',
        "",
        body_html,
        flags=re.DOTALL,
    )

    note_link_paragraph = (
        r'<p>\s*<a\b[^>]*href=["\']'
        + re.escape(COMMON_NOTE_URL)
        + r'["\'][^>]*>.*?</a>\s*</p>'
    )
    link_match = re.search(note_link_paragraph, body_html, flags=re.DOTALL)

    if link_match:
        if heading in body_html:
            heading_pos = body_html.rfind(heading, 0, link_match.start())
            if heading_pos >= 0:
                trailing = body_html[link_match.end():]
                if not trailing.strip() and COMMON_NOTE_LABEL in link_match.group(0):
                    return body_html
                # Keep any article disclaimer or postscript after the CTA, then
                # place the shared CTA at the actual end of the article.
                body_html = body_html[:heading_pos] + body_html[link_match.end():]
            else:
                body_html = body_html[:link_match.start()] + body_html[link_match.end():]
        else:
            legacy_heading = (
                r'<h[23][^>]*>[^<]*(?:AIと一緒に、できることを増やしたい方へ|'
                r'もっと深く楽しみたい方へ)[^<]*</h[23]>'
            )
            legacy_match = re.search(legacy_heading, body_html, flags=re.DOTALL)
            if legacy_match and legacy_match.start() < link_match.start():
                body_html = body_html[:legacy_match.start()] + body_html[link_match.end():]
            else:
                body_html = body_html[:link_match.start()] + body_html[link_match.end():]

    footer = (
        heading
        + '<p>このブログの記事は、テーマや内容は違っていても、AIと相談しながら一緒に作っている。'
        'この記事も、AIと相談しながら情報を整理し、考えを形にしてきた記録のひとつだ。</p>'
        + '<p>AIと一緒に調べ、考え、試しながら、自分にできることを増やしていく。'
        'そのための作業環境づくりについては、こちらのnote記事で紹介している。</p>'
        + f'<p><a href="{COMMON_NOTE_URL}">{COMMON_NOTE_LABEL}</a></p>'
    )
    return body_html.rstrip() + "\n\n" + footer

def article_variant(base_page, title, permalink, body_html, *, include_shared_footer=True, include_navigation=True, noindex=False):
    if include_shared_footer:
        body_html = ensure_common_collaboration_footer(body_html)
    series_banner = (
        render_ai_try_series_banner(permalink)
        if permalink in (BLOG5_PERMALINK, BLOG9_PERMALINK, BLOG12_PERMALINK)
        else render_recommendation_banner() if permalink in (BLOG6_PERMALINK, BLOG15_PERMALINK)
        else render_movie_recommendation_banner() if permalink in (BLOG7_PERMALINK, BLOG23_PERMALINK)
        else render_manga_recommendation_banner() if permalink == BLOG10_PERMALINK
        else render_apps_recommendation_banner() if permalink == BLOG22_PERMALINK
        else "" if permalink in (BLOG8_PERMALINK, BLOG11_PERMALINK, BLOG13_PERMALINK, BLOG14_PERMALINK, BLOG16_PERMALINK, BLOG17_PERMALINK, BLOG18_PERMALINK, BLOG19_PERMALINK, BLOG20_PERMALINK)
        else render_series_banner(permalink)
    )
    base_page = base_page.replace(
        "<!--SERIES_BANNER_PLACEHOLDER -->",
        series_banner,
    )
    labels = {
        BLOG1_PERMALINK: "第1部｜経験ログ",
        BLOG2_PERMALINK: "第2部｜VAIO P",
        PERMALINK: "第3部｜GitHub",
        BLOG4_PERMALINK: "総括・実践ガイドのご案内",
        BLOG5_PERMALINK: "創作・AIとの協働",
        BLOG6_PERMALINK: "たかのおすすめ｜音楽",
        BLOG7_PERMALINK: "たかのおすすめ｜映画",
        BLOG8_PERMALINK: "丸得情報｜第1回",
        BLOG9_PERMALINK: "AIとやってみる｜音楽編",
        BLOG10_PERMALINK: "たかのおすすめ｜漫画",
        BLOG11_PERMALINK: "丸得情報｜第2回",
        BLOG12_PERMALINK: "AIとやってみる｜ブログ運営編",
        BLOG13_PERMALINK: "丸得情報｜第3回",
        BLOG14_PERMALINK: "丸得情報｜RECBOXにHDD増設・第1回",
        BLOG15_PERMALINK: "たかのおすすめ｜音楽",
        BLOG16_PERMALINK: "丸得情報｜RECBOXにHDD増設・第2回",
        BLOG17_PERMALINK: "丸得情報｜RECBOXにHDD増設・第3回",
        BLOG18_PERMALINK: "メディア管理｜第1部・音楽",
        BLOG19_PERMALINK: "メディア管理｜第2部・マンガ",
        BLOG20_PERMALINK: "メディア管理｜第3部・映画・映像",
        BLOG21_PERMALINK: "メディア管理｜第4部・Memento Database",
        BLOG22_PERMALINK: "たかのおすすめ｜アプリ等",
    }
    base_page = base_page.replace(
        '<p class="eyebrow">THIRD PART / GITHUB</p>',
        f'<p class="eyebrow">{labels.get(permalink, "記事")}</p>',
    )
    canonical_url = f"https://takalenny-blip.github.io/ai-project/{permalink}"
    base_page = re.sub(r"<title>.*?</title>", f"<title>{title}</title>", base_page, count=1)
    descriptions = {
        BLOG1_PERMALINK: BLOG1_DESCRIPTION,
        BLOG2_PERMALINK: BLOG2_DESCRIPTION,
        PERMALINK: BLOG3_DESCRIPTION,
        BLOG4_PERMALINK: BLOG4_DESCRIPTION,
        BLOG5_PERMALINK: BLOG5_DESCRIPTION,
        BLOG6_PERMALINK: BLOG6_DESCRIPTION,
        BLOG7_PERMALINK: BLOG7_DESCRIPTION,
        BLOG8_PERMALINK: BLOG8_DESCRIPTION,
        BLOG9_PERMALINK: BLOG9_DESCRIPTION,
        BLOG10_PERMALINK: BLOG10_DESCRIPTION,
        BLOG11_PERMALINK: BLOG11_DESCRIPTION,
        BLOG12_PERMALINK: BLOG12_DESCRIPTION,
        BLOG13_PERMALINK: BLOG13_DESCRIPTION,
        BLOG14_PERMALINK: BLOG14_DESCRIPTION,
        BLOG15_PERMALINK: BLOG15_DESCRIPTION,
        BLOG16_PERMALINK: BLOG16_DESCRIPTION,
        BLOG17_PERMALINK: BLOG17_DESCRIPTION,
        BLOG18_PERMALINK: BLOG18_DESCRIPTION,
        BLOG19_PERMALINK: BLOG19_DESCRIPTION,
        BLOG20_PERMALINK: BLOG20_DESCRIPTION,
        BLOG21_PERMALINK: BLOG21_DESCRIPTION,
        BLOG22_PERMALINK: BLOG22_DESCRIPTION,
    }
    description = descriptions.get(permalink, title)
    base_page = re.sub(
        r'<meta name="description" content="[^"]*">',
        f'<meta name="description" content="{description}">',
        base_page,
        count=1,
    )
    base_page = re.sub(
        r'<meta property="og:description" content="[^"]*">',
        f'<meta property="og:description" content="{description}">',
        base_page,
        count=1,
    )
    base_page = re.sub(
        r'<link rel="canonical" href="[^"]*">',
        f'<link rel="canonical" href="{canonical_url}">',
        base_page,
        count=1,
    )
    base_page = re.sub(
        r'<meta property="og:title" content="[^"]*">',
        f'<meta property="og:title" content="{title}">',
        base_page,
        count=1,
    )
    base_page = re.sub(
        r'<meta property="og:url" content="[^"]*">',
        f'<meta property="og:url" content="{canonical_url}">',
        base_page,
        count=1,
    )
    start = base_page.index("      <h1>")
    end = base_page.index("    </article>", start)
    navigation_html = render_article_navigation(permalink) if include_navigation else ""
    replacement = f"""      <h1>{title}</h1>
      <p class="post-meta">固定ページ：{permalink}</p>
      </div>
      {navigation_html}
      {body_html}
"""
    result = base_page[:start] + replacement + base_page[end:]
    if noindex:
        result = result.replace("</head>", '<meta name="robots" content="noindex, nofollow">\n</head>', 1)
    return result

page1 = article_variant(page, BLOG1_TITLE, BLOG1_PERMALINK, blog1_html)
page2 = article_variant(page, BLOG2_TITLE, BLOG2_PERMALINK, blog2_html)
page3 = article_variant(page, TITLE, PERMALINK, html)
page4 = article_variant(page, BLOG4_TITLE, BLOG4_PERMALINK, blog4_html)
page5 = article_variant(page, BLOG5_TITLE, BLOG5_PERMALINK, blog5_html)
page6 = article_variant(page, BLOG6_TITLE, BLOG6_PERMALINK, blog6_html)
page7 = article_variant(page, BLOG7_TITLE, BLOG7_PERMALINK, blog7_html)
blog8_markdown = BLOG8_SOURCE.read_text(encoding="utf-8")
blog8_body = render_blog8_markdown(blog8_markdown)
page8 = article_variant(page, BLOG8_TITLE, BLOG8_PERMALINK, blog8_body)
page9 = article_variant(page, BLOG9_TITLE, BLOG9_PERMALINK, blog9_body)
page10 = article_variant(page, BLOG10_TITLE, BLOG10_PERMALINK, blog10_html)
page11 = article_variant(page, BLOG11_TITLE, BLOG11_PERMALINK, blog11_html)
page12 = article_variant(page, BLOG12_TITLE, BLOG12_PERMALINK, blog12_body)
page13 = article_variant(page, BLOG13_TITLE, BLOG13_PERMALINK, blog13_body)
page14 = article_variant(page, BLOG14_TITLE, BLOG14_PERMALINK, blog14_html)
page15 = article_variant(page, BLOG15_TITLE, BLOG15_PERMALINK, blog15_html)
page16 = article_variant(page, BLOG16_TITLE, BLOG16_PERMALINK, blog16_html)
page17 = article_variant(page, BLOG17_TITLE, BLOG17_PERMALINK, blog17_html)
page18 = article_variant(page, BLOG18_TITLE, BLOG18_PERMALINK, blog18_html)
page19 = article_variant(page, BLOG19_TITLE, BLOG19_PERMALINK, blog19_html)
page20 = article_variant(page, BLOG20_TITLE, BLOG20_PERMALINK, blog20_html)
page21 = article_variant(page, BLOG21_TITLE, BLOG21_PERMALINK, blog21_html)
page22 = article_variant(page, BLOG22_TITLE, BLOG22_PERMALINK, blog22_html)
page23 = article_variant(page, BLOG23_TITLE, BLOG23_PERMALINK, blog23_html)
(DIST / BLOG1_PERMALINK).write_text(page1, encoding="utf-8")
(DIST / BLOG2_PERMALINK).write_text(page2, encoding="utf-8")
(DIST / PERMALINK).write_text(page3, encoding="utf-8")
(DIST / BLOG4_PERMALINK).write_text(page4, encoding="utf-8")
(DIST / BLOG5_PERMALINK).write_text(page5, encoding="utf-8")
(DIST / BLOG6_PERMALINK).write_text(page6, encoding="utf-8")
(DIST / BLOG7_PERMALINK).write_text(page7, encoding="utf-8")
(DIST / BLOG8_PERMALINK).write_text(page8, encoding="utf-8")
(DIST / BLOG9_PERMALINK).write_text(page9, encoding="utf-8")
(DIST / BLOG10_PERMALINK).write_text(page10, encoding="utf-8")
(DIST / BLOG11_PERMALINK).write_text(page11, encoding="utf-8")
(DIST / BLOG12_PERMALINK).write_text(page12, encoding="utf-8")
(DIST / BLOG13_PERMALINK).write_text(page13, encoding="utf-8")
(DIST / BLOG14_PERMALINK).write_text(page14, encoding="utf-8")
(DIST / BLOG15_PERMALINK).write_text(page15, encoding="utf-8")
(DIST / BLOG16_PERMALINK).write_text(page16, encoding="utf-8")
(DIST / BLOG17_PERMALINK).write_text(page17, encoding="utf-8")
(DIST / BLOG18_PERMALINK).write_text(page18, encoding="utf-8")
(DIST / BLOG19_PERMALINK).write_text(page19, encoding="utf-8")
(DIST / BLOG20_PERMALINK).write_text(page20, encoding="utf-8")
(DIST / BLOG21_PERMALINK).write_text(page21, encoding="utf-8")
(DIST / BLOG22_PERMALINK).write_text(page22, encoding="utf-8")
(DIST / BLOG23_PERMALINK).write_text(page23, encoding="utf-8")


# Fail the build if BLOG-0017 is missing from the public article index.
if not any(item["permalink"] == BLOG17_PERMALINK for item in ARTICLES):
    raise SystemExit("BLOG-0017 must be included in public ARTICLES")
if not any(
    item["permalink"] == BLOG17_PERMALINK and item.get("published_date") == "2026-12-19"
    for item in ARTICLES
):
    raise SystemExit("BLOG-0017 must have its verified publication date")

if re.search(r"https://raw\.githubusercontent\.com/.*/BLOG-0003/images/", html):
    raise SystemExit("unrewritten raw GitHub image URL remains")

# Audit local image references across every generated page, not only the source
# HTML for the third article. Earlier article variants and static pages must also
# be checked because they can contain independent image references.
missing = set()
for generated_page in DIST.glob("*.html"):
    generated_html = generated_page.read_text(encoding="utf-8")
    missing.update(
        name
        for name in re.findall(r'src="images/([^"]+)"', generated_html)
        if not (DIST / "images" / name).is_file()
    )
if missing:
    raise SystemExit("missing local images: " + ", ".join(sorted(missing)))
if not (DIST / "audio" / "Piston_and_Steel.mp3").is_file():
    raise SystemExit("missing generated audio asset: audio/Piston_and_Steel.mp3")


def is_noindex_page(page_html):
    """Return whether a page's robots meta tag explicitly contains noindex."""
    for tag in re.findall(r"<meta\b[^>]*>", page_html, re.IGNORECASE):
        name_match = re.search(r"""name=["']robots["']""", tag, re.IGNORECASE)
        content_match = re.search(r"""content=["']([^"']*)["']""", tag, re.IGNORECASE)
        if (
            name_match
            and content_match
            and re.search(r"\bnoindex\b", content_match.group(1), re.IGNORECASE)
        ):
            return True
    return False

def build_xml_sitemap():
    """Build the XML sitemap from generated canonical public pages."""
    base_url = "https://takalenny-blip.github.io/ai-project"
    urls = []
    for page_path in sorted(DIST.glob("*.html")):
        # The HTML sitemap is navigation, not a content URL to submit in the XML sitemap.
        if page_path.name == "sitemap.html":
            continue
        page_html = page_path.read_text(encoding="utf-8")
        if is_noindex_page(page_html):
            continue
        canonical_match = re.search(
            r'<link rel="canonical" href="([^"]+)"',
            page_html,
        )
        if not canonical_match:
            continue
        canonical_url = html_module.unescape(canonical_match.group(1)).strip()
        if canonical_url.rstrip("/") != base_url and not canonical_url.startswith(base_url + "/"):
            continue
        urls.append(canonical_url)

    homepage = base_url + "/"
    if homepage not in urls:
        raise SystemExit("XML sitemap generation failed: canonical homepage is missing")
    if len(urls) != len(set(urls)):
        raise SystemExit("XML sitemap generation failed: duplicate canonical URLs")

    urls.sort(key=lambda url: (url != homepage, url))
    entries = "\n".join(
        f"  <url><loc>{html_module.escape(url, quote=False)}</loc></url>"
        for url in urls
    )
    sitemap = (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        f"{entries}\n"
        "</urlset>\n"
    )
    (DIST / "sitemap.xml").write_text(sitemap, encoding="utf-8")
    print(f"built {DIST / 'sitemap.xml'} with {len(urls)} canonical pages")


def build_html_sitemap():
    base_url = "https://takalenny-blip.github.io/ai-project"
    public_pages = []
    for page_path in sorted(DIST.glob("*.html")):
        if page_path.name == "sitemap.html":
            continue
        page_html = page_path.read_text(encoding="utf-8")
        if is_noindex_page(page_html):
            continue
        canonical_match = re.search(
            r'<link rel="canonical" href="([^"]+)"',
            page_html,
        )
        title_match = re.search(r"<title>(.*?)</title>", page_html, re.DOTALL)
        if not canonical_match or not title_match:
            continue
        canonical_url = html_module.unescape(canonical_match.group(1))
        if canonical_url.rstrip("/") != base_url and not canonical_url.startswith(base_url + "/"):
            continue
        href = "./" if page_path.name == "index.html" else page_path.name
        title = html_module.unescape(title_match.group(1).strip())
        public_pages.append((href, title))

    if not any(href == "./" for href, _ in public_pages):
        raise SystemExit("HTML sitemap generation failed: public homepage is missing")
    if not public_pages:
        raise SystemExit("HTML sitemap generation failed: no public pages found")

    links = "\n".join(
        f'<li><a href="{html_module.escape(href, quote=True)}">{html_module.escape(title)}</a></li>'
        for href, title in public_pages
    )
    html_sitemap = f"""<!doctype html>
<html lang="ja">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>サイトマップ｜たか’sブログ</title>
<meta name="description" content="たか’sブログの記事一覧。">
<link rel="canonical" href="{base_url}/sitemap.html">
<style>
* {{ box-sizing: border-box; }}
body {{ margin: 0; background: #363636; color: #eee7db; font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", "Noto Sans JP", sans-serif; line-height: 1.9; }}
main {{ max-width: 850px; margin: 0 auto; padding: 48px 24px 72px; }}
h1 {{ font-family: Georgia, "Noto Serif JP", serif; font-weight: 500; }}
p {{ color: #aaa093; }}
ul {{ list-style: none; padding: 0; }}
li {{ padding: 18px 0; border-bottom: 1px solid #3d3933; }}
a {{ color: #c4a46a; text-decoration: none; }}
a:hover {{ text-decoration: underline; }}
.home {{ display: inline-block; margin-top: 30px; }}
.site-footer {{ border-top:1px solid #3d3933; color:#aaa093; text-align:center; padding:30px 18px; font-size:.76rem; letter-spacing:.04em; }}
.site-footer p {{ margin:.8em 0 0; }}
</style>
</head>
<body>
<main>
<h1>サイトマップ</h1>
<p>たか’sブログの記事一覧</p>
<ul>
{links}
</ul>
<a class="home" href="./">← トップページへ戻る</a>
</main>
{render_footer()}
</body>
</html>
"""
    (DIST / "sitemap.html").write_text(html_sitemap, encoding="utf-8")
    print(f"built {DIST / 'sitemap.html'} with {len(public_pages)} public pages")


def build_static_page(title, permalink, description, body):
    canonical_url = f"https://takalenny-blip.github.io/ai-project/{permalink}"
    page_html = f"""<!doctype html>
<html lang="ja">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}｜たか’sブログ</title>
<meta name="description" content="{description}">
<link rel="canonical" href="{canonical_url}">
<style>
* {{ box-sizing:border-box; }}
:root {{ --ink:#eee7db; --muted:#aaa093; --paper:#363636; --cream:#2d2b28; --line:#3d3933; --accent:#b3945a; }}
body {{ margin:0; background:var(--paper); color:var(--ink); font-family:-apple-system,BlinkMacSystemFont,"Segoe UI","Noto Sans JP",sans-serif; line-height:1.9; }}
.site-header {{ max-width:1120px; margin:0 auto; padding:30px 28px 26px; }}
.site-header img {{ display:block; width:100%; max-height:240px; object-fit:cover; height:auto; border:1px solid var(--line); }}
.banner {{ border-block:1px solid var(--line); background:var(--cream); color:var(--muted); padding:13px max(18px, calc((100% - 1064px)/2)); font-size:.78rem; letter-spacing:.08em; }}
main {{ max-width:850px; margin:0 auto; padding:48px 24px 72px; }}
h1 {{ font-family:Georgia,"Noto Serif JP",serif; font-weight:500; line-height:1.45; }}
a {{ color:#c4a46a; }}
.site-footer {{ border-top:1px solid var(--line); color:var(--muted); text-align:center; padding:30px 18px; font-size:.76rem; letter-spacing:.04em; }}
.site-footer p {{ margin:.8em 0 0; }}
@media(max-width:700px) {{ .site-header {{ padding:22px 18px 18px; }} .site-header img {{ max-height:180px; }} main {{ padding:36px 18px 54px; }} }}
</style>
</head>
<body>
<header class="site-header"><a href="./" aria-label="たか’sブログ ホーム"><img src="images/taka-blog-banner.jpg" alt="たか’sブログ"></a></header>
<div class="banner">{SERIES_TITLE}</div>
<main>
<h1>{title}</h1>
{body}
</main>
{render_footer()}
</body>
</html>
"""
    (DIST / permalink).write_text(page_html, encoding="utf-8")


def build_collection_page(title, permalink, description, articles, intro, category_buttons=None, category_sections=None):
    canonical_url = f"https://takalenny-blip.github.io/ai-project/{permalink}"
    if category_buttons:
        cards = "\n".join(
            f"""<a class=\"series-button\" href=\"{html_module.escape(href, quote=True)}\">
  <span class=\"series-button-label\">{html_module.escape(label)}</span>
  <span class=\"series-button-description\">{html_module.escape(detail)}</span>
</a>"""
            for label, detail, href in category_buttons
        )
    elif permalink == "ai-try.html":
        cards = "\n".join(
            f"""<a class=\"series-button\" href=\"{html_module.escape(item['permalink'], quote=True)}\">
  <span class=\"series-button-label\">小説編</span>
  <span class=\"series-button-description\">マンガを作るつもりが、AIと小説を書き上げることになった創作の記録。</span>
</a>"""
            for item in articles
        )
    else:
        rendered_cards = []
        for item in articles:
            if item.get("published", True):
                heading = (
                    f'<h2><a href="{html_module.escape(item["permalink"], quote=True)}">'
                    f'{html_module.escape(item["title"])}</a></h2>'
                )
                status = ""
            else:
                heading = f'<h2>{html_module.escape(item["title"])}</h2>'
                status = '<p class="collection-status">公開準備中</p>'
            rendered_cards.append(
                f"""<article class="collection-card">
  <p class="collection-part">{html_module.escape(item['part'])}</p>
  {heading}
  {status}
  <p>{html_module.escape(item['description'])}</p>
</article>"""
            )
        cards = "\n".join(rendered_cards)
    sections_html = "\n".join(
        f"""<section id="{html_module.escape(anchor, quote=True)}" class="collection-card">
  <h2>{html_module.escape(label)}</h2>
  <p>{html_module.escape(detail)}</p>
</section>"""
        for label, detail, anchor in (category_sections or [])
    )
    page_html = f"""<!doctype html>
<html lang="ja">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html_module.escape(title)}｜たか’sブログ</title>
<meta name="description" content="{html_module.escape(description, quote=True)}">
<link rel="canonical" href="{canonical_url}">
<style>
* {{ box-sizing:border-box; }}
:root {{ --ink:#eee7db; --muted:#aaa093; --paper:#363636; --line:#3d3933; --accent:#b3945a; }}
body {{ margin:0; background:var(--paper); color:var(--ink); font-family:-apple-system,BlinkMacSystemFont,"Segoe UI","Noto Sans JP",sans-serif; line-height:1.9; }}
header {{ max-width:1120px; margin:0 auto; padding:30px 28px 26px; }}
header a {{ display:block; }}
header img {{ display:block; width:100%; max-height:240px; object-fit:cover; height:auto; border:1px solid var(--line); }}
main {{ max-width:900px; margin:0 auto; padding:42px 24px 76px; }}
.kicker {{ margin:0 0 10px; color:var(--accent); font-size:.76rem; letter-spacing:.12em; font-weight:700; }}
h1 {{ margin:0; font-family:Georgia,"Noto Serif JP",serif; font-size:clamp(1.9rem,4vw,2.7rem); font-weight:500; line-height:1.4; }}
.intro {{ margin:14px 0 32px; color:var(--muted); }}
.collection-card {{ padding:22px 0; border-top:1px solid var(--line); }}
.collection-part {{ margin:0 0 7px; color:var(--accent); font-size:.76rem; letter-spacing:.06em; }}
.collection-status {{ margin:0 0 8px; color:#d8b979; font-size:.76rem; font-weight:700; }}
.collection-card h2 {{ margin:0 0 8px; font-family:Georgia,"Noto Serif JP",serif; font-size:1.25rem; font-weight:500; line-height:1.55; }}
.collection-card p:last-child {{ margin:0; color:var(--muted); font-size:.9rem; }}
.series-button {{ display:flex; flex-direction:column; gap:5px; padding:20px 24px; margin:0 0 14px; border:1px solid #786342; border-radius:8px; background:linear-gradient(115deg,#292722 0%,#3a342a 55%,#292722 100%); color:#fff4df; text-decoration:none; transition:border-color .15s, transform .15s; }}
.series-button:hover {{ border-color:#d8b979; transform:translateY(-2px); }}
.series-button-label {{ font-family:Georgia,"Noto Serif JP",serif; font-size:1.3rem; }}
.series-button-description {{ color:var(--muted); font-size:.88rem; }}
.collection-nav {{ display:flex; flex-wrap:wrap; gap:12px; margin-top:30px; }}
.collection-nav a {{ display:inline-block; padding:10px 18px; border:1px solid var(--line); border-radius:6px; text-decoration:none; }}
a {{ color:#c4a46a; }}
footer {{ border-top:1px solid var(--line); color:var(--muted); text-align:center; padding:30px 18px; font-size:.76rem; letter-spacing:.04em; }}
footer p {{ margin:.8em 0 0; }}
@media(max-width:700px) {{ header {{ padding:22px 18px 18px; }} header img {{ max-height:180px; }} main {{ padding:34px 18px 54px; }} }}
</style>
</head>
<body>
<header><a href="./" aria-label="たか’sブログ ホーム"><img src="images/taka-blog-banner.jpg" alt="たか’sブログ"></a></header>
<main>
  <p class="kicker">たか’sブログ｜記事シリーズ</p>
  <h1>{html_module.escape(title)}</h1>
  <p class="intro">{html_module.escape(intro)}</p>
  {cards}
  {sections_html}
  <nav class="collection-nav" aria-label="ブログ内ナビゲーション">
    {f'<a href="ai-try.html">AIとやってみるへ戻る</a>' if permalink in (BLOG5_LIST_PERMALINK, BLOG9_LIST_PERMALINK) else ""}
    <a href="articles.html">すべての記事</a>
    <a href="./">← トップページへ戻る</a>
  </nav>
</main>
{render_footer()}
</body>
</html>
"""
    (DIST / permalink).write_text(page_html, encoding="utf-8")


build_collection_page(
    "AI環境構築",
    "ai-environment.html",
    "AIを使う環境を整え、試行錯誤を記録してきた記事シリーズ。",
    ARTICLES[:4],
    "AIとのやりとりを残す方法、古いPCの再活用、GitHubでの記録と作業管理、実践から得た学びをまとめています。",
)
build_collection_page(
    "AIとやってみる",
    "ai-try.html",
    "AIと一緒に創作や新しいことに挑戦した記録。",
    [],
    "AIと一緒に試し、考え、形にしていく過程を記録するシリーズです。小説編・音楽編・ブログ運営編を公開しています。",
    [
        ("小説編", "マンガ制作から小説の完成まで、AIとの創作の試行錯誤を記録。", BLOG5_LIST_PERMALINK),
        ("音楽編", "ChatGPTで設計し、Geminiでオリジナル曲を生成した体験。", BLOG9_LIST_PERMALINK),
        ("ブログ運営編", "コメント欄を検討し、AIと相談しながらお問い合わせフォームを設置した記録。", BLOG12_PERMALINK),
    ],
)

build_collection_page(
    "小説編",
    BLOG5_LIST_PERMALINK,
    BLOG5_DESCRIPTION,
    [item for item in ARTICLES if item["permalink"] == BLOG5_PERMALINK],
    "AIとマンガ制作から小説の完成まで取り組んだ記録です。",
)
build_collection_page(
    "音楽編",
    BLOG9_LIST_PERMALINK,
    BLOG9_DESCRIPTION,
    [item for item in ARTICLES if item["permalink"] == BLOG9_PERMALINK],
    "AIと相談しながら音楽を設計し、実際に曲を生成した記録です。",
)

build_collection_page(
    "たかのおすすめ",
    "recommendations.html",
    "音楽・映画・漫画など、自分がいいと思った作品を紹介するシリーズ。",
    [],
    "独断と偏見で選んだ、お気に入りです。どちらかといえば、世間ではあまり知られていない、隠れた掘り出し物を紹介していきたいと思っています。",
    [
        ("おすすめ（音楽）", "公開中の音楽記事を一覧で紹介します。", "recommendations-music.html"),
        ("おすすめ（映画）", "公開中の映画記事を一覧で紹介します。", "recommendations-movie.html"),
        ("おすすめ（漫画）", "公開中の漫画記事を一覧で紹介します。", "recommendations-manga.html"),
        ("おすすめ（アプリ等）", "実際に使って便利だと感じたアプリやサービスを紹介します。", "recommendations-apps.html"),
    ],
)
build_collection_page(
    "おすすめ（音楽）",
    "recommendations-music.html",
    "たかが出会った、おすすめの音楽を紹介する記事一覧。",
    [item for item in ARTICLES if item["permalink"] in (BLOG6_PERMALINK, BLOG15_PERMALINK)],
    "自分が出会った、いいと思える音楽を紹介します。記事が増えたら、この一覧に新しいものから追加していきます。",
)
build_collection_page(
    "おすすめ（映画）",
    "recommendations-movie.html",
    "たかのおすすめ映画の記事一覧。",
    [
        item
        for item in ARTICLES
        if item["permalink"] in {BLOG7_PERMALINK, BLOG23_PERMALINK}
    ],
    "映画のおすすめ記事を紹介します。", 
)
build_collection_page(
    "おすすめ（漫画）",
    "recommendations-manga.html",
    "たかのおすすめ漫画の記事一覧。",
    [item for item in ARTICLES if item["permalink"] == BLOG10_PERMALINK],
    "印象に残った漫画や、読んで驚かされた作品を紹介します。",
)

build_collection_page(
    "おすすめ（アプリ等）",
    "recommendations-apps.html",
    "たかが実際に使っているアプリやサービスを紹介する記事一覧。",
    [item for item in ARTICLES if item["permalink"] == BLOG22_PERMALINK],
    "実際に使って便利だと感じたアプリやサービスを紹介します。",
)
MEDIA_MANAGEMENT_ARTICLES = [
    next(item for item in ARTICLES if item["permalink"] == BLOG18_PERMALINK),
    next(item for item in ARTICLES if item["permalink"] == BLOG19_PERMALINK),
    next(item for item in ARTICLES if item["permalink"] == BLOG20_PERMALINK),
    next(item for item in ARTICLES if item["permalink"] == BLOG21_PERMALINK),
]

build_collection_page(
    "メディア管理",
    "media-management.html",
    "音楽・マンガ・写真・映画などのメディアを整理・記録する方法を紹介する全4部作シリーズ。",
    MEDIA_MANAGEMENT_ARTICLES,
    "音楽、マンガ、映画・映像、Memento Database。メディアの種類に合わせて保存・整理・評価・記録する方法を、全4部作で紹介します。",
)

build_collection_page(
    "丸得情報",
    "marutoku.html",
    "電気料金や家庭の節約など、暮らしに役立つ情報を紹介する記事一覧。",
    [item for item in ARTICLES if item["permalink"] in (BLOG8_PERMALINK, BLOG11_PERMALINK, BLOG13_PERMALINK, BLOG14_PERMALINK, BLOG17_PERMALINK)],
    "電気料金や家庭の節約など、実際に試したことや暮らしに役立つ情報を紹介します。",
)


build_static_page(
    "ブログについて",
    "about.html",
    "たか’sブログの目的と、記事に残していることを紹介します。",
    "<p>このブログでは、AIとのやりとりをきっかけに生まれた試行錯誤や、そこから得た経験を記録しています。</p><p>完成した結果だけでなく、うまくいかなかったことや、考えが変わっていく過程も残していきます。</p>",
)
build_static_page(
    "お問い合わせ",
    "contact.html",
    "たか’sブログへのご質問・ご意見などをお送りいただけます。",
    """<p>ブログをご覧いただきありがとうございます。</p>
<p>記事の感想、ご質問、ご意見、ご連絡などがありましたら、こちらのフォームからお送りください。</p>
<p>お名前とメールアドレスは任意です。返信を希望する場合は、メールアドレスをご記入ください。</p>
<iframe
  data-tally-src="https://tally.so/embed/zEDq1M?alignLeft=1&amp;hideTitle=1&amp;dynamicHeight=1"
  loading="lazy"
  width="100%"
  height="500"
  frameborder="0"
  marginheight="0"
  marginwidth="0"
  title="たか’sブログ｜お問い合わせ"
></iframe>
<script>
var d=document,w="https://tally.so/widgets/embed.js",v=function(){"undefined"!=typeof Tally?Tally.loadEmbeds():d.querySelectorAll("iframe[data-tally-src]:not([src])").forEach((function(e){e.src=e.dataset.tallySrc}))};if("undefined"!=typeof Tally)v();else if(d.querySelector('script[src="'+w+'"]')==null){var s=d.createElement("script");s.src=w;s.onload=v;s.onerror=v;d.body.appendChild(s);}
</script>""",
)
build_static_page(
    "プライバシーポリシー",
    "privacy.html",
    "たか’sブログにおける個人情報と外部サービスの取扱いについて。",
    "<p>当サイトでは、お問い合わせを受け付けるため、Tally（Tally BV）が提供するフォームを利用しています。</p><p>フォームに入力されたお名前、メールアドレス、お問い合わせ内容はTallyに送信され、お問い合わせへの対応や必要な返信のために利用します。お名前とメールアドレスは任意ですが、返信を希望する場合はメールアドレスをご記入ください。</p><p>フォームの回答データはTallyのサービス上で処理・保存されます。Tallyは、フォーム作成者が回答データを管理し、Tallyはフォーム作成者に代わってデータを保存すると説明しています。また、メール通知機能を有効にした場合、Tallyの説明ではSendGridがフォーム回答を処理する場合があります。詳しくは<a href=\"https://tally.so/help/gdpr\" target=\"_blank\" rel=\"noopener noreferrer\">Tallyのプライバシー・GDPRに関する説明</a>をご確認ください。</p><p>お問い合わせには、パスワードなどの秘密情報や、問い合わせの目的に関係のない機微な個人情報を入力しないでください。</p><p>送信された内容は、お問い合わせへの対応に必要な範囲で管理し、不要になったものは削除します。</p><p>サイトの閲覧に伴い、GitHub Pagesなどのホスティングサービスが技術的なアクセス情報を処理する場合があります。記事から外部サイトへ移動した場合、そのサイトでの情報の取扱いは移動先の方針に従います。</p>",
)
build_static_page(
    "すべての記事（新着順）",
    "articles.html",
    "たか’sブログの記事を新着順で一覧できます。",
    "<p>新しい記事から順に掲載しています。</p><ol style='list-style:none; margin:28px 0; padding:0;'>"
    + "".join(
        f"<li style='padding:20px 0; border-bottom:1px solid #3d3933;'>"
        f"<p style='margin:0 0 6px; color:#b3945a; font-size:.78rem; letter-spacing:.08em;'>{html_module.escape(item['part'])}</p>"
        f"<h2 style='margin:0 0 8px; font-family:Georgia,\"Noto Serif JP\",serif; font-weight:500; line-height:1.5;'>"
        f"<a href='{html_module.escape(item['permalink'], quote=True)}'>{html_module.escape(item['title'])}</a></h2>"
        f"<p style='margin:0; color:#aaa093; font-size:.9rem;'>{html_module.escape(item['description'])}</p>"
        f"</li>"
        for item in reversed(ARTICLES)
    )
    + "</ol><p><a href='./'>← トップページへ戻る</a></p>",
)
build_html_sitemap()
build_xml_sitemap()


def apply_accessible_link_colors():
    """Use one high-contrast link palette across generated public pages."""
    css = """<style id="accessible-link-colors">
nav a:link, nav a:visited,
article a:link, article a:visited,
.site-footer a:link, .site-footer a:visited,
.sidebar-section a:link, .sidebar-section a:visited,
.article-navigation a:link, .article-navigation a:visited,
.content a:link, .content a:visited,
main > a:link, main > a:visited {
  color: #9fd7ff;
  text-decoration-thickness: 0.08em;
  text-underline-offset: 0.18em;
}
nav a:hover, article a:hover, .site-footer a:hover, .sidebar-section a:hover,
.article-navigation a:hover, .content a:hover, main > a:hover {
  color: #ffffff;
  text-decoration: underline;
  text-decoration-thickness: 0.12em;
}
a:focus-visible {
  outline: 3px solid #ffd166;
  outline-offset: 3px;
  border-radius: 2px;
}
</style>"""
    for page_path in DIST.glob("*.html"):
        page_html = page_path.read_text(encoding="utf-8")
        if "</head>" not in page_html:
            raise SystemExit(f"cannot add accessible link colors: missing </head> in {page_path.name}")
        if 'id="accessible-link-colors"' not in page_html:
            page_html = page_html.replace("</head>", css + "\n</head>", 1)
        if page_path.name != "quote-samples.html" and 'G-X863DLC8HL' not in page_html:
            ga4_tag = """<script async src="https://www.googletagmanager.com/gtag/js?id=G-X863DLC8HL"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){dataLayer.push(arguments);}
  gtag('js', new Date());
  gtag('config', 'G-X863DLC8HL');
</script>"""
            page_html = page_html.replace("</head>", ga4_tag + "\n</head>", 1)
        page_path.write_text(page_html, encoding="utf-8")


apply_accessible_link_colors()


def apply_social_metadata_and_structured_data():
    """Keep social previews and JSON-LD consistent with each canonical page."""
    home_url = "https://takalenny-blip.github.io/ai-project/"
    publisher = {
        "@type": "Organization",
        "name": "たか’sブログ",
        "url": home_url,
        "logo": {"@type": "ImageObject", "url": SITE_IMAGE_URL},
    }
    article_by_path = {f"/{item['permalink']}": item for item in ARTICLES}

    for page_path in sorted(DIST.glob("*.html")):
        page_html = page_path.read_text(encoding="utf-8")
        if page_path.name == "quote-samples.html":
            continue
        canonical_match = re.search(
            r'<link rel="canonical" href="([^"]+)"', page_html
        )
        title_match = re.search(r"<title>(.*?)</title>", page_html, re.DOTALL)
        description_match = re.search(
            r'<meta name="description" content="([^"]*)"', page_html
        )
        if not canonical_match or not title_match or not description_match:
            continue

        canonical = html_module.unescape(canonical_match.group(1)).strip()
        title = html_module.unescape(title_match.group(1).strip())
        description = html_module.unescape(description_match.group(1).strip())
        page_path_part = "/" if page_path.name == "index.html" else f"/{page_path.name}"
        article = article_by_path.get(page_path_part)

        if page_path.name == "index.html":
            schema_type = "WebSite"
            og_type = "website"
            schema = {
                "@context": "https://schema.org",
                "@type": schema_type,
                "name": title,
                "url": canonical,
                "description": description,
                "inLanguage": "ja-JP",
                "publisher": publisher,
            }
        elif article:
            schema_type = "BlogPosting"
            og_type = "article"
            schema = {
                "@context": "https://schema.org",
                "@type": schema_type,
                "headline": title,
                "description": description,
                "url": canonical,
                "mainEntityOfPage": {"@type": "WebPage", "@id": canonical},
                "image": SITE_IMAGE_URL,
                "author": {"@type": "Person", "name": "たか"},
                "publisher": publisher,
                "inLanguage": "ja-JP",
            }
        elif page_path.name == "about.html":
            schema_type = "AboutPage"
            og_type = "website"
            schema = {
                "@context": "https://schema.org",
                "@type": schema_type,
                "name": title,
                "description": description,
                "url": canonical,
                "inLanguage": "ja-JP",
                "isPartOf": {"@type": "WebSite", "url": home_url, "name": "たか’sブログ"},
            }
        elif page_path.name == "privacy.html":
            schema_type = "PrivacyPolicy"
            og_type = "website"
            schema = {
                "@context": "https://schema.org",
                "@type": schema_type,
                "name": title,
                "description": description,
                "url": canonical,
                "inLanguage": "ja-JP",
                "isPartOf": {"@type": "WebSite", "url": home_url, "name": "たか’sブログ"},
            }
        else:
            schema_type = "WebPage"
            og_type = "website"
            schema = {
                "@context": "https://schema.org",
                "@type": schema_type,
                "name": title,
                "description": description,
                "url": canonical,
                "inLanguage": "ja-JP",
                "isPartOf": {"@type": "WebSite", "url": home_url, "name": "たか’sブログ"},
            }

        metadata = {
            "og:type": og_type,
            "og:title": title,
            "og:description": description,
            "og:url": canonical,
            "og:image": SITE_IMAGE_URL,
            "og:image:alt": "たか’sブログのサイトバナー",
        }
        for prop, value in metadata.items():
            pattern = rf'<meta property="{re.escape(prop)}" content="[^"]*">'
            tag = f'<meta property="{prop}" content="{html_module.escape(value, quote=True)}">'
            if re.search(pattern, page_html):
                page_html = re.sub(pattern, lambda _match, tag=tag: tag, page_html, count=1)
            else:
                page_html = page_html.replace("</head>", tag + "\n</head>", 1)

        twitter_tag = '<meta name="twitter:card" content="summary_large_image">'
        if 'name="twitter:card"' not in page_html:
            page_html = page_html.replace("</head>", twitter_tag + "\n</head>", 1)

        json_ld = (
            '<script type="application/ld+json">\n'
            + json.dumps(schema, ensure_ascii=False, separators=(",", ":"))
            + "\n</script>"
        )
        if 'type="application/ld+json"' in page_html:
            page_html = re.sub(
                r'<script type="application/ld\+json">.*?</script>',
                lambda _match: json_ld,
                page_html,
                count=1,
                flags=re.DOTALL,
            )
        else:
            page_html = page_html.replace("</head>", json_ld + "\n</head>", 1)
        page_path.write_text(page_html, encoding="utf-8")


apply_social_metadata_and_structured_data()

print(f"built {DIST / 'index.html'}")
print(f"built {DIST / PERMALINK}")
print(f"built {DIST / BLOG1_PERMALINK}")
print(f"built {DIST / BLOG2_PERMALINK}")
print(f"built {DIST / BLOG4_PERMALINK}")
print(f"built {DIST / BLOG5_PERMALINK}")
print(f"built {DIST / BLOG6_PERMALINK}")
print(f"built {DIST / BLOG7_PERMALINK}")
print(f"built {DIST / BLOG8_PERMALINK}")
print(f"built {DIST / BLOG10_PERMALINK}")
print(f"built {DIST / BLOG11_PERMALINK}")
print(f"built {DIST / BLOG12_PERMALINK}")
print(f"built {DIST / BLOG13_PERMALINK}")
print(f"built {DIST / BLOG14_PERMALINK}")
print(f"built {DIST / BLOG15_PERMALINK}")
print(f"built {DIST / BLOG16_PERMALINK}")
print(f"built {DIST / BLOG17_PERMALINK}")
print(f"built {DIST / BLOG18_PERMALINK}")
print(f"built {DIST / BLOG19_PERMALINK}")
print(f"images: {len(list((DIST / 'images').iterdir()))}")
