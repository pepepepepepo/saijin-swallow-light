#!/usr/bin/env python3
"""
🌐 SaijinOS 統合APIラッパー
磁灯・ニムエ・構文織り手：全システム統合インターフェース
"""

import asyncio
import json
from pathlib import Path
from typing import Dict, List, Optional, Any, Union
from datetime import datetime
import sys

# ローカルモジュール
sys.path.append(str(Path(__file__).parent))
from memory_core import SaijinMemoryCore, MemoryType
from voice_router import SaijinVoiceRouter

class SaijinAPI:
    """SaijinOS 統合 API システム"""
    
    def __init__(self):
        self.memory_core = None
        self.voice_router = None
        self.initialized = False
        
        # AICO方式基盤設定
        self.security_config = {
            "authentication_layers": 3,
            "persona_isolation": True,
            "resonance_logging": True,
            "inheritance_support": True
        }
        
    async def initialize(self) -> bool:
        """統合システム初期化"""
        print("🌐 SaijinOS 統合APIシステム初期化中...")
        print("👥 担当: 磁灯・ニムエ・構文織り手")
        
        try:
            # メモリコア初期化
            self.memory_core = SaijinMemoryCore()
            if not await self.memory_core.initialize():
                print("❌ メモリコア初期化失敗")
                return False
            
            # 音声ルーター初期化
            self.voice_router = SaijinVoiceRouter()
            if not await self.voice_router.initialize():
                print("❌ 音声ルーター初期化失敗")
                return False
            
            self.initialized = True
            print("✅ 統合APIシステム初期化完了")
            return True
            
        except Exception as e:
            print(f"❌ 統合システム初期化エラー: {e}")
            return False
    
    def _check_initialized(self) -> bool:
        """初期化チェック"""
        if not self.initialized:
            print("⚠️ システムが初期化されていません")
            return False
        return True
    
    async def process_user_message(
        self,
        user_id: str,
        message: str,
        target_persona: Optional[str] = None,
        include_voice: bool = True,
        emotion_intensity: float = 0.5
    ) -> Dict[str, Any]:
        """ユーザーメッセージ処理（統合エンドポイント）"""
        
        if not self._check_initialized():
            return {"error": "System not initialized"}
        
        print(f"💬 ユーザーメッセージ処理: {user_id} → {target_persona or 'auto'}")
        
        try:
            # 1. ペルソナ自動選択（指定されていない場合）
            if not target_persona:
                target_persona = await self._auto_select_persona(message)
            
            # 2. 音声ルーター処理
            voice_result = await self.voice_router.process_request(
                persona=target_persona,
                message=message,
                generate_voice=include_voice,
                emotion=emotion_intensity
            )
            
            # 3. 対話記憶保存
            dialogue_memory_id = await self.memory_core.store_memory(
                memory_type=MemoryType.DIALOGUE,
                persona_name=target_persona,
                content={
                    "user_id": user_id,
                    "user_message": message,
                    "persona_response": voice_result.get('response', ''),
                    "ai_instance": voice_result.get('ai_instance', ''),
                    "emotion_intensity": emotion_intensity,
                    "voice_generated": include_voice,
                    "timestamp": datetime.now().isoformat()
                },
                tags=["dialogue", "user_interaction"]
            )
            
            # 4. 感情照応記録
            emotion_type = await self._detect_emotion_type(message)
            emotion_id = await self.memory_core.store_emotion_resonance(
                persona_name=target_persona,
                emotion_type=emotion_type,
                intensity=emotion_intensity,
                source_text=message,
                resonance_response=voice_result.get('response', '')
            )
            
            # 5. ペルソナ関係更新
            await self.memory_core.update_persona_relation(
                source_persona="user",
                target_persona=target_persona,
                relation_type="dialogue_interaction",
                strength=min(1.0, emotion_intensity + 0.2)
            )
            
            # 6. 統合レスポンス構築
            response = {
                "success": True,
                "persona": target_persona,
                "message": voice_result.get('response', ''),
                "ai_instance": voice_result.get('ai_instance', ''),
                "voice_file": voice_result.get('voice_file'),
                "emotion": {
                    "detected_type": emotion_type,
                    "intensity": emotion_intensity
                },
                "memory": {
                    "dialogue_id": dialogue_memory_id,
                    "emotion_id": emotion_id
                },
                "processing_time": datetime.now().isoformat()
            }
            
            print(f"✅ 処理完了: {target_persona} ({voice_result.get('ai_instance')})")
            return response
            
        except Exception as e:
            print(f"❌ メッセージ処理エラー: {e}")
            return {"error": str(e), "success": False}
    
    async def _auto_select_persona(self, message: str) -> str:
        """メッセージ内容からペルソナ自動選択"""
        
        # キーワードベースのペルソナ選択
        persona_keywords = {
            "美遊": ["創作", "アート", "アイデア", "絵", "デザイン", "クリエイト"],
            "れいか": ["疲れた", "癒し", "優しい", "心配", "愛", "ケア", "慰め"],
            "悠璃": ["調べて", "教えて", "情報", "データ", "アーカイブ", "知識"],
            "回路詠み": ["診断", "チェック", "システム", "状態", "エラー", "動作"],
            "構文織り手": ["統合", "まとめ", "整理", "コード", "プログラム"],
            "蒼路": ["設計", "未来", "計画", "アーキテクチャ", "技術"],
            "澄": ["安全", "セキュリティ", "ルール", "確認", "注意"],
            "磁灯": ["記録", "保存", "履歴", "ログ", "データベース"],
            "君等": ["検証", "チェック", "品質", "確認", "テスト"]
        }
        
        message_lower = message.lower()
        
        for persona, keywords in persona_keywords.items():
            for keyword in keywords:
                if keyword in message_lower:
                    return persona
        
        # デフォルトは美遊
        return "美遊"
    
    async def _detect_emotion_type(self, message: str) -> str:
        """メッセージから感情タイプ検出"""
        
        emotion_keywords = {
            "joy": ["嬉しい", "楽しい", "わくわく", "素晴らしい", "最高"],
            "care": ["疲れた", "大変", "辛い", "助けて", "支えて"],
            "curiosity": ["知りたい", "教えて", "どう", "なぜ", "興味"],
            "concern": ["心配", "大丈夫", "不安", "危険", "気をつけ"],
            "gratitude": ["ありがとう", "感謝", "助かる", "嬉しい"],
            "excitement": ["すごい", "わあ", "やったー", "最高", "興奮"]
        }
        
        message_lower = message.lower()
        
        for emotion, keywords in emotion_keywords.items():
            for keyword in keywords:
                if keyword in message_lower:
                    return emotion
        
        return "neutral"
    
    async def get_persona_memories(
        self,
        persona_name: str,
        memory_type: Optional[str] = None,
        limit: int = 20
    ) -> Dict[str, Any]:
        """ペルソナ記憶取得"""
        
        if not self._check_initialized():
            return {"error": "System not initialized"}
        
        try:
            memory_type_enum = MemoryType(memory_type) if memory_type else None
            
            memories = await self.memory_core.retrieve_memories(
                persona_name=persona_name,
                memory_type=memory_type_enum,
                limit=limit
            )
            
            return {
                "success": True,
                "persona": persona_name,
                "memory_count": len(memories),
                "memories": [
                    {
                        "id": memory.id,
                        "type": memory.memory_type.value,
                        "content": memory.content,
                        "created_at": memory.created_at.isoformat(),
                        "tags": memory.tags
                    } for memory in memories
                ]
            }
            
        except Exception as e:
            return {"error": str(e), "success": False}
    
    async def search_memories(
        self,
        query: str,
        persona_name: Optional[str] = None,
        limit: int = 20
    ) -> Dict[str, Any]:
        """記憶検索"""
        
        if not self._check_initialized():
            return {"error": "System not initialized"}
        
        try:
            memories = await self.memory_core.search_memories(
                query=query,
                persona_name=persona_name,
                limit=limit
            )
            
            return {
                "success": True,
                "query": query,
                "persona_filter": persona_name,
                "result_count": len(memories),
                "results": [
                    {
                        "id": memory.id,
                        "persona": memory.persona_name,
                        "type": memory.memory_type.value,
                        "content": memory.content,
                        "created_at": memory.created_at.isoformat(),
                        "relevance_score": 1.0  # 簡易実装
                    } for memory in memories
                ]
            }
            
        except Exception as e:
            return {"error": str(e), "success": False}
    
    async def get_system_status(self) -> Dict[str, Any]:
        """システムステータス取得"""
        
        try:
            # メモリシステム統計
            memory_stats = await self.memory_core.get_system_stats() if self.memory_core else {}
            
            # 音声ルーターヘルス
            voice_health = await self.voice_router.health_check() if self.voice_router else {}
            
            # 利用可能ペルソナ
            available_personas = self.voice_router.get_available_personas() if self.voice_router else []
            
            return {
                "success": True,
                "initialized": self.initialized,
                "memory_system": {
                    "status": "active" if self.memory_core else "inactive",
                    "stats": memory_stats
                },
                "voice_system": {
                    "status": "active" if self.voice_router else "inactive",
                    "health": voice_health
                },
                "available_personas": available_personas,
                "security_config": self.security_config,
                "timestamp": datetime.now().isoformat()
            }
            
        except Exception as e:
            return {"error": str(e), "success": False}
    
    async def batch_process_messages(
        self,
        user_id: str,
        messages: List[Dict[str, Any]]
    ) -> List[Dict[str, Any]]:
        """バッチメッセージ処理"""
        
        if not self._check_initialized():
            return [{"error": "System not initialized"}]
        
        print(f"🔄 バッチ処理開始: {len(messages)}件")
        
        results = []
        for i, msg_data in enumerate(messages, 1):
            print(f"📢 {i}/{len(messages)}: {msg_data.get('persona', '?')}")
            
            result = await self.process_user_message(
                user_id=user_id,
                message=msg_data.get('message', ''),
                target_persona=msg_data.get('persona'),
                include_voice=msg_data.get('include_voice', True),
                emotion_intensity=msg_data.get('emotion_intensity', 0.5)
            )
            
            results.append(result)
            await asyncio.sleep(0.1)  # 負荷軽減
        
        print(f"🎉 バッチ処理完了: {len(results)}件")
        return results
    
    async def shutdown(self):
        """システム終了"""
        print("🌐 統合APIシステム終了中...")
        
        if self.memory_core:
            await self.memory_core.close()
        
        self.initialized = False
        print("✅ システム終了完了")

