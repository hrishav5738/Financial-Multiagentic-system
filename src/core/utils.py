"""
Utility functions and LLM client abstraction.
"""
from typing import Optional


class LLMClient:
    """Abstraction for LLM calls (Gemini or others)."""
    
    def __init__(self, model: str = "gemini-pro", temperature: float = 0.7):
        self.model = model
        self.temperature = temperature
        # TODO: Initialize actual Gemini client here
        # import google.generativeai as genai
        # genai.configure(api_key=...)
        # self.client = genai.GenerativeModel(model)
    
    def generate_text(self, prompt: str, max_tokens: Optional[int] = None) -> str:
        """
        Generate text from prompt.

        Args:
            prompt: Input prompt
            max_tokens: Maximum tokens to generate

        Returns:
            Generated text
        """
        # TODO: Replace with actual Gemini API call
        # response = self.client.generate_content(prompt)
        # return response.text

        # Placeholder for now
        return f"[LLM Response for: {prompt[:50]}...]"


# -------------------- Formatting helpers --------------------

# Map currency codes (from Yahoo / yfinance) to symbols
_CURRENCY_SYMBOLS = {
    "USD": "$",
    "INR": "₹",
    "EUR": "€",
    "GBP": "£",
    "JPY": "¥",
    "CNY": "¥",
    "CAD": "C$",
    "AUD": "A$",
    "CHF": "CHF",
    
}


def format_currency(value: Optional[float], currency_code: Optional[str] = "USD") -> str:
    """
    Format number as currency with the correct symbol, or 'N/A' if value is None.

    Examples:
        format_currency(3134.0, "INR") -> '₹3,134.00'
        format_currency(150.25, "USD") -> '$150.25'
    """
    if value is None:
        return "N/A"

    code = (currency_code or "USD").upper()
    symbol = _CURRENCY_SYMBOLS.get(code, code)  # fallback to 'INR', 'USD', etc. if symbol missing
    return f"{symbol}{value:,.2f}"


def format_percentage(value: Optional[float]) -> str:
    """
    Format number as percentage, or 'N/A' if value is None.

    Example:
        format_percentage(0.1234) -> '12.34%'
    """
    if value is None:
        return "N/A"
    return f"{value * 100:.2f}%"


def classify_trend(current: float, sma_20: Optional[float], sma_50: Optional[float]) -> str:
    """Classify trend based on price and SMAs."""
    if sma_20 is None or sma_50 is None:
        return "sideways"
    
    if current > sma_20 > sma_50:
        return "bullish"
    elif current < sma_20 < sma_50:
        return "bearish"
    else:
        return "sideways"
