import json
from typing import Dict, Optional
from src.config import settings


class StrategyGenerator:
    def __init__(self):
        self.openai_client = None

    def _generate_default_strategy(self) -> Dict:
        return {
            "strategy_type": "trend_following",
            "entry_signal": "Price crosses above 20-day moving average",
            "exit_signal": "Price crosses below 20-day moving average",
            "stop_loss": 2.0,
            "take_profit": 5.0,
            "timeframe": "1h",
            "confidence_score": 75.0
        }

    async def generate_strategy_from_video(self, video_analysis: Dict) -> Dict:
        strategy = self._generate_default_strategy()
        strategy["video_url"] = video_analysis.get("video_url", "")
        strategy["description"] = video_analysis.get("description", "Strategy generated from video analysis")
        if settings.openai_api_key:
            try:
                improved = await self._call_openai(
                    f"Create a trading strategy based on this video analysis: {json.dumps(video_analysis)}"
                )
                if improved:
                    strategy.update(improved)
            except Exception:
                pass
        return strategy

    async def improve_strategy(self, strategy_dict: Dict, feedback: str) -> Dict:
        if settings.openai_api_key:
            try:
                result = await self._call_openai(
                    f"Improve this trading strategy: {json.dumps(strategy_dict)}. Feedback: {feedback}"
                )
                if result:
                    return result
            except Exception:
                pass
        if "aggressive" in feedback.lower():
            strategy_dict["stop_loss"] = max(1.0, (strategy_dict.get("stop_loss") or 2.0) - 0.5)
            strategy_dict["take_profit"] = (strategy_dict.get("take_profit") or 5.0) + 2.0
        elif "conservative" in feedback.lower():
            strategy_dict["stop_loss"] = (strategy_dict.get("stop_loss") or 2.0) + 0.5
            strategy_dict["take_profit"] = max(1.0, (strategy_dict.get("take_profit") or 5.0) - 1.0)
        return strategy_dict

    async def _call_openai(self, prompt: str) -> Optional[Dict]:
        try:
            import openai
            client = openai.OpenAI(api_key=settings.openai_api_key)
            response = client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[{"role": "user", "content": prompt}],
                temperature=0.7
            )
            content = response.choices[0].message.content
            return json.loads(content) if content else None
        except Exception:
            return None


strategy_generator = StrategyGenerator()