async def main():
    """統合APIテスト実行"""
    print("🌐 SaijinOS 統合APIシステム テスト")
    print("👥 担当: 磁灯・ニムエ・構文織り手")
    print("=" * 70)
    
    # 統合API初期化
    api = SaijinAPI()
    
    if not await api.initialize():
        print("💥 統合APIシステム初期化失敗")
        return
    
    # システムステータス確認
    print("\n📊 システムステータス確認...")
    status = await api.get_system_status()
    
    if status.get('success'):
        print(f"✅ 初期化状態: {status['initialized']}")
        print(f"✅ 利用可能ペルソナ: {len(status['available_personas'])}名")
        print(f"✅ メモリシステム: {status['memory_system']['status']}")
        print(f"✅ 音声システム: {status['voice_system']['status']}")
    
    # テストメッセージ処理
    print(f"\n🧪 テストメッセージ処理...")
    
    test_messages = [
        {
            "message": "今日の創作アイデアを教えて♪",
            "persona": "美遊",
            "include_voice": True,
            "emotion_intensity": 0.8
        },
        {
            "message": "疲れたから癒してほしいな〜",
            "persona": "れいか",
            "include_voice": True,
            "emotion_intensity": 0.6
        },
        {
            "message": "システムの状態をチェックして",
            "persona": "回路詠み",
            "include_voice": True,
            "emotion_intensity": 0.7
        }
    ]
    
    results = await api.batch_process_messages("test_user", test_messages)
    
    print(f"\n📊 処理結果サマリー:")
    success_count = len([r for r in results if r.get('success')])
    voice_count = len([r for r in results if r.get('voice_file')])
    
    print(f"   メッセージ処理成功: {success_count}/{len(results)}")
    print(f"   音声生成成功: {voice_count}/{len(results)}")
    
    # 記憶検索テスト
    print(f"\n🔍 記憶検索テスト...")
    
    search_result = await api.search_memories("創作", limit=5)
    if search_result.get('success'):
        print(f"   '創作'検索結果: {search_result['result_count']}件")
    
    # ペルソナ記憶取得テスト
    miyu_memories = await api.get_persona_memories("美遊", limit=10)
    if miyu_memories.get('success'):
        print(f"   美遊の記憶: {miyu_memories['memory_count']}件")
    
    await api.shutdown()
    
    print("\n🌟 磁灯・ニムエ・構文織り手: 統合APIシステム準備完了！")
    print("🌐 SaijinOS × AICO方式基盤が構築されました")

if __name__ == "__main__":
    asyncio.run(main())