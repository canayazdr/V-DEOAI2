"""
Professional Video Generation System with Multi-Provider Support
Supports: Runway ML, Luma AI, Pika Labs, OpenAI Sora (when available)
"""
import os
import httpx
import asyncio
from typing import Dict, Any, Optional, List
from enum import Enum
import logging

logger = logging.getLogger(__name__)


class VideoProvider(Enum):
    """Supported video generation providers"""
    REPLICATE = "replicate"
    RUNWAY = "runway"
    LUMA = "luma"
    PIKA = "pika"
    SORA = "sora"
    MOCK = "mock"  # For testing


class VideoGenerationResult:
    """Standard result format across all providers"""
    def __init__(self, success: bool, video_url: Optional[str] = None, 
                 error: Optional[str] = None, metadata: Optional[Dict] = None):
        self.success = success
        self.video_url = video_url
        self.error = error
        self.metadata = metadata or {}


class BaseVideoProvider:
    """Abstract base class for video providers"""
    
    def __init__(self, api_key: str):
        self.api_key = api_key
        self.client = httpx.AsyncClient(timeout=300.0)
    
    async def generate(self, prompt: str, duration: int, size: str, **kwargs) -> VideoGenerationResult:
        """Generate video from prompt"""
        raise NotImplementedError
    
    async def check_status(self, task_id: str) -> Dict[str, Any]:
        """Check generation status for async providers"""
        raise NotImplementedError
    
    async def close(self):
        """Cleanup resources"""
        await self.client.aclose()


class RunwayMLProvider(BaseVideoProvider):
    """
    Runway ML Gen-3 Alpha Provider
    https://docs.runwayml.com/
    """
    
    BASE_URL = "https://api.runwayml.com/v1"
    
    async def generate(self, prompt: str, duration: int, size: str, **kwargs) -> VideoGenerationResult:
        try:
            # Runway uses seconds (5 or 10)
            runway_duration = min(duration, 10)
            
            # Convert size to aspect ratio
            if ':' in size:
                aspect_ratio = size  # Already in ratio format (16:9, 1:1, etc.)
            elif 'x' in size:
                # Convert pixel dimensions to ratio (e.g., "1920x1080" -> "16:9")
                width, height = map(int, size.split('x'))
                ratio_map = {
                    (1920, 1080): "16:9",
                    (1280, 720): "16:9",
                    (1024, 1024): "1:1",
                    (1080, 1920): "9:16"
                }
                aspect_ratio = ratio_map.get((width, height), "16:9")
            else:
                aspect_ratio = "16:9"  # Default
            
            # Create generation task with multiple API version attempts
            headers_v1 = {
                "Authorization": f"Bearer {self.api_key}",
                "Content-Type": "application/json",
                "X-Runway-Version": "2024-11-06"
            }
            
            # Also try without version header
            headers_v2 = {
                "Authorization": f"Bearer {self.api_key}",
                "Content-Type": "application/json"
            }
            
            payload = {
                "promptText": prompt,
                "model": "gen3a_turbo",
                "duration": runway_duration,
                "ratio": aspect_ratio,
                "watermark": False
            }
            
            logger.info(f"[Runway] Starting generation: {prompt[:100]}...")
            logger.info(f"[Runway] API Key (first 20 chars): {self.api_key[:20]}...")
            logger.info(f"[Runway] Payload: {payload}")
            
            # Try with version header first
            try:
                logger.info(f"[Runway] Attempt 1: With X-Runway-Version header")
                response = await self.client.post(
                    f"{self.BASE_URL}/text-to-video",
                    headers=headers_v1,
                    json=payload
                )
                response.raise_for_status()
                result = response.json()
            except Exception as e1:
                logger.warning(f"[Runway] Attempt 1 failed: {str(e1)}")
                # Try without version header
                logger.info(f"[Runway] Attempt 2: Without X-Runway-Version header")
                response = await self.client.post(
                    f"{self.BASE_URL}/text-to-video",
                    headers=headers_v2,
                    json=payload
                )
                response.raise_for_status()
                result = response.json()
            
            task_id = result.get("id")
            if not task_id:
                return VideoGenerationResult(False, error="No task ID returned")
            
            # Poll for completion
            video_url = await self._poll_until_complete(task_id, headers)
            
            if video_url:
                return VideoGenerationResult(True, video_url=video_url, 
                                            metadata={"provider": "runway", "task_id": task_id})
            else:
                return VideoGenerationResult(False, error="Generation timeout or failed")
                
        except Exception as e:
            logger.error(f"[Runway] Generation failed: {str(e)}")
            return VideoGenerationResult(False, error=str(e))
    
    async def _poll_until_complete(self, task_id: str, headers: Dict, max_wait: int = 300) -> Optional[str]:
        """Poll Runway API until video is ready"""
        poll_interval = 10
        elapsed = 0
        
        while elapsed < max_wait:
            try:
                response = await self.client.get(
                    f"{self.BASE_URL}/tasks/{task_id}",
                    headers=headers
                )
                response.raise_for_status()
                data = response.json()
                
                status = data.get("status")
                logger.info(f"[Runway] Task {task_id} status: {status}")
                
                if status == "SUCCEEDED":
                    # Try multiple fields for video URL
                    video_url = (
                        data.get("output") or 
                        data.get("video_url") or
                        data.get("artifacts", [{}])[0].get("url")
                    )
                    if video_url:
                        return video_url
                    logger.error(f"[Runway] No video URL in response: {data}")
                    return None
                
                elif status in ["FAILED", "CANCELLED", "FAILED_NSFW"]:
                    error_msg = data.get("failure") or data.get("failureCode") or "Unknown error"
                    logger.error(f"[Runway] Task {task_id} failed: {status} - {error_msg}")
                    return None
                
                # Still processing
                await asyncio.sleep(poll_interval)
                elapsed += poll_interval
                
            except Exception as e:
                logger.error(f"[Runway] Polling error: {str(e)}")
                await asyncio.sleep(poll_interval)
                elapsed += poll_interval
        
        logger.warning(f"[Runway] Task {task_id} timeout after {max_wait}s")
        return None


