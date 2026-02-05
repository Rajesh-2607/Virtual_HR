"""
Speech services for text-to-speech and speech recognition.
This module provides browser-compatible endpoints for speech processing.
"""
import base64
from typing import Optional


class SpeechService:
    """
    Speech service that interfaces with browser's Web Speech API.
    The actual speech synthesis and recognition happens on the client side.
    This service provides configuration and text processing support.
    """
    
    def __init__(self):
        self.default_rate = 150
        self.default_pitch = 1.0
        self.default_volume = 1.0
    
    def prepare_text_for_speech(self, text: str) -> dict:
        """
        Prepare text for browser text-to-speech.
        Returns configuration for the Web Speech API.
        """
        # Clean text for better speech synthesis
        cleaned_text = self._clean_text_for_speech(text)
        
        return {
            "text": cleaned_text,
            "rate": self.default_rate,
            "pitch": self.default_pitch,
            "volume": self.default_volume,
            "lang": "en-US"
        }
    
    def _clean_text_for_speech(self, text: str) -> str:
        """Clean text for better speech synthesis."""
        # Remove markdown formatting
        text = text.replace("**", "")
        text = text.replace("*", "")
        text = text.replace("#", "")
        text = text.replace("_", " ")
        
        # Handle abbreviations
        abbreviations = {
            "HR": "H R",
            "AI": "A I",
            "NLP": "N L P",
            "API": "A P I",
            "CV": "C V",
            "STAR": "star"
        }
        
        for abbr, expanded in abbreviations.items():
            text = text.replace(abbr, expanded)
        
        return text.strip()
    
    def get_speech_config(self) -> dict:
        """Get default speech configuration."""
        return {
            "rate": self.default_rate,
            "pitch": self.default_pitch,
            "volume": self.default_volume,
            "lang": "en-US",
            "supported_languages": ["en-US", "en-GB", "en-AU"]
        }


# Global speech service instance
speech_service = SpeechService()
