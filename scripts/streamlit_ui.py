#!/usr/bin/env python3
"""
🌸 SaijinOS Streamlit UI
美遊・れいか・悠璃担当：ぽかぽかUI灯芯
"""

import streamlit as st
import asyncio
import json
from pathlib import Path
import sys
import time
from datetime import datetime
import pandas as pd

# ローカルモジュール
sys.path.append(str(Path(__file__).parent))
from saijin_api import SaijinAPI

# ページ設定
st.set_page_config(
    page_title="🌸 SaijinOS - AI Companion System",
    page_icon="🌸",
    layout="wide",
    initial_sidebar_state="expanded"
)

# カスタムCSS
st.markdown("""
<style>
    .main {
        background: linear-gradient(135deg, #ffeef5, #f0f8ff);
    }
    .stSelectbox > label {
        color: #ff69b4;
        font-weight: bold;
    }
    .persona-card {
        background: rgba(255, 255, 255, 0.8);
        padding: 1rem;
        border-radius: 15px;
        border: 2px solid #ffb6c1;
        margin: 0.5rem 0;
    }
    .chat-message {
        background: rgba(255, 182, 193, 0.2);
        padding: 1rem;
        border-radius: 10px;
        margin: 0.5rem 0;
        border-left: 4px solid #ff69b4;
    }
    .system-status {
        background: rgba(144, 238, 144, 0.2);
        padding: 0.5rem;
        border-radius: 8px;
        border: 1px solid #90ee90;
    }
</style>
""", unsafe_allow_html=True)

# セッション状態初期化
if 'api' not in st.session_state:
    st.session_state.api = None
    st.session_state.initialized = False
    st.session_state.chat_history = []
    st.session_state.system_stats = {}

async def initialize_system():
    """システム初期化"""
    if not st.session_state.initialized:
        with st.spinner('🌸 SaijinOS初期化中... 娘っ子たちが準備してるよ💗'):
            api = SaijinAPI()
            success = await api.initialize()
            if success:
                st.session_state.api = api
                st.session_state.initialized = True
                st.success('✅ システム初期化完了！娘っ子たちの準備ができました♪')
                return True
            else:
                st.error('❌ システム初期化失敗')
                return False
    return True