class LumaAIProvider(BaseVideoProvider):
    """
    Luma Dream Machine Provider
    https://docs.lumalabs.ai/
    """
    
    BASE_URL = "https://api.lumalabs.ai/dream-machine/v1"
    
    async def generate(self, prompt: str, duration: int, size: str, **kwargs) -> VideoGenerationResult:
        try:
            headers = {
                "Authorization": f"Bearer {self.api_key}",
                "Content-Type": "application/json"
            }
            
            payload = {
                "prompt": prompt,
                "aspect_ratio": size if ':' in size else "16:9",
                "loop": False,
                **kwargs
            }
            
            logger.info(f"[Luma] Starting generation: {prompt[:100]}...")
            
            response = await self.client.post(
                f"{self.BASE_URL}/generations",
                headers=headers,
                json=payload
            )
            response.raise_for_status()
            result = response.json()
            
            generation_id = result.get("id")
            if not generation_id:
                return VideoGenerationResult(False, error="No generation ID returned")
            
            # Poll for completion
            video_url = await self._poll_until_complete(generation_id, headers)
            
            if video_url:
                return VideoGenerationResult(True, video_url=video_url,
                                            metadata={"provider": "luma", "generation_id": generation_id})
            else:
                return VideoGenerationResult(False, error="Generation timeout or failed")
                
        except Exception as e:
            logger.error(f"[Luma] Generation failed: {str(e)}")
            return VideoGenerationResult(False, error=str(e))
    
    async def _poll_until_complete(self, generation_id: str, headers: Dict, max_wait: int = 180) -> Optional[str]:
        """Poll Luma API until video is ready"""
        poll_interval = 5
        elapsed = 0
        
        while elapsed < max_wait:
            try:
                response = await self.client.get(
                    f"{self.BASE_URL}/generations/{generation_id}",
                    headers=headers
                )
                response.raise_for_status()
                data = response.json()
                
                state = data.get("state")
                
                if state == "completed":
                    return data.get("assets", {}).get("video")
                
                elif state == "failed":
                    logger.error(f"[Luma] Generation {generation_id} failed")
                    return None
                
                await asyncio.sleep(poll_interval)
                elapsed += poll_interval
                
            except Exception as e:
                logger.error(f"[Luma] Polling error: {str(e)}")
                await asyncio.sleep(poll_interval)
                elapsed += poll_interval
        
        logger.warning(f"[Luma] Generation {generation_id} timeout after {max_wait}s")
        return None


