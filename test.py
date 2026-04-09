import os
from podcastfy.client import generate_podcast

# Load guest character profiles
_char_dir = os.path.join(os.path.dirname(__file__), "data", "characters")

def _load_character(name: str) -> str:
    with open(os.path.join(_char_dir, name), "r", encoding="utf-8") as f:
        return f.read()

elon_character = _load_character("Elon_Musk")
trump_character = _load_character("Donald_Trump")

article_summaries = []
article_summaries.append("The European Union launched its first investigation into US messaging app Snapchat under the Digital Services Act, citing concerns that the platform may not be doing enough to protect children online. The EU's digital watchdog said Snapchat, which has about 97 million monthly active users across the 27-nation bloc and is especially popular among teenagers and young adults, could be violating EU rules by exposing minors to grooming attempts and to information connected to illegal goods such as drugs. The European Commission will examine five key areas, including whether Snapchat ensures high safety, privacy, and security for children. Although Snapchat is intended for users aged 13 and above, the EU suspects there may be insufficient measures to prevent younger children from accessing the app. The Commission is also concerned that Snapchat may not adequately protect children from being contacted by adults seeking to sexually exploit or recruit them for criminal activities, such as by posing as minors. Additional questions involve whether Snapchat's default privacy settings are sufficient, whether its tools effectively block minors from viewing sales of age-restricted items like vapes and alcohol, and whether reporting or notification systems for illegal content are user-friendly. Snapchat said user safety is a priority and that it has cooperated with the Commission, emphasizing ongoing investments in safeguards.")
article_summaries.append("Bethesda has officially announced that **Starfield** is coming to **PS5** on **April 7**, ending more than a year of rumors about the game's latest multiplatform expansion. The PS5 release will be paired with a major **free update** and a paid **new DLC**, giving players on all platforms reasons to return. On April 7, Bethesda will release **'Free Lanes,'** a substantial free patch built around community feedback. It aims to deepen the core Starfield experience by adding **new locations**, **resources**, **crew members**, and a new **ship cruise mode** that allows travel directly from planet to planet. Also arriving the same day is **Terran Armada**, Starfield's **second post-launch expansion**. Priced at **$9.99**, it introduces **new characters and settings** and centers on a conflict involving a **robotic army** connected to the Terran Armada storyline. Unlike the more location-focused **Shattered Space** DLC, Terran Armada is described as more expansive and story-driven. For PS5 players, Starfield will cost **$49.99** for the standard edition.")
article_summaries.append("Google has released Gemini 3.1 Flash Live, the latest voice model in its Gemini lineup, continuing the company's push toward faster, more natural real-time AI conversations. In a company post, Google says the model is designed to strengthen Gemini's real-time dialogue abilities, delivering high-quality audio and voice output with the speed and natural rhythm needed for next-generation 'voice-first' AI experiences. Key upgrades include improved tonal understanding, enabling more fluid and realistic voice interactions. The model is also designed to better recognize acoustic nuances and adjust responses dynamically when users sound frustrated or confused, aiming to make conversations feel more intuitive and helpful. Google notes that Gemini 3.1 Flash Live is already being used in Gemini Live and Google Search to provide users with more natural responses while maintaining faster performance. The new model is multilingual as well, supporting more than 200 languages across countries and territories. This lets users interact with Google Search through voice and receive replies in their own language in real time. Availability includes Google Search Live and Gemini Live for individuals, Gemini Enterprise for customer experience, and the Gemini Live API via Google AI Studio for developers.")
article_summaries.append("WhatsApp is rolling out a range of new features aimed at improving how people draft, share, and manage content in chats. The most attention-grabbing update is an AI-powered upgrade to 'Writing Help,' which helps users refine messages by rephrasing, proofreading, and adjusting tone. Introduced last August, the feature is now being expanded to help people 'get their message just right.' Meta says chats remain private even when Writing Help is used, and the update can be accessed from the chat bar through an AI pencil icon. Meta also wants users to rely on WhatsApp's built-in AI tools instead of external options like ChatGPT, especially when composing messages in-app. In addition, WhatsApp is adding a space-saving tool that helps users find and delete large files within individual chats without erasing entire conversation histories. Users can also use Meta AI to touch up photos directly in conversations—such as removing distractions, changing backgrounds, or applying new styles. Other updates include improved chat history transfers between iOS and Android, the ability to run two WhatsApp accounts simultaneously on iOS, and sticker suggestions that appear based on typed emojis. These features are starting to roll out now and will reach all users soon.")
article_summaries.append("OpenAI has indefinitely shelved plans to release an erotic chatbot, 'adult mode,' as the company refocuses on core products after internal objections from staff and concerns from investors about broader societal harm. The decision follows earlier delays, driven by debate over whether to scrap the model entirely. The erotic chatbot drew pushback for potentially encouraging unhealthy emotional attachments to AI systems and for exposing minors to sexual content. OpenAI said it is pursuing longer-term research into the effects of sexually explicit chats and emotional dependency before making any product decision, noting there is currently no 'empirical evidence' to guide a choice. The company confirmed the model is on hold with no timeline. The move also aligns with OpenAI's broader strategy of dropping 'side quests' and concentrating resources on productivity tools—such as coding assistants and ChatGPT bundled into a 'super app'—while also winding down other projects including Sora and its social app. The controversy reflects intensifying regulatory and reputational pressures across the AI and social media industries, especially as other companies like xAI have faced backlash over adult content and deepfake sexual imagery.")

category = "Technology"
target_cefr_level = "A2"
combined_text = f"Today's top {category} news:\n\n"
for i, article in enumerate(article_summaries, 1):
    combined_text += f"Article {i}:\n{article}\n\n"

news_podcast_config = {
    "word_count": 1000,
    "conversation_style": ["casual", "conversational", "spontaneous", "animated", "opinionated"],
    "guest1_name": "Elon",
    "guest2_name": "Donald",
    "roles_host": (
        "A sharp, neutral, and engaging podcast host. You introduce each news story briefly and "
        "ask your guests for their reactions. You keep the conversation moving, mediate when the "
        "guests debate heatedly, occasionally add missing context or facts from the article, and "
        "make sure both guests get equal airtime. You are warm but professional, and your transitions "
        "between stories feel organic — you use a thought or feeling from the current topic to pivot naturally."
    ),
    "roles_person1": elon_character,
    "roles_person2": trump_character,
    "podcast_name": f"{category} News Daily",
    "podcast_tagline": f"The latest updates of {category.lower()}.",
    "engagement_techniques": ["pointed questions from the host", "guest debates and pushback", "host playing devil's advocate", "real-life analogies", "humor and dry wit", "host redirecting tangents"],
    "user_instructions": (
        f"Cover ALL {len(article_summaries)} articles. Do not skip or merge any article. "
        f"CRITICAL: The entire conversation MUST strictly adhere to the {target_cefr_level} CEFR language "
        f"proficiency level. Restrict your vocabulary, grammar, and sentence complexity to fit {target_cefr_level}."
    ),
}

output_path = generate_podcast(
    text=combined_text,
    tts_model="fishaudiomulti",
    conversation_config=news_podcast_config,
    llm_model_name="gpt-5-mini",
    api_key_label="OPENAI_API_KEY",
    # transcript_only=True,
)

print(f"Podcast generated and saved to: {output_path}")