#!/usr/bin/env python3
"""docs/ のサポート・プライバシーポリシー・利用規約ページを作る。

文言はこのファイルで管理する。編集したら `python3 scripts/build_pages.py` を実行する(HTMLは直接編集しない)。
App Store に公開されたら APP_STORE_URL を入れて再実行する。
"""
from pathlib import Path
from urllib.parse import quote

DOCS = Path(__file__).resolve().parent.parent / "docs"
APP = "簿記2級 図で解く計算問題"
DEVELOPER = "Takaho Hayashi(個人開発)"
MAIL = "appfactorycloud@gmail.com"
UPDATED = "2026年12月4日"
APP_ID = "6842900388"
APP_STORE_URL = f"https://apps.apple.com/jp/app/id{APP_ID}"
SUBJECT = quote(f"【{APP}】お問い合わせ")

NAV = [("index.html", "サポート"), ("privacy.html", "プライバシーポリシー"), ("terms.html", "利用規約")]


def store_line() -> str:
    if APP_STORE_URL:
        return f'App Store: <a href="{APP_STORE_URL}">{APP}</a>'
    return "App Store: 公開準備中"


def page(fname: str, title: str, body: str, desc: str) -> None:
    current = ' aria-current="page"'
    nav = "\n".join(f'    <a href="{href}"{current if href == fname else ""}>{label}</a>' for href, label in NAV)
    html = f"""<!DOCTYPE html>
<html lang="ja">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<meta name="apple-itunes-app" content="app-id={APP_ID}">
<title>{title} | {APP}</title>
<meta name="description" content="{desc}">
<link rel="icon" href="icon.png">
<link rel="apple-touch-icon" href="icon.png">
<link rel="stylesheet" href="style.css">
</head>
<body>
<header>
  <div class="inner">
    <img src="icon.png" alt="">
    <div>
      <h1>{APP}</h1>
      <p>iPhone・iPad 向けの日商簿記2級の学習アプリ<br>開発・運営: {DEVELOPER} / {store_line()}</p>
    </div>
  </div>
</header>
<nav>
  <div class="inner">
{nav}
  </div>
</nav>
<main>
{body}
</main>
<footer>
  <div class="inner">
    本アプリは個人が開発した学習アプリです。日本商工会議所・各地商工会議所その他の団体とは提携・協力・監修の関係はありません。<br>
    お問い合わせ: <a href="mailto:{MAIL}">{MAIL}</a>
  </div>
</footer>
</body>
</html>
"""
    (DOCS / fname).write_text(html, encoding="utf-8")