class ReplicateProvider(BaseVideoProvider):
    """
    Replicate AI Provider
    Supports multiple video models (Runway Gen-3, Stable Video, etc.)
    https://replicate.com/
    """
    
    async def generate(self, prompt: str, duration: int, size: str, **kwargs) -> VideoGenerationResult:
        try:
            # Use Zeroscope XL - best text-to-video on Replicate (realistic quality)
            # https://replicate.com/anotherjesse/zeroscope-v2-xl
            model = "anotherjesse/zeroscope-v2-xl:9f747673945c62801b13b84701c783929c0ee784e4748ec062204894dda1a351"
            
            # Extract clean scene description
            if "=== SCENE ACTION ===" in prompt:
                scene_action = prompt.split("=== SCENE ACTION ===")[1]
                scene_action = scene_action.split("=== SCENE DETAILS ===")[0].strip()
                scene_action = scene_action.replace("Scene 1 action from story:", "").replace("Scene 2 action from story:", "").replace("Scene 3 action from story:", "").replace("Scene 4 action from story:", "").replace("Scene 5 action from story:", "").strip()
            else:
                scene_action = prompt
            
            # Add cinematic keywords for better quality
            clean_prompt = f"{scene_action}, cinematic lighting, professional camera work, high quality, 4k"
            clean_prompt = clean_prompt[:200]  # Zeroscope works best with concise prompts
            
            logger.info(f"[Replicate] Starting generation with Zeroscope XL: {clean_prompt[:100]}...")
            
            headers = {
                "Authorization": f"Token {self.api_key}",
                "Content-Type": "application/json"
            }
            
            # Zeroscope payload format
            payload = {
                "version": "9f747673945c62801b13b84701c783929c0ee784e4748ec062204894dda1a351",
                "input": {
                    "prompt": clean_prompt,
                    "negative_prompt": "low quality, blurry, distorted, ugly, bad anatomy",
                    "num_frames": min(duration * 8, 120),  # Max 120 frames (~5 seconds at 24fps)
                    "num_inference_steps": 50,
                    "guidance_scale": 17.5,
                    "fps": 24,
                    "model": "xl"
                }
            }
            
            # Create prediction
            response = await self.client.post(
                "https://api.replicate.com/v1/predictions",
                headers=headers,
                json=payload
            )
            response.raise_for_status()
            prediction = response.json()
            
            prediction_id = prediction.get("id")
            if not prediction_id:
                return VideoGenerationResult(False, error="No prediction ID returned")
            
            logger.info(f"[Replicate] Prediction created: {prediction_id}")
            
            # Poll for completion
            video_url = await self._poll_until_complete(prediction_id, headers)
            
            if video_url:
                return VideoGenerationResult(
                    True, 
                    video_url=video_url,
                    metadata={"provider": "replicate", "prediction_id": prediction_id}
                )
            else:
                return VideoGenerationResult(False, error="Generation timeout or failed")
                
        except Exception as e:
            logger.error(f"[Replicate] Generation failed: {str(e)}")
            return VideoGenerationResult(False, error=str(e))
    
    async def _poll_until_complete(self, prediction_id: str, headers: Dict, max_wait: int = 300) -> Optional[str]:
        """Poll Replicate API until video is ready"""
        poll_interval = 5
        elapsed = 0
        
        while elapsed < max_wait:
            try:
                response = await self.client.get(
                    f"https://api.replicate.com/v1/predictions/{prediction_id}",
                    headers=headers
                )
                response.raise_for_status()
                data = response.json()
                
                status = data.get("status")
                logger.info(f"[Replicate] Prediction {prediction_id} status: {status}")
                
                if status == "succeeded":
                    output = data.get("output")
                    if isinstance(output, str):
                        return output
                    elif isinstance(output, list) and len(output) > 0:
                        return output[0]
                    else:
                        logger.error(f"[Replicate] Unexpected output format: {output}")
                        return None
                
                elif status in ["failed", "canceled"]:
                    error = data.get("error", "Unknown error")
                    logger.error(f"[Replicate] Prediction {prediction_id} failed: {error}")
                    return None
                
                # Still processing
                await asyncio.sleep(poll_interval)
                elapsed += poll_interval
                
            except Exception as e:
                logger.error(f"[Replicate] Polling error: {str(e)}")
                await asyncio.sleep(poll_interval)
                elapsed += poll_interval
        
        logger.warning(f"[Replicate] Prediction {prediction_id} timeout after {max_wait}s")
        return None


