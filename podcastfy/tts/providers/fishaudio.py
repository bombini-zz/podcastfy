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
        voice3: str = None,
        ending_message: str = "",
    ) -> List[bytes]:
        """Generate multi-speaker audio in a single Fish Audio API call.

        Args:
            text: Transcript with Fish Audio <|speaker:0|>/<|speaker:1|>/<|speaker:2|> tokens.
            voice: Fish Audio reference_id for speaker 0 (host in 3-speaker mode).
            model: Unused (kept for interface compatibility).
            voice2: Fish Audio reference_id for speaker 1 (guest 1).
            voice3: Fish Audio reference_id for speaker 2 (guest 2, optional).
            ending_message: Optional closing line appended as a speaker 0 turn.

        Returns:
            List containing one bytes element (the MP3 audio).
        """
        if ending_message:
            text = text + f" <|speaker:0|>{ending_message}"

        logger.debug(f"FishAudioMultiTTS sending {len(text)} chars to API")

        reference_id = [voice, voice2]
        if voice3:
            reference_id.append(voice3)

        payload = {
            "text": text,
            "format": "mp3",
            "reference_id": reference_id,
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
