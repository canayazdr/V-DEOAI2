"""
CHARACTER DNA SYSTEM
====================
Ensures 100% character consistency across all scenes by creating detailed DNA profiles.
Like human DNA - unique, precise, and reproducible.
"""

from typing import Dict, List, Optional, Any
from pydantic import BaseModel
import hashlib
import json


class CharacterDNA(BaseModel):
    """Character DNA - The genetic code for perfect character consistency"""
    character_id: str
    name: str
    
    # Physical DNA
    physical_specs: Dict[str, Any] = {
        "height": "",
        "build": "",
        "face_shape": "",
        "eye_color": "",
        "hair_color": "",
        "hair_style": "",
        "skin_tone": "",
        "age_appearance": "",
        "distinctive_features": []
    }
    
    # Color DNA (Hex codes for perfect matching)
    color_palette: Dict[str, str] = {
        "primary": "#000000",      # Main clothing/skin color
        "secondary": "#000000",    # Accent color
        "tertiary": "#000000",     # Detail color
        "hair": "#000000",
        "eyes": "#000000",
        "skin": "#000000"
    }
    
    # Style DNA
    style_dna: Dict[str, str] = {
        "clothing_style": "",
        "accessories": "",
        "movement_style": "",
        "posture": "",
        "expression_default": ""
    }
    
    # Consistency Hash (Like DNA fingerprint)
    dna_hash: str = ""
    
    # Reference data for AI models
    reference_prompts: List[str] = []
    face_embedding: Optional[List[float]] = None
    
    def generate_dna_hash(self) -> str:
        """Generate unique DNA fingerprint for this character"""
        dna_string = json.dumps({
            "physical": self.physical_specs,
            "colors": self.color_palette,
            "style": self.style_dna
        }, sort_keys=True)
        return hashlib.sha256(dna_string.encode()).hexdigest()[:16]
    
    def to_prompt_template(self, compact: bool = False) -> str:
        """
        Convert DNA to AI-ready prompt template
        
        Args:
            compact: If True, returns concise version for providers with token limits (Replicate)
        """
        if compact:
            # COMPACT VERSION for Replicate/Zeroscope (short prompts work better)
            features = [
                self.physical_specs.get('height', 'medium height'),
                self.physical_specs.get('build', 'average build'),
                self.physical_specs.get('hair_color', 'dark hair'),
                self.physical_specs.get('hair_style', 'short hair'),
                self.style_dna.get('clothing_style', 'casual attire')
            ]
            distinctive = self.physical_specs.get('distinctive_features', [])
            if distinctive:
                features.extend(distinctive[:2])  # Max 2 distinctive features
            
            return f"{self.name}: {', '.join(filter(None, features))}"
        
        # FULL VERSION for Runway/Luma (detailed prompts work better)
        template = f"""
[CHARACTER DNA: {self.name}]
[DNA HASH: {self.dna_hash}]

=== CRITICAL PHYSICAL SPECIFICATIONS (MUST MATCH EXACTLY) ===
Height & Build: {self.physical_specs.get('height', 'medium height')}, {self.physical_specs.get('build', 'average build')}
Face: {self.physical_specs.get('face_shape', 'oval face')}, {self.physical_specs.get('eye_color', 'brown eyes')}, {self.physical_specs.get('skin_tone', 'medium skin tone')}
Hair: {self.physical_specs.get('hair_color', 'dark hair')}, {self.physical_specs.get('hair_style', 'short hair')}
Age: {self.physical_specs.get('age_appearance', '30s')}
Distinctive Features: {', '.join(self.physical_specs.get('distinctive_features', ['none']))}

=== COLOR PALETTE (DO NOT DEVIATE) ===
Primary Color: {self.color_palette.get('primary', '#808080')}
Secondary Color: {self.color_palette.get('secondary', '#404040')}
Hair Color: {self.color_palette.get('hair', '#000000')}
Eye Color: {self.color_palette.get('eyes', '#000000')}
Skin Tone: {self.color_palette.get('skin', '#FFE0BD')}

=== STYLE & MOVEMENT ===
Clothing: {self.style_dna.get('clothing_style', 'casual attire')}
Accessories: {self.style_dna.get('accessories', 'none')}
Movement: {self.style_dna.get('movement_style', 'natural movement')}
Posture: {self.style_dna.get('posture', 'upright posture')}
Default Expression: {self.style_dna.get('expression_default', 'neutral')}

*** THIS IS A RECURRING CHARACTER - DNA MUST MATCH EXACTLY IN EVERY SCENE ***
*** DNA HASH: {self.dna_hash} - USE THIS FOR VERIFICATION ***
"""
        return template.strip()
    
    def validate_consistency(self, other_dna: 'CharacterDNA') -> bool:
        """Validate if another DNA profile matches this one (for consistency check)"""
        return self.dna_hash == other_dna.dna_hash


