"""Security and Robustness Hardening"""
import re
from typing import Optional


class InputSanitizer:
    """Sanitize and validate inputs"""
    
    MAX_LENGTH = 10000
    MAX_UNICODE_CODEPOINT = 0x10FFFF
    
    @staticmethod
    def sanitize_text(text: str) -> Optional[str]:
        """Sanitize input text"""
        if not text or not isinstance(text, str):
            return None
        
        text = text.strip()
        
        if len(text) == 0:
            return None
        
        if len(text) > InputSanitizer.MAX_LENGTH:
            text = text[:InputSanitizer.MAX_LENGTH]
        
        text = re.sub(r'[\x00-\x08\x0B-\x0C\x0E-\x1F\x7F]', '', text)
        
        return text
    
    @staticmethod
    def detect_prompt_injection(text: str) -> bool:
        """Detect potential prompt injection attempts"""
        injection_patterns = [
            r'ignore\s+previous\s+instructions',
            r'system\s*:',
            r'<\s*script',
            r'javascript\s*:',
            r'eval\s*\(',
        ]
        
        text_lower = text.lower()
        for pattern in injection_patterns:
            if re.search(pattern, text_lower):
                return True
        
        return False
    
    @staticmethod
    def validate_language_code(lang_code: str) -> bool:
        """Validate language code format"""
        if not lang_code or not isinstance(lang_code, str):
            return False
        
        if len(lang_code) < 2 or len(lang_code) > 10:
            return False
        
        if not re.match(r'^[a-z]{2,3}(-[A-Z]{2})?$', lang_code):
            return False
        
        return True


class RobustnessHandler:
    """Handle edge cases robustly"""
    
    @staticmethod
    def handle_long_sequence(text: str, max_length: int = 512) -> str:
        """Handle very long sequences by truncation"""
        words = text.split()
        if len(words) <= max_length:
            return text
        
        truncated = ' '.join(words[:max_length])
        return truncated + "..."
    
    @staticmethod
    def handle_unicode_edge_cases(text: str) -> str:
        """Handle problematic unicode characters"""
        try:
            text.encode('utf-8').decode('utf-8')
            return text
        except UnicodeError:
            return text.encode('utf-8', errors='ignore').decode('utf-8', errors='ignore')
    
    @staticmethod
    def handle_empty_translation(translation: str, fallback: str = "[Translation unavailable]") -> str:
        """Handle empty translation outputs"""
        if not translation or not translation.strip():
            return fallback
        return translation
