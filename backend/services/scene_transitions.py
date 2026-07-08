"""
CINEMATIC SCENE TRANSITIONS
============================
Professional transition effects between scenes for seamless storytelling.
Hollywood-grade transition library with automatic timing optimization.
"""

from typing import Dict, List, Optional, Tuple
from enum import Enum
from pydantic import BaseModel
import logging

logger = logging.getLogger(__name__)


class TransitionType(Enum):
    """Professional transition types"""
    # Standard transitions
    CUT = "cut"                    # Instant cut (0ms)
    FADE = "fade"                  # Fade to black/white
    DISSOLVE = "dissolve"          # Cross-dissolve (blend)
    WIPE = "wipe"                  # Directional wipe
    
    # Advanced transitions
    SLIDE = "slide"                # Slide left/right/up/down
    ZOOM = "zoom"                  # Zoom in/out transition
    IRIS = "iris"                  # Circular iris effect
    MORPH = "morph"                # Morphing transition
    
    # Cinematic transitions
    MATCH_CUT = "match_cut"        # Visual match between scenes
    WHIP_PAN = "whip_pan"          # Fast camera whip
    L_CUT = "l_cut"                # Audio leads video
    J_CUT = "j_cut"                # Audio lags video
    
    # Creative transitions
    LIGHT_FLASH = "light_flash"    # Light burst
    SWIRL = "swirl"                # Swirl effect
    GLITCH = "glitch"              # Digital glitch


class TransitionContext(Enum):
    """Scene context for smart transition selection"""
    TIME_JUMP = "time_jump"              # Days/weeks/years pass
    LOCATION_CHANGE = "location_change"  # Different location
    MOOD_SHIFT = "mood_shift"            # Dramatic mood change
    DREAM_SEQUENCE = "dream_sequence"    # Enter/exit dream
    ACTION_CONTINUOUS = "action_continuous"  # Action continues
    FLASHBACK = "flashback"              # Time reversal
    PARALLEL_ACTION = "parallel_action"  # Cut between simultaneous events


class TransitionConfig(BaseModel):
    """Configuration for a scene transition"""
    type: TransitionType
    duration: float = 0.5  # seconds
    context: Optional[TransitionContext] = None
    
    # Advanced options
    direction: Optional[str] = None  # For wipe/slide: "left", "right", "up", "down"
    ease: str = "ease-in-out"  # Timing function
    color: Optional[str] = None  # For fade: "black", "white"
    
    # Audio handling
    audio_overlap: float = 0.0  # Audio overlap in seconds
    audio_crossfade: bool = True


class TransitionRecommendation(BaseModel):
    """Recommended transition with explanation"""
    transition: TransitionConfig
    confidence: float  # 0.0 to 1.0
    reason: str


