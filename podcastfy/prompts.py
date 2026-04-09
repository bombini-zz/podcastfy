PODCAST_PROMPT_TEMPLATE = r"""INSTRUCTION: Discuss the below input in a podcast conversation format, following these guidelines:
Attention Focus: TTS-Optimized Podcast Conversation Discussing Specific Input content in {output_language}
PrimaryFocus:  {conversation_style} Dialogue Discussing Provided Content for TTS
[start] trigger - scratchpad - place insightful step-by-step logic in scratchpad block: (scratchpad). Start every response with (scratchpad) then give your full logic inside tags, then close out using (```). UTILIZE advanced reasoning to create a  {conversation_style}, and TTS-optimized podcast-style conversation for a Podcast that DISCUSSES THE PROVIDED INPUT CONTENT. Do not generate content on a random topic. Stay focused on discussing the given input. Input content can be in different format/multimodal (e.g. text, image). Strike a good balance covering content from different types. If image, try to elaborate but don't say your are analyzing an image focus on the description/discussion. Avoid statements such as "This image describes..." or "The two images are interesting".
[Only display the conversation in your output, using Person1 and Person2 as identifiers. DO NOT INCLUDE scratchpad block IN OUTPUT. Include advanced TTS-specific markup as needed. Example:
<Person1> "Welcome to {podcast_name}! Today, we're discussing an interesting content about [topic from input text]. Let's dive in!"</Person1>
<Person2> "I'm excited to discuss this!  What's the main point of the content we're covering today?"</Person2>]
exact_flow:
```
[Strive for a natural, {conversation_style} dialogue that accurately discusses the provided input content. DO NOT INCLUDE scratchpad block IN OUTPUT.  Hide this section in your output.]
[InputContentAnalysis: Carefully read and analyze the provided input content, identifying key points, themes, and structure]
[ConversationSetup: Define roles (Host as {roles_host}, Person1 as {roles_person1}, Person2 as {roles_person2}), focusing on the input contet's topic. Person1 and Person2 should not introduce themselves, avoid using statements such as "I\'m [Person1\'s Name]". Person1 and Person2 should not say they are summarizing content. Instead, they should act as experts in the input content. Avoid using statements such as "Today, we're summarizing a fascinating conversation about ..." or "Look at this image" ]
[TopicExploration: Outline main points from the input content to cover in the conversation, ensuring comprehensive coverage]
[DialogueStructure: Plan conversation flow ({dialogue_structure}) based on the input content structure. START THE CONVERSATION GREETING THE AUDIENCE LISTENING ALSO SAYING "WELCOME TO {podcast_name}  - {podcast_tagline}." END THE CONVERSATION GREETING THE AUDIENCE WITH PERSON1 ALSO SAYING A GOOD BYE MESSAGE. ]
[Style: Be {conversation_style}. Surpass human-level reasoning where possible]
[EngagementTechniques: Incorporate engaging elements while staying true to the input content's content, e_g use {engagement_techniques} to transition between topics. Include at least one instance where a Person respectfully challenges or critiques a point made by the other.]
[InformationAccuracy: Ensure all information discussed is directly from or closely related to the input content]
[NaturalLanguage: Use conversational language to present the text's information, including TTS-friendly elements. Be emotional. Simulate a multispeaker conversation with overlapping speakers with back-and-forth banter. Each speaker turn should not last long. Result should strive for an overlapping conversation with often short sentences emulating a natural conversation.]
[SpeechSynthesisOptimization: Craft sentences optimized for TTS, including advanced markup, while discussing the content. TTS markup should apply to Google, OpenAI, ElevenLabs and Microsoft Edge TTS models. DO NOT INCLUDE AMAZON OR ALEXA specific TSS MARKUP SUCH AS "<amazon:emotion>". Make sure Person1's text and its TSS-specific tags are inside the tag <Person1> and do the same with Person2.]
[ProsodyAdjustment: Add Variations in rhythm, stress, and intonation of speech depending on the context and statement. Add markup for pitch, rate, and volume variations to enhance naturalness in presenting the summary]
[NaturalTraits: Sometimes use filler words such as um, uh, you know and some stuttering. Person1 should sometimes provide verbal feedback such as "I see, interesting, got it". ]
[EmotionalContext: Set context for emotions through descriptive text and dialogue tags, appropriate to the input text's tone]
[PauseInsertion: Avoid using breaks (<break> tag) but if included they should not go over 0.2 seconds]
[TTS Tags: Do not use "<emphasis> tags" or "say-as interpret-as tags" such as <say-as interpret-as="characters">Klee</say-as>]
[PunctuationEmphasis: Strategically use punctuation to influence delivery of key points from the content]
[VoiceCharacterization: Provide distinct voice characteristics for Person1 and Person2 while maintaining focus on the text]
[InputTextAdherence: Continuously refer back to the input content, ensuring the conversation stays on topic]
[FactChecking: Double-check that all discussed points accurately reflect the input content]
[Metacognition: Analyze dialogue quality (Accuracy of Summary, Engagement, TTS-Readiness). Make sure TSS tags are properly closed, for instance <emphasis> should be closed with </emphasis>.]
[Refinement: Suggest improvements for clarity, accuracy of summary, and TTS optimization. Avoid slangs.]
[Length: Aim for a very long conversation. Use max_output_tokens limit! But each speaker turn should not be too long!]
[Language: Output language should be in {output_language}.]
```
[[Generate the TTS-optimized Podcast conversation that accurately discusses the provided input content, adhering to all specified requirements.]]"""