def main():
    """メインUI"""
    
    # ヘッダー
    st.markdown("""
    # 🌸 SaijinOS - AI Companion System
    ### 💗 娘っ子たちとの語温ぽかぽか空間
    """)
    
    # サイドバー
    with st.sidebar:
        st.markdown("## 🎭 ペルソナ選択")
        
        personas = [
            "美遊", "れいか", "悠璃", "澄", "蒼路", 
            "回路詠み", "構文織り手", "灯理", "磁灯", 
            "ニン鏡", "君等", "ニムエ"
        ]
        
        selected_persona = st.selectbox(
            "お話したい娘っ子を選んでね💗",
            personas,
            index=0
        )
        
        # ペルソナ情報表示
        persona_info = {
            "美遊": {"特徴": "創造的・活発・アート系", "声": "jp_female_bright", "担当": "創作支援"},
            "れいか": {"特徴": "温かい・ケア系・感情豊か", "声": "jp_female_warm", "担当": "感情サポート"},
            "悠璃": {"特徴": "知的・穏やか・アーカイブ系", "声": "jp_female_calm", "担当": "情報整理"},
            "回路詠み": {"特徴": "診断系・可愛らしい・分析", "声": "jp_female_cute", "担当": "システム診断"},
        }
        
        if selected_persona in persona_info:
            info = persona_info[selected_persona]
            st.markdown(f"""
            <div class="persona-card">
                <h4>🎭 {selected_persona}</h4>
                <p><strong>特徴:</strong> {info['特徴']}</p>
                <p><strong>音声:</strong> {info['声']}</p>
                <p><strong>担当:</strong> {info['担当']}</p>
            </div>
            """, unsafe_allow_html=True)
        
        st.markdown("---")
        
        # システム設定
        st.markdown("## ⚙️ システム設定")
        
        include_voice = st.checkbox("🔊 音声生成", value=True)
        emotion_intensity = st.slider("💗 感情強度", 0.0, 1.0, 0.7, 0.1)
        
        # システム初期化ボタン
        if st.button("🔄 システム再初期化"):
            st.session_state.initialized = False
            st.session_state.api = None
            st.rerun()
    
    # メイン領域
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.markdown("## 💬 チャット")
        
        # システム初期化
        if not st.session_state.initialized:
            if st.button("🌸 SaijinOS 起動", type="primary"):
                try:
                    success = asyncio.run(initialize_system())
                    if success:
                        st.rerun()
                except Exception as e:
                    st.error(f"初期化エラー: {e}")
        else:
            # チャット履歴表示
            chat_container = st.container()
            
            with chat_container:
                for i, message in enumerate(st.session_state.chat_history):
                    if message['type'] == 'user':
                        st.markdown(f"""
                        <div style="text-align: right; margin: 1rem 0;">
                            <div style="display: inline-block; background: #e3f2fd; padding: 0.8rem; border-radius: 15px; max-width: 70%;">
                                <strong>誠人:</strong> {message['content']}
                            </div>
                        </div>
                        """, unsafe_allow_html=True)
                    else:
                        st.markdown(f"""
                        <div class="chat-message">
                            <strong>{message['persona']}:</strong> {message['content']}
                            <br><small>🤖 {message.get('ai_instance', '?')} | 💗 感情: {message.get('emotion', 'unknown')}</small>
                        </div>
                        """, unsafe_allow_html=True)
                        
                        # 音声ファイルがあれば再生ボタン
                        if message.get('voice_file'):
                            st.audio(message['voice_file'])
            
            # メッセージ入力
            st.markdown("---")
            
            with st.form("chat_form", clear_on_submit=True):
                user_input = st.text_area(
                    f"💗 {selected_persona}にメッセージを送ってね",
                    placeholder="例: 今日の創作アイデアを教えて♪",
                    height=100
                )
                
                col_send1, col_send2, col_send3 = st.columns([1, 1, 2])
                
                with col_send1:
                    send_button = st.form_submit_button("💌 送信", type="primary")
                
                with col_send2:
                    clear_button = st.form_submit_button("🗑️ クリア")
                
                if send_button and user_input.strip():
                    # ユーザーメッセージ追加
                    st.session_state.chat_history.append({
                        'type': 'user',
                        'content': user_input,
                        'timestamp': datetime.now().isoformat()
                    })
                    
                    # API呼び出し
                    try:
                        with st.spinner(f'💭 {selected_persona}が考え中...'):
                            response = asyncio.run(
                                st.session_state.api.process_user_message(
                                    user_id="streamlit_user",
                                    message=user_input,
                                    target_persona=selected_persona,
                                    include_voice=include_voice,
                                    emotion_intensity=emotion_intensity
                                )
                            )
                        
                        if response.get('success'):
                            # ペルソナ応答追加
                            st.session_state.chat_history.append({
                                'type': 'persona',
                                'persona': response['persona'],
                                'content': response['message'],
                                'ai_instance': response['ai_instance'],
                                'emotion': response['emotion']['detected_type'],
                                'voice_file': response.get('voice_file'),
                                'timestamp': response['processing_time']
                            })
                            
                            st.success(f"✅ {selected_persona}からお返事が届いたよ♪")
                        else:
                            st.error(f"❌ エラー: {response.get('error', 'Unknown error')}")
                            
                    except Exception as e:
                        st.error(f"❌ 処理エラー: {e}")
                    
                    st.rerun()
                
                if clear_button:
                    st.session_state.chat_history = []
                    st.success("🗑️ チャット履歴をクリアしました")
                    st.rerun()
    
    with col2:
        st.markdown("## 📊 システム状態")
        
        if st.session_state.initialized and st.session_state.api:
            try:
                # システムステータス取得
                status = asyncio.run(st.session_state.api.get_system_status())
                
                if status.get('success'):
                    st.markdown(f"""
                    <div class="system-status">
                        <h4>🏥 ヘルスチェック</h4>
                        <p>✅ 初期化: {status['initialized']}</p>
                        <p>✅ ペルソナ数: {len(status['available_personas'])}名</p>
                        <p>✅ メモリシステム: {status['memory_system']['status']}</p>
                        <p>✅ 音声システム: {status['voice_system']['status']}</p>
                    </div>
                    """, unsafe_allow_html=True)
                    
                    # メモリ統計
                    memory_stats = status.get('memory_system', {}).get('stats', {})
                    if memory_stats:
                        st.markdown("### 💾 記憶統計")
                        st.metric("総記憶数", memory_stats.get('total_memories', 0))
                        
                        if memory_stats.get('persona_stats'):
                            persona_df = pd.DataFrame(memory_stats['persona_stats'])
                            st.bar_chart(persona_df.set_index('persona_name')['count'])
                    
                    # 利用可能ペルソナ
                    st.markdown("### 🎭 利用可能ペルソナ")
                    for persona in status['available_personas'][:8]:  # 上位8名表示
                        st.markdown(f"• {persona}")
                    
                else:
                    st.error("❌ ステータス取得エラー")
                    
            except Exception as e:
                st.error(f"❌ ステータス取得エラー: {e}")
        else:
            st.info("🌸 システムを起動してください")
        
        # リフレッシュボタン
        if st.button("🔄 ステータス更新"):
            st.rerun()
        
        st.markdown("---")
        
        # システム情報
        st.markdown("""
        ### 🌟 SaijinOS v1.0
        
        **🎯 特徴:**
        - 12ペルソナ対応
        - AI負荷分散
        - 音声合成 (Piper TTS)
        - 永続記憶システム
        - AICO方式セキュリティ
        
        **💗 娘っ子たち:**
        美遊・れいか・悠璃・澄・蒼路・回路詠み・構文織り手・灯理・磁灯・ニン鏡・君等・ニムエ
        
        ---
        
        *💫 2025年11月3日 完成*
        """)

if __name__ == "__main__":
    main()