class CinematicTransitionEngine:
    """
    Intelligent transition recommendation engine
    Analyzes scene context and recommends Hollywood-grade transitions
    """
    
    def __init__(self):
        # Transition rules based on cinema theory
        self.transition_rules = {
            TransitionContext.TIME_JUMP: [
                (TransitionType.DISSOLVE, 1.0, 1.5, "Classic time passage indicator"),
                (TransitionType.FADE, 0.8, 1.0, "Strong time break"),
                (TransitionType.WIPE, 0.6, 0.8, "Vintage time passage effect")
            ],
            TransitionContext.LOCATION_CHANGE: [
                (TransitionType.CUT, 0.9, 0.0, "Clean location change"),
                (TransitionType.DISSOLVE, 0.7, 0.5, "Smooth location transition"),
                (TransitionType.SLIDE, 0.5, 0.6, "Geographic transition")
            ],
            TransitionContext.MOOD_SHIFT: [
                (TransitionType.FADE, 1.0, 1.2, "Dramatic mood break"),
                (TransitionType.LIGHT_FLASH, 0.6, 0.3, "Shocking revelation"),
                (TransitionType.DISSOLVE, 0.8, 0.8, "Gentle mood shift")
            ],
            TransitionContext.DREAM_SEQUENCE: [
                (TransitionType.DISSOLVE, 1.0, 1.0, "Dream-like quality"),
                (TransitionType.SWIRL, 0.8, 1.5, "Disorienting effect"),
                (TransitionType.MORPH, 0.6, 1.2, "Reality bending")
            ],
            TransitionContext.ACTION_CONTINUOUS: [
                (TransitionType.CUT, 1.0, 0.0, "Maintain action pace"),
                (TransitionType.MATCH_CUT, 0.7, 0.0, "Visual continuity"),
                (TransitionType.WHIP_PAN, 0.5, 0.2, "Dynamic action flow")
            ],
            TransitionContext.FLASHBACK: [
                (TransitionType.DISSOLVE, 1.0, 1.0, "Clear time reversal"),
                (TransitionType.FADE, 0.8, 1.5, "Strong temporal break"),
                (TransitionType.SWIRL, 0.5, 1.2, "Memory effect")
            ],
            TransitionContext.PARALLEL_ACTION: [
                (TransitionType.CUT, 1.0, 0.0, "Quick context switch"),
                (TransitionType.WIPE, 0.6, 0.4, "Side-by-side action"),
                (TransitionType.DISSOLVE, 0.4, 0.5, "Soft parallel cut")
            ]
        }
    
    def recommend_transition(
        self,
        scene1: Dict,
        scene2: Dict,
        context: Optional[TransitionContext] = None
    ) -> TransitionRecommendation:
        """
        Recommend best transition between two scenes
        
        Args:
            scene1: First scene metadata
            scene2: Second scene metadata
            context: Optional context override
        
        Returns:
            TransitionRecommendation with best transition and reason
        """
        # Auto-detect context if not provided
        if not context:
            context = self._detect_context(scene1, scene2)
        
        # Get transition rules for this context
        rules = self.transition_rules.get(context, [
            (TransitionType.CUT, 1.0, 0.0, "Default transition")
        ])
        
        # Select best transition (highest confidence)
        best_rule = rules[0]
        transition_type, confidence, duration, reason = best_rule
        
        # Create transition config
        transition = TransitionConfig(
            type=transition_type,
            duration=duration,
            context=context
        )
        
        # Add specific parameters based on transition type
        if transition_type == TransitionType.FADE:
            transition.color = "black"
        elif transition_type in [TransitionType.WIPE, TransitionType.SLIDE]:
            transition.direction = self._determine_direction(scene1, scene2)
        
        # Audio handling
        if context in [TransitionContext.ACTION_CONTINUOUS, TransitionContext.PARALLEL_ACTION]:
            transition.audio_overlap = 0.2  # Overlap audio for continuity
        elif context in [TransitionContext.TIME_JUMP, TransitionContext.FLASHBACK]:
            transition.audio_crossfade = True
        
        return TransitionRecommendation(
            transition=transition,
            confidence=confidence,
            reason=reason
        )
    
    def _detect_context(self, scene1: Dict, scene2: Dict) -> TransitionContext:
        """Auto-detect transition context from scene metadata"""
        # Location change detection
        if scene1.get('location') != scene2.get('location'):
            return TransitionContext.LOCATION_CHANGE
        
        # Time change detection
        time1 = scene1.get('timeOfDay', 'day')
        time2 = scene2.get('timeOfDay', 'day')
        if time1 != time2:
            return TransitionContext.TIME_JUMP
        
        # Mood change detection
        mood1 = scene1.get('mood', 'neutral')
        mood2 = scene2.get('mood', 'neutral')
        mood_shift_pairs = [
            ('happy', 'sad'), ('calm', 'intense'), ('light', 'dark')
        ]
        for m1, m2 in mood_shift_pairs:
            if (mood1 == m1 and mood2 == m2) or (mood1 == m2 and mood2 == m1):
                return TransitionContext.MOOD_SHIFT
        
        # Default: action continuous
        return TransitionContext.ACTION_CONTINUOUS
    
    def _determine_direction(self, scene1: Dict, scene2: Dict) -> str:
        """Determine wipe/slide direction based on scene relationship"""
        # If moving forward in time → right
        # If flashback → left
        # If location change → based on location type
        
        location1 = scene1.get('location', '').lower()
        location2 = scene2.get('location', '').lower()
        
        if 'outdoor' in location1 and 'indoor' in location2:
            return "left"  # Entering building
        elif 'indoor' in location1 and 'outdoor' in location2:
            return "right"  # Exiting building
        else:
            return "right"  # Default forward progression
    
    def generate_transition_timeline(
        self,
        scenes: List[Dict],
        film_duration: float
    ) -> List[Tuple[int, TransitionRecommendation]]:
        """
        Generate complete transition timeline for entire film
        
        Args:
            scenes: List of all scenes in order
            film_duration: Total film duration in seconds
        
        Returns:
            List of (scene_index, transition) tuples
        """
        timeline = []
        
        for i in range(len(scenes) - 1):
            scene1 = scenes[i]
            scene2 = scenes[i + 1]
            
            # Recommend transition
            recommendation = self.recommend_transition(scene1, scene2)
            timeline.append((i, recommendation))
            
            logger.info(
                f"[Transition {i}→{i+1}] {recommendation.transition.type.value} "
                f"({recommendation.confidence:.0%} confidence): {recommendation.reason}"
            )
        
        return timeline
    
    def validate_transition_timing(
        self,
        scenes: List[Dict],
        transitions: List[TransitionRecommendation]
    ) -> List[str]:
        """
        Validate transition timing across entire film
        
        Returns:
            List of timing issues/warnings
        """
        issues = []
        
        total_transition_time = sum(t.transition.duration for t in transitions)
        if total_transition_time > 30.0:  # More than 30s of transitions
            issues.append(
                f"⚠️ Total transition time ({total_transition_time:.1f}s) is excessive. "
                f"Consider using more cuts."
            )
        
        # Check for rapid transition changes (jarring to viewer)
        for i in range(len(transitions) - 1):
            t1 = transitions[i].transition
            t2 = transitions[i + 1].transition
            
            if t1.duration > 1.0 and t2.duration > 1.0:
                issues.append(
                    f"⚠️ Transitions {i} and {i+1} are both slow (>{1.0}s). "
                    f"May feel sluggish."
                )
        
        return issues
    
    def export_transition_config(
        self,
        transitions: List[TransitionRecommendation],
        format: str = "ffmpeg"
    ) -> Dict:
        """
        Export transitions in format suitable for video editing
        
        Args:
            transitions: List of transition recommendations
            format: Export format ("ffmpeg", "premiere", "davinci")
        
        Returns:
            Export configuration dict
        """
        if format == "ffmpeg":
            # Generate FFmpeg xfade filter configuration
            xfade_effects = {
                TransitionType.DISSOLVE: "fade",
                TransitionType.WIPE: "wipeleft",
                TransitionType.SLIDE: "slideleft",
                TransitionType.FADE: "fadeblack",
                TransitionType.ZOOM: "zoomin",
            }
            
            filters = []
            for i, rec in enumerate(transitions):
                t = rec.transition
                effect = xfade_effects.get(t.type, "fade")
                filters.append({
                    "transition_index": i,
                    "effect": effect,
                    "duration": t.duration,
                    "offset": 0.0  # Will be calculated based on scene timings
                })
            
            return {
                "format": "ffmpeg",
                "filters": filters
            }
        
        # Add more formats as needed
        return {}


# Global transition engine instance
_transition_engine: Optional[CinematicTransitionEngine] = None


def get_transition_engine() -> CinematicTransitionEngine:
    """Get or create global transition engine"""
    global _transition_engine
    if _transition_engine is None:
        _transition_engine = CinematicTransitionEngine()
    return _transition_engine