class CharacterDNAManager:
    """Manages all character DNA profiles for the film"""
    
    def __init__(self):
        self.characters: Dict[str, CharacterDNA] = {}
    
    def create_character_dna(
        self,
        character_id: str,
        name: str,
        physical_specs: Dict[str, Any],
        color_palette: Dict[str, str],
        style_dna: Dict[str, str]
    ) -> CharacterDNA:
        """Create a new character DNA profile"""
        dna = CharacterDNA(
            character_id=character_id,
            name=name,
            physical_specs=physical_specs,
            color_palette=color_palette,
            style_dna=style_dna
        )
        dna.dna_hash = dna.generate_dna_hash()
        self.characters[character_id] = dna
        return dna
    
    def get_character_dna(self, character_id: str) -> Optional[CharacterDNA]:
        """Retrieve character DNA by ID"""
        return self.characters.get(character_id)
    
    def build_scene_prompt_with_dna(
        self,
        scene: Dict[str, Any],
        character_ids: List[str],
        visual_style: Optional[Dict[str, Any]] = None,
        provider_type: Optional[str] = None
    ) -> str:
        """
        Build a scene prompt with character DNA for perfect consistency
        
        Args:
            scene: Scene details
            character_ids: List of character IDs in this scene
            visual_style: Film visual style consistency
            provider_type: Video provider name ('replicate', 'runway', 'luma') for optimization
        """
        prompt_sections = []
        
        # Determine if we need compact character DNA (for Replicate)
        use_compact = (provider_type == 'replicate')
        
        # Add character DNA templates
        if character_ids:
            if use_compact:
                # Compact format for Replicate (short prompts work better)
                char_descriptions = []
                for char_id in character_ids:
                    dna = self.get_character_dna(char_id)
                    if dna:
                        char_descriptions.append(dna.to_prompt_template(compact=True))
                if char_descriptions:
                    prompt_sections.append(f"Characters: {', '.join(char_descriptions)}")
            else:
                # Full DNA templates for Runway/Luma (detailed prompts work better)
                prompt_sections.append("=== CHARACTERS IN THIS SCENE (DNA MATCH REQUIRED) ===\n")
                for char_id in character_ids:
                    dna = self.get_character_dna(char_id)
                    if dna:
                        prompt_sections.append(dna.to_prompt_template(compact=False))
                        prompt_sections.append("\n")
        
        # Add visual style consistency (skip for compact)
        if visual_style and not use_compact:
            style_desc = []
            if visual_style.get('colorPalette'):
                style_desc.append(f"Film Color Palette: {', '.join(visual_style['colorPalette'][:3])}")
            if visual_style.get('lighting'):
                style_desc.append(f"Lighting Style: {visual_style['lighting']}")
            if visual_style.get('cinematography'):
                style_desc.append(f"Cinematography: {visual_style['cinematography']}")
            
            if style_desc:
                prompt_sections.append("=== VISUAL STYLE CONSISTENCY ===")
                prompt_sections.extend(style_desc)
                prompt_sections.append("\n")
        
        # Add scene-specific details
        if not use_compact:
            prompt_sections.append("=== SCENE ACTION ===")
        prompt_sections.append(scene.get('action', 'Scene description'))
        
        if not use_compact:
            prompt_sections.append("\n")
            prompt_sections.append("=== SCENE DETAILS ===")
            prompt_sections.append(f"Location: {scene.get('location', 'interior')}")
            prompt_sections.append(f"Time of Day: {scene.get('timeOfDay', 'day')}")
            prompt_sections.append(f"Weather: {scene.get('weather', 'clear')}")
            prompt_sections.append(f"Mood: {scene.get('mood', 'neutral')}")
            prompt_sections.append(f"Camera: {scene.get('cameraAngle', 'medium shot')}")
            prompt_sections.append(f"Lighting: {scene.get('lighting', 'natural')}")
        else:
            # Compact scene details for Replicate
            details = [
                scene.get('location', 'interior'),
                scene.get('timeOfDay', 'day'),
                scene.get('mood', 'neutral'),
                scene.get('cameraAngle', 'medium shot')
            ]
            prompt_sections.append(f", {', '.join(filter(None, details))}")
        
        return "\n".join(prompt_sections)
    
    def verify_character_consistency(self, character_id: str, expected_dna_hash: str) -> bool:
        """Verify character DNA hasn't changed (for consistency validation)"""
        dna = self.get_character_dna(character_id)
        if not dna:
            return False
        return dna.dna_hash == expected_dna_hash
    
    def extract_dna_from_film_plan(self, film_plan: Dict[str, Any]) -> None:
        """Extract and create DNA profiles from film plan characters"""
        characters = film_plan.get('characters', [])
        
        for char in characters:
            char_id = char.get('id', f"char_{char.get('name', 'unknown')}")
            name = char.get('name', 'Unknown')
            
            physical_specs = char.get('physicalSpecs', {})
            colors = physical_specs.get('colors', {})
            
            # Extract style DNA
            style_dna = {
                'clothing_style': physical_specs.get('clothing', ''),
                'accessories': physical_specs.get('uniqueFeatures', ''),
                'movement_style': char.get('movementStyle', ''),
                'posture': physical_specs.get('body', ''),
                'expression_default': 'neutral'
            }
            
            self.create_character_dna(
                character_id=char_id,
                name=name,
                physical_specs=physical_specs,
                color_palette=colors,
                style_dna=style_dna
            )
    
    def get_all_dna_hashes(self) -> Dict[str, str]:
        """Get all DNA hashes for verification"""
        return {char_id: dna.dna_hash for char_id, dna in self.characters.items()}