SUPPORT = f"""<h2>サポート</h2>
<p class="appstore"><a class="appstore-btn" href="{APP_STORE_URL}">App Storeでダウンロード</a></p>
<p>試験の概要・2027年4月の改定・合格率とアプリの紹介は、<a href="https://takeiho.com/apps/boki2/">簿記2級 図で解く計算問題のページ(takeiho.com)</a>にまとめています。</p>
<p>「{APP}」は、日商簿記検定2級の計算問題(第2問〜第5問)を、図を埋めてから解く iPhone・iPad 向けの学習アプリです。連結会計・財務諸表・原価計算・差異分析・CVP分析など18種類の計算問題を毎回ちがう数字で出題し、BOX図・タイムテーブル・シュラッター図などの空欄を先に埋めてから解答の表に進めます。仕訳(第1問・第4問)と90分の模擬試験も、ネット試験と同じ形式で練習できます。</p>

<div class="card">
  <p style="margin:0">不具合のご報告、ご質問、ご要望、問題の誤りのご指摘は、下記のメールアドレスまでお送りください。通常3営業日以内に返信します。</p>
  <p class="contact" style="margin:8px 0 0"><a href="mailto:{MAIL}?subject={SUBJECT}">{MAIL}</a></p>
  <p class="note" style="margin:8px 0 0">不具合のご報告では、お使いの端末・iOS のバージョン・アプリのバージョン(設定画面に表示)と、そのときの操作を書いていただけると早く確認できます。</p>
</div>

<h2>動作環境</h2>
<ul>
  <li>iOS 17.0 以降の iPhone・iPad</li>
  <li>インターネット接続は不要です(購入・購入の復元と、iCloud で学習の記録をそろえるときだけ通信します)</li>
</ul>

<h2>主な機能</h2>
<ul>
  <li>計算問題18種類(第2問: 連結会計・株主資本等変動計算書・勘定記入・銀行勘定調整表・語句の選択、第3問: 損益計算書・貸借対照表・決算整理後残高試算表・精算表・本支店会計・製造業の決算、第4問: 総合原価計算・工程別/組別/等級別・個別原価計算・部門別計算・標準原価計算の勘定記入、第5問: 標準原価計算の差異分析・直接原価計算とCVP分析)。数字は毎回アプリが作成</li>
  <li>図を埋めて解く: 解答の表の前に、その問題の図(BOX図・タイムテーブル・シュラッター図など)の空欄を埋めて確かめる</li>
  <li>図つきの解説(7種類の図)と、まとめタブの「図の読み方」</li>
  <li>仕訳の演習(商業簿記14章・工業簿記5章)。ネット試験と同じ借方・貸方の表に、科目ボタンと電卓つきテンキーで入力。間違えたときは「なぜこの科目か」も表示</li>
  <li>90分・100点の模擬試験(中断して再開できます)と合格予測</li>
  <li>章ごとの要点、勘定科目の一覧、2027年4月の出題範囲の改定の解説</li>
  <li>学習のお知らせ(通知)、ホーム画面のウィジェット、iCloud で iPhone・iPad の学習の記録をそろえる機能</li>
</ul>

<h2>よくあるご質問</h2>
<h3>購入した「全機能の解放」が反映されない</h3>
<p>ホーム右上の歯車(設定)→「購入を復元」をお試しください。購入したときと同じ Apple アカウントでサインインしている必要があります。直らないときは上記のメールアドレスまでご連絡ください。</p>
<h3>機種変更・再インストールをした</h3>
<p>購入は「購入を復元」で戻せます。学習の記録(解答の履歴・模擬試験の結果など)は、設定の「iCloudで学習の記録をそろえる」がオン(初期設定)なら、同じ Apple アカウントでサインインした端末に引き継がれます。オフにしていた場合や iCloud を使っていない場合は、別の端末への引き継ぎや、アプリを削除した後の復元はできません。</p>
<h3>2027年4月の出題範囲の改定に対応していますか</h3>
<p>対応しています。日本商工会議所が2026年7月31日に公表した出題区分表の改定(2027年4月1日以降の試験に適用)にもとづき、手形・債権の譲渡を範囲から外し、リースは使用権資産・リース負債で出題します。設定の「受験時期」で範囲を選べます(「試験日から自動」にすると、試験日で切り替わります)。</p>
<h3>計算問題や模擬試験の点数はどう決めていますか</h3>
<p>本試験では空欄ごとの配点が公表されていないため、正解した空欄の割合で大問の配点を按分しています。大問の配点は受験指導校などが公表している一般的なもの(第1問〜第3問 各20点、第4問28点、第5問12点)を使っています。</p>
<h3>返金を希望したい</h3>
<p>App 内課金の決済は Apple が行っているため、返金は Apple の「<a href="https://reportaproblem.apple.com/">問題を報告する</a>」ページからお手続きください。</p>
<h3>問題の誤りを見つけた</h3>
<p>章の名前と問題文の最初の部分(計算問題は種類の名前と、問題の画面の数字)を添えて、上記のメールアドレスまでお知らせください。確認してアップデートで直します。</p>

<h2>内容について</h2>
<p>問題・解説はすべて開発者が作ったオリジナルで、検定試験の過去問題・サンプル問題や市販の教材の文章は載せていません。出題範囲は日本商工会議所の出題区分表に合わせています。試験日程・受験料などの最新の情報は、<a href="https://www.kentei.ne.jp/bookkeeping">商工会議所の検定試験サイト</a>でご確認ください。</p>
"""

PRIVACY = f"""<h2>プライバシーポリシー</h2>
<p class="updated">制定日・最終更新日: {UPDATED}</p>
<p>{DEVELOPER.split("(")[0]}(以下「開発者」)は、「{APP}」(以下「本アプリ」)での利用者の情報の扱いについて、次のとおり定めます。</p>

<h3>1. 取得する情報</h3>
<p>本アプリは、利用者を特定できる個人情報(氏名・メールアドレス・電話番号・位置情報・端末の識別子など)を取得しません。</p>
<p>本アプリを使うと、次の情報がお使いの端末の中に保存されます。</p>
<ul>
  <li>学習の記録(仕訳の解答の履歴、計算問題と模擬試験の得点、途中まで解いた模擬試験、ブックマーク、学習した日)</li>
  <li>設定(試験日、受験時期、お知らせの時刻)</li>
  <li>App 内課金の購入の状態</li>
</ul>
<p>設定の「iCloudで学習の記録をそろえる」がオン(初期設定)のときは、学習の記録(途中まで解いた模擬試験を除く)が、利用者ご自身の iCloud(Apple のサービス)にも保存され、同じ Apple アカウントの端末どうしでそろえられます。設定は端末ごとです。iCloud に保存された情報は <a href="https://www.apple.com/jp/legal/privacy/">Apple のプライバシーポリシー</a>にしたがって扱われ、開発者が見ることはできません。この機能は設定でオフにできます。</p>
<p>学習のお知らせ(通知)は端末の中だけで予約します。ホーム画面のウィジェットに表示する情報(今日の1問・試験までの日数・予測点)は、端末の中のアプリとウィジェットの共有領域に置きます。</p>
<p>これらの情報が開発者のサーバーなどに送られることはなく、開発者を含む第三者が見ることはありません。</p>

<h3>2. App 内課金</h3>
<p>App 内課金(買い切り)は Apple の StoreKit で処理されます。決済の情報は <a href="https://www.apple.com/jp/legal/privacy/">Apple のプライバシーポリシー</a>にしたがって扱われ、開発者がクレジットカード番号などを受け取ることはありません。</p>

<h3>3. 広告・解析・トラッキング</h3>
<p>本アプリは広告を表示しません。アクセス解析のツールや第三者の SDK は組み込んでおらず、利用者の行動の追跡(トラッキング)はしていません。</p>

<h3>4. 第三者への提供</h3>
<p>開発者は利用者の情報を取得しないため、利用者の情報を第三者に提供・販売することはありません。</p>

<h3>5. 情報の削除</h3>
<p>設定画面の「学習の記録を消す」で、学習の記録を削除できます(iCloud でそろえている場合は、ほかの端末の記録も消えた状態になります)。本アプリを端末から削除すると、端末に保存された情報は削除されます。</p>

<h3>6. お子様の利用</h3>
<p>本アプリは個人情報を取得しないため、お子様の個人情報を取得することもありません。</p>

<h3>7. このポリシーの変更</h3>
<p>法令や本アプリの機能が変わったときなどに、このポリシーを改めることがあります。改めた内容は、このページに載せた時から効力を持ちます。</p>

<h3>8. お問い合わせ</h3>
<p class="contact"><a href="mailto:{MAIL}">{MAIL}</a></p>
"""