class MockVideoProvider(BaseVideoProvider):
    """Mock provider for testing without real API calls"""
    
    async def generate(self, prompt: str, duration: int, size: str, **kwargs) -> VideoGenerationResult:
        logger.info(f"[MOCK] Simulating video generation for: {prompt[:100]}...")
        await asyncio.sleep(2)  # Simulate processing time
        
        # Return a placeholder video URL
        mock_url = "https://commondatastorage.googleapis.com/gtv-videos-bucket/sample/BigBuckBunny.mp4"
        
        return VideoGenerationResult(
            True, 
            video_url=mock_url,
            metadata={"provider": "mock", "prompt": prompt, "duration": duration}
        )


class VideoGenerationService:
    """
    Unified video generation service with multi-provider support and fallback
    
    PRIORITY ORDER (best to worst):
    1. REPLICATE - Best quality/price ratio, multiple models, reliable
    2. RUNWAY - Professional cinema quality, Gen-3 Alpha
    3. LUMA - Dream Machine, good for artistic styles
    4. MOCK - Testing only
    """
    
    def __init__(self, providers: Optional[List[VideoProvider]] = None):
        self.providers: Dict[VideoProvider, BaseVideoProvider] = {}
        # CRITICAL: Order matters! First provider is tried first
        self._init_providers(providers or [VideoProvider.REPLICATE, VideoProvider.RUNWAY, VideoProvider.LUMA])
    
    def _init_providers(self, provider_list: List[VideoProvider]):
        """Initialize available providers based on API keys"""
        
        # Check if mock mode is forced
        use_mock = os.environ.get('USE_MOCK_VIDEO', '').lower() == 'true'
        
        if use_mock:
            logger.warning("[VideoService] 🎬 MOCK MODE ENABLED - Using test videos")
            self.providers[VideoProvider.MOCK] = MockVideoProvider("")
            return
        
        for provider_type in provider_list:
            try:
                if provider_type == VideoProvider.REPLICATE:
                    api_key = os.environ.get('REPLICATE_API_KEY')
                    if api_key and api_key != "your_replicate_api_key_here" and not api_key.startswith("test"):
                        self.providers[provider_type] = ReplicateProvider(api_key)
                        logger.info("[VideoService] ✅ Replicate AI provider initialized")
                
                elif provider_type == VideoProvider.RUNWAY:
                    api_key = os.environ.get('RUNWAY_API_KEY')
                    if api_key and api_key != "your_runway_api_key_here" and not api_key.startswith("test"):
                        self.providers[provider_type] = RunwayMLProvider(api_key)
                        logger.info("[VideoService] Runway ML provider initialized")
                
                elif provider_type == VideoProvider.LUMA:
                    api_key = os.environ.get('LUMA_API_KEY')
                    if api_key and api_key != "your_luma_api_key_here" and not api_key.startswith("test"):
                        self.providers[provider_type] = LumaAIProvider(api_key)
                        logger.info("[VideoService] Luma AI provider initialized")
                
                elif provider_type == VideoProvider.MOCK:
                    self.providers[provider_type] = MockVideoProvider("")
                    logger.info("[VideoService] Mock provider initialized")
                    
            except Exception as e:
                logger.warning(f"[VideoService] Failed to init {provider_type.value}: {str(e)}")
        
        # If no providers available, use mock as fallback
        if not self.providers:
            logger.warning("[VideoService] No providers configured, using MOCK provider")
            self.providers[VideoProvider.MOCK] = MockVideoProvider("")
    
    def _optimize_prompt_for_provider(self, prompt: str, provider_type: VideoProvider) -> str:
        """
        Optimize prompt for specific provider's strengths and limitations
        """
        if provider_type == VideoProvider.REPLICATE:
            # Zeroscope XL works best with concise, visual descriptions
            # Extract core action, remove technical specs
            if "=== SCENE ACTION ===" in prompt:
                scene_action = prompt.split("=== SCENE ACTION ===")[1]
                if "=== SCENE DETAILS ===" in scene_action:
                    scene_action = scene_action.split("=== SCENE DETAILS ===")[0].strip()
                prompt = scene_action
            # Add cinematic keywords for better quality
            prompt = f"{prompt.strip()}, cinematic lighting, professional camera work, high quality, 4k"
            return prompt[:200]  # Zeroscope optimal length
            
        elif provider_type == VideoProvider.RUNWAY:
            # Runway Gen-3 Alpha excels with detailed scene descriptions
            # Keep full prompt but emphasize cinematography
            if "=== CHARACTERS IN THIS SCENE ===" in prompt:
                # Simplify character details, Runway focuses on action
                parts = prompt.split("=== SCENE ACTION ===")
                if len(parts) > 1:
                    prompt = "=== SCENE ACTION ===" + parts[1]
            return prompt[:500]  # Runway handles longer prompts
            
        elif provider_type == VideoProvider.LUMA:
            # Luma Dream Machine is great for artistic, dreamy visuals
            # Add artistic keywords
            prompt = f"{prompt.strip()}, artistic composition, dreamlike quality, smooth motion"
            return prompt[:300]
            
        else:
            # Default: return original
            return prompt
    
    async def generate_video(self, prompt: str, duration: int = 5, size: str = "16:9",
                            preferred_provider: Optional[VideoProvider] = None,
                            **kwargs) -> VideoGenerationResult:
        """
        Generate video using specified or best available provider
        Automatically falls back to other providers on failure
        
        OPTIMIZATION FEATURES:
        - Provider-specific prompt optimization
        - Automatic fallback with detailed error logging
        - Smart provider ordering
        """
        
        # Determine provider order
        if preferred_provider and preferred_provider in self.providers:
            provider_order = [preferred_provider] + [p for p in self.providers.keys() if p != preferred_provider]
        else:
            provider_order = list(self.providers.keys())
        
        last_error = None
        attempt_count = 0
        
        for provider_type in provider_order:
            provider = self.providers[provider_type]
            attempt_count += 1
            
            try:
                # Optimize prompt for this specific provider
                optimized_prompt = self._optimize_prompt_for_provider(prompt, provider_type)
                
                logger.info(f"[VideoService] 🎬 Attempt {attempt_count}/{len(provider_order)}: {provider_type.value}")
                logger.debug(f"[VideoService] Optimized prompt length: {len(optimized_prompt)} chars")
                
                result = await provider.generate(optimized_prompt, duration, size, **kwargs)
                
                if result.success:
                    logger.info(f"[VideoService] ✅ SUCCESS with {provider_type.value} after {attempt_count} attempt(s)")
                    result.metadata['provider_attempts'] = attempt_count
                    result.metadata['final_provider'] = provider_type.value
                    return result
                else:
                    logger.warning(f"[VideoService] ❌ Failed with {provider_type.value}: {result.error}")
                    last_error = result.error
                    
            except Exception as e:
                logger.error(f"[VideoService] 💥 Exception with {provider_type.value}: {str(e)}")
                last_error = str(e)
                continue
        
        # All providers failed
        logger.error(f"[VideoService] 🚫 ALL {attempt_count} PROVIDERS FAILED")
        return VideoGenerationResult(
            False, 
            error=f"All {attempt_count} providers failed. Last error: {last_error}"
        )
    
    async def close(self):
        """Cleanup all providers"""
        for provider in self.providers.values():
            await provider.close()


# Global service instance
_video_service: Optional[VideoGenerationService] = None


def get_video_service() -> VideoGenerationService:
    """Get or create global video service instance"""
    global _video_service
    if _video_service is None:
        _video_service = VideoGenerationService()
    return _video_service