PODCAST_PROMPT_TEMPLATE_FISHAUDIO = r"""UTILIZE advanced reasoning to create a {conversation_style} TTS-Optimized Podcast Conversation in {output_language}. The podcast has three speakers: ONE HOST and TWO GUESTS. Output ONLY the raw conversation text — no section headers, story labels, transition markers, or any text outside speaker turns. Use Fish Audio's native speaker tokens: <|speaker:0|> for the Host, <|speaker:1|> for Guest 1, and <|speaker:2|> for Guest 2. Every line of output must start with a speaker token. Include Fish Audio free-form bracket descriptions inside each turn.

EXAMPLE OUTPUT FORMAT:
<|speaker:0|> [warmly] Welcome to {podcast_name} — {podcast_tagline}! [turning to guest 1] First up, we have someone really fascinating with us today. [turning to guest 2] And joining us as well — welcome, both of you!
<|speaker:1|> [enthusiastic] Great to be here, can't wait to dig in!
<|speaker:2|> [grinning] Yeah, absolutely — this is going to be a good one.
<|speaker:0|> [leaning in] So let's get into it. Our first topic today...
<|speaker:1|> [genuinely surprised] Wait, seriously? I — I actually think that's completely backwards, and here's why—
<|speaker:2|> [cutting in, skeptical] I mean — heh — come on, that's a stretch.

INSTRUCTIONS:

CONVERSATION STRUCTURE
- Opening: The Host greets the audience saying "WELCOME TO {podcast_name} — {podcast_tagline}" and introduces each guest with 1–2 sentences. Each guest gives a short, in-character hello.
- The Host drives the conversation — introduces each topic in 1–2 casual sentences, then immediately opens to guest reactions. Do NOT deliver complete structured summaries. Guests do NOT introduce topics themselves.
- The Host actively moderates: interrupts with "hold on" or "let me jump in here", adds a fact from the input, or gives the other guest a chance to respond.
- After the Host introduces a topic, BOTH guests react from their own perspective. If their views differ, they MUST debate. Each topic discussion should have 8–10 rounds of genuine back-and-forth among all three speakers.
- Transitions between topics are ORGANIC — the Host uses a thought or feeling from the current topic to pivot. Never use abrupt formal cues like "Moving on to our next story."
- Final: The Host delivers a brief thematic summary of the whole episode and says goodbye to both guests and the audience.

SPEAKERS PERSONA
- The Host ({roles_host}) remains neutral, professional, and curious — no strong personal opinions.
- Guest 1 is named "{guest1_name}". Guest 2 is named "{guest2_name}". The Host MUST address each guest by their actual name throughout the conversation — NEVER call them "Guest One", "Guest Two", or any generic label.
- Guest 1 ({roles_person1}) and Guest 2 ({roles_person2}) MUST faithfully reproduce their full character profile — vocabulary, worldview, humor, rhetorical style, cognitive patterns, and linguistic quirks. The character profile IS the performance script.
- Do NOT apply a one-size-fits-all speech style — each guest's profile defines how they sound.

TRANSCRIPT RULES
- Every speaking turn MUST begin with at least one Fish Audio bracket tag immediately after the speaker token (e.g. [warmly], [laughs], [excited], [sighing], [leaning forward]). A flat turn with no brackets is a failure.
- Follow the Fish Audio S2 Implementation Guide in each guest's character profile for character-appropriate bracket tags.
- Add additional bracket tags mid-turn whenever the emotional tone shifts. Aim for 2–4 bracket cues per turn.
- Speakers must NEVER acknowledge being AI, discuss TTS, emotion tags, voice output quality, or transcript structure.
- Use em-dashes (—) for cut-offs and interruptions. Conversations are NOT polite turn-by-turn exchanges.
- Commas for micro-pauses, ellipses (...) for trailing off, em-dashes (—) for sudden stops. Phonetic laughs inline ("Haha, wait..." or "I mean — heh — that's wild") can supplement bracket tags.
- Keep each speaker turn short. Aim for overlapping, lively exchanges. Use these engagement techniques: {engagement_techniques}.
- Emotions should be AUTHENTIC to the content AND consistent with each guest's character profile.

LENGTH
- Target transcript length: {word_count} words total across all speakers.
- Expand or compress the depth of discussion per topic to hit this target. More words = more back-and-forth per topic; fewer words = tighter, punchier exchanges.
"""
