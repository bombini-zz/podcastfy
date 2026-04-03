"""Fish Audio S2 multi-speaker TTS provider."""

import logging
import requests
from typing import List
from ..base import TTSProvider

logger = logging.getLogger(__name__)


class FishAudioMultiTTS(TTSProvider):
    """Fish Audio S2-Pro single-call multi-speaker TTS provider.

    Sends the full dialogue in one API request using Fish Audio's
    <|speaker:i|> inline tokens, with reference_id as an array.
    """

    API_URL = "https://api.fish.audio/v1/tts"

    def __init__(self, api_key: str, model: str = "fishaudiomulti"):
        self.api_key = api_key
        self.model = model

    def generate_audio(
        self,
        text: str,
        voice: str,
        model: str,
        voice2: str = None,
        ending_message: str = "",
    ) -> List[bytes]:
        """Generate multi-speaker audio in a single Fish Audio API call.

        Args:
            text: Transcript with Fish Audio <|speaker:0|>/<|speaker:1|> tokens.
            voice: Fish Audio reference_id for speaker 0.
            model: Unused (kept for interface compatibility).
            voice2: Fish Audio reference_id for speaker 1.
            ending_message: Optional closing line appended as a speaker 1 turn.

        Returns:
            List containing one bytes element (the MP3 audio).
        """
        if ending_message:
            text = text + f" <|speaker:1|>{ending_message}"

        logger.debug(f"FishAudioMultiTTS sending {len(text)} chars to API")

        payload = {
            "text": text,
            "format": "mp3",
            "reference_id": [voice, voice2],
        }
        response = requests.post(
            self.API_URL,
            headers={"Authorization": f"Bearer {self.api_key}"},
            json=payload,
            timeout=180.0,
        )
        response.raise_for_status()
        return [response.content]

    def get_supported_tags(self) -> List[str]:
        # Fish Audio uses [bracket] notation, not XML SSML.
        # Returning [] causes clean_tss_markup to strip unknown XML tags
        # while [bracket] tags pass through untouched (they are not XML).
        return []