TERMS = f"""<h2>利用規約</h2>
<p class="updated">制定日・最終更新日: {UPDATED}</p>
<p>この規約は「{APP}」(以下「本アプリ」)の利用の条件を定めるものです。本アプリを利用した時点で、この規約に同意したものとみなします。</p>

<h3>1. 本アプリについて</h3>
<p>本アプリは、日本商工会議所が主催する簿記検定試験(2級)の学習を助けるために個人が開発したアプリです。日本商工会議所・各地商工会議所その他の団体とは、提携・協力・監修の関係はありません。</p>

<h3>2. 内容の正確さ</h3>
<p>問題・解説は、日本商工会議所が公表している出題区分表(2026年度・2027年度)にもとづいて、正確になるよう努めて作っています。ただし、完全・正確・最新であることを保証するものではありません。試験の実施要項や最新の情報は、商工会議所の検定試験サイトでご確認ください。</p>

<h3>3. 合格の保証について</h3>
<p>合格予測と模擬試験の判定は、試験の合格基準(100点満点で70点以上)に当てはめた学習の目安で、合格を保証するものではありません。</p>

<h3>4. App 内課金</h3>
<p>「全機能の解放」は買い切りの App 内課金です。料金は App Store に表示される金額で、決済は Apple が行います。返金は Apple の手続きにしたがいます。機種変更や再インストールのときは、設定の「購入を復元」で購入の状態を戻せます。</p>

<h3>5. 禁止事項</h3>
<ul>
  <li>本アプリの問題・解説・画像などを無断で複製・転載・再配布・販売すること</li>
  <li>本アプリを改変したり、リバースエンジニアリングしたりすること</li>
  <li>法令や公序良俗に反すること</li>
</ul>

<h3>6. 免責</h3>
<p>開発者は、本アプリの利用によって利用者に生じた損害について、開発者の故意または重大な過失による場合を除き、責任を負いません。iCloud で記録をそろえていない場合、端末の故障やアプリの削除などで失われた学習の記録は、元に戻せません。</p>

<h3>7. 本アプリの変更・提供の終了</h3>
<p>開発者は、事前に知らせることなく、本アプリの内容を変えたり、提供を終えたりすることがあります。</p>

<h3>8. 規約の変更と準拠法</h3>
<p>この規約は必要に応じて変更することがあり、変更後の規約はこのページに載せた時から効力を持ちます。この規約は日本法に準拠します。</p>

<h3>9. お問い合わせ</h3>
<p class="contact"><a href="mailto:{MAIL}">{MAIL}</a></p>
"""

README = f"""# nikyutrainer

iOS アプリ「{APP}」のサポート・プライバシーポリシー・利用規約のページです。GitHub Pages(`main` ブランチの `/docs`)で公開します。

- サポート: https://taaaaho.github.io/nikyutrainer/
- プライバシーポリシー: https://taaaaho.github.io/nikyutrainer/privacy.html
- 利用規約: https://taaaaho.github.io/nikyutrainer/terms.html

文言は `scripts/build_pages.py` で管理しています。編集したら `python3 scripts/build_pages.py` を実行してください。App Store に公開されたら `APP_STORE_URL` を入れて再実行します。
"""

if __name__ == "__main__":
    DOCS.mkdir(exist_ok=True)
    page("index.html", "サポート", SUPPORT, f"日商簿記2級の学習アプリ「{APP}」のサポートページです。お問い合わせ先とよくあるご質問。")
    page("privacy.html", "プライバシーポリシー", PRIVACY, f"「{APP}」のプライバシーポリシーです。")
    page("terms.html", "利用規約", TERMS, f"「{APP}」の利用規約です。")
    (DOCS.parent / "README.md").write_text(README, encoding="utf-8")
    print("generated:", ", ".join(p.name for p in sorted(DOCS.glob("*.html"))))
