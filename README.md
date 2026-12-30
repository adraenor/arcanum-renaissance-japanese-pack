# Arcanum Renaissance 日本語パック

英語版『Arcanum: Of Steamworks and Magick Obscura』で日本語の会話、日誌、書物、メニュー、アイテム説明、字幕を利用できます。音声は英語のままです。

## 導入方法

日本語表示に対応する次回の Arcanum Renaissance が必要です。2.8.0 以前のバージョンでは使用できません。

1. 英語版のゲームに [Arcanum Renaissance](https://arcanum-renaissance.org/) を導入します。
2. ランチャーで Unofficial Arcanum Patch 2.0.2 と Hotfixes 1.2.0 を導入します。
3. **Game language** で **日本語** を選び、ダウンロードします。導入後はオフラインでも言語を切り替えられます。
4. 字幕はゲームの「設定」→「視覚効果とメッセージ」→「字幕」で切り替えます。

元の日本語化パッチを重ねて導入する必要はありません。対象は Arcanum 本編です。追加のシナリオ、画像内の文字、配信される英語の更新情報などは翻訳対象外です。

## 作者・変更点・お問い合わせ

原作の日本語訳：higesho
日本語化パッチのサイト：https://higesho.github.io/arcanum-ja/
日本語化パッチのリポジトリ：https://github.com/higesho/arcanum-ja
利用許可と条件：https://github.com/higesho/arcanum-ja/issues/3#issuecomment-8216650727

higesho さんの許可を得て、日本語化パッチ v1.5 の訳文を UTF-8 に変換し、Arcanum Renaissance 用に一部の訳文を変更しました。UAP 2.0.2 と修正パッチに合わせて地名、会話、評判などを調整し、Renaissance 独自の画面、チュートリアル、住宅、アイテム説明、ムービーとエンディングの字幕を翻訳しました。

パックの制作・管理は adraenor（Arcanum Renaissance）が担当します。本パックは無料です。ゲーム本体、音声、元の dinput.dll は含みません。

日本語パックの誤訳や不具合は Arcanum Renaissance までご報告ください。
https://github.com/adraenor/arcanum-modern/issues

元の日本語化パッチのリポジトリには報告しないでください。

Original Japanese translation by higesho. With permission, Arcanum Renaissance
converted the v1.5 translation to UTF-8 and changed parts of the wording for
the patched English campaign. Renaissance contributors supplied the additional
interface, tutorial, housing, item descriptions and subtitles. This adaptation
is maintained by adraenor and distributed free of charge for Arcanum Renaissance.
Report translation or installation issues to Arcanum Renaissance at the link above.
The permission for this adaptation is not a blanket license for other projects.

Additional item descriptions based on SCARaw's work. See [the MIT notice](pack/notices/aid-mit.txt).
Arcanum and the original game remain the property of their respective owners.
The Japanese glyphs are part of Renaissance, licensed separately under SIL OFL 1.1.

## Build and verification

Run **python verify.py** and **python build.py** with Python 3.10 or later.
The ZIP and SHA-256 file are written to dist/. The source files in pack/
are sufficient to build the free pack. No game files or DLL are required.
