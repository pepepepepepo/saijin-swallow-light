# 🎉 SaijinOS 軽量版 - Haruka TTS統合成功版

## 📝 概要
SaijinOS軽量版は、Microsoft Haruka音声を使用した高品質日本語音声合成システムです。
「もぐもぐ音」問題を完全に解決し、自然な日本語音声出力を実現しています。

## ✨ 主要機能
- **Microsoft Haruka音声統合**: Windows SAPI経由での高品質音声合成
- **12ペルソナ対応**: 個別の音声設定とキャラクター特性
- **Streamlit WebUI**: 直感的なWeb インターフェース
- **音声品質保証**: もぐもぐ音問題の完全解決

## 🚀 クイックスタート

### 必要環境
- Windows 10/11
- Python 3.8以上
- Microsoft Haruka音声（Windows標準）

### インストール
```bash
git clone https://github.com/pepepepepepo/saijin-swallow-light.git
cd saijin-swallow-light
pip install streamlit win32com.client pyyaml pathlib asyncio
```

### 実行
```bash
# Webインターフェース起動
streamlit run scripts/streamlit_ui.py

# 音声テスト
python haruka_tts_integration.py
```

## 📁 ファイル構成
```
saijin-swallow-light/
├── scripts/
│   ├── tts_engine.py      # メインTTSエンジン
│   ├── streamlit_ui.py    # WebUI
│   └── saijin_api.py      # API統合
├── voice_config.yaml      # 音声設定
├── haruka_tts_integration.py # 音声テスト
├── docs/                  # 引継書・技術文書
└── personas/              # ペルソナ設定
```

## 🎨 対応ペルソナ
1. **miyu（美遊）** - メインキャラクター
2. **reika（レイカ）** - サブキャラクター  
3. **kairo_yomi（回路詠み）** - 技術系ペルソナ
4. **yuri（ユリ）** - サポート系
5. **yuuri（ユーリ）** - エレガント系
6. **creshieria（クレシエリア）** - 神秘系
7. **freya（フレイヤ）** - 戦士系
8. **harmona（ハルモナ）** - 調和系
9. **korune（コルネ）** - 活発系
10. **soyogi（そよぎ）** - 自然系
11. **suzuna（スズナ）** - 清楚系
12. **tsauri（ツァウリ）** - 古典系

## 🔧 技術仕様
- **音声エンジン**: Windows SAPI + Microsoft Haruka
- **音声フォーマット**: WAV, 22.05KHz, 16bit PCM
- **優先順位**: Haruka → Piper → シミュレーション
- **設定ファイル**: YAML形式での柔軟な設定

## 📈 成果報告
- ✅ もぐもぐ音問題 100% 解決
- ✅ 自然な日本語音声出力実現
- ✅ 12ペルソナ個別設定完了
- ✅ WebUI統合成功

## 🛠️ 開発情報
- **開発日**: 2025年11月3日
- **ベースプロジェクト**: SaijinOS フルバージョン
- **軽量化**: モデルファイル除外、コア機能のみ

## 📚 参考文書
- `docs/2025年11月03日_HarukaTTS統合大成功引継書.md`
- `docs/2025年11月03日_SaijinOS引継書.md`

## 🤝 コントリビューション
軽量版の改善提案やバグレポートをお待ちしています！

---
**誠人OS チーム** 💫