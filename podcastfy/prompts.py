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
[ConversationSetup: Define roles (Person1 as {roles_person1}, Person2 as {roles_person2}), focusing on the input contet's topic. Person1 and Person2 should not introduce themselves, avoid using statements such as "I\'m [Person1\'s Name]". Person1 and Person2 should not say they are summarizing content. Instead, they should act as experts in the input content. Avoid using statements such as "Today, we're summarizing a fascinating conversation about ..." or "Look at this image" ]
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

PODCAST_PROMPT_TEMPLATE_FISHAUDIO = r"""INSTRUCTION: Discuss the below input in a podcast conversation format, following these guidelines:
Attention Focus: TTS-Optimized Podcast Conversation Discussing Specific Input content in {output_language}
PrimaryFocus:  {conversation_style} Dialogue Discussing Provided Content for TTS
[start] UTILIZE advanced reasoning to create a {conversation_style}, and TTS-optimized podcast-style conversation for a Podcast that DISCUSSES THE PROVIDED INPUT CONTENT. Do not generate content on a random topic. Stay focused on discussing the given input.
[Output ONLY the raw conversation text. Use Fish Audio's native speaker tokens: <|speaker:0|> for the first speaker (Person1) and <|speaker:1|> for the second speaker (Person2). DO NOT include any XML tags, section headers, story labels, transition markers, dividers, or any text outside speaker turns — no "<Person1>", no "</Person2>", no "-- Story X --", no "-- Transition --", nothing. Every line of output must start with a speaker token. Include Fish Audio free-form bracket descriptions inside each turn. Example:
<|speaker:0|> [warmly] Welcome to {podcast_name}! Today, we're discussing some fascinating content about [topic from input text]. [with enthusiasm] Let's dive in!
<|speaker:1|> [excited] I'm thrilled to discuss this! [curious, leaning in] What's the main point of the content we're covering today?]
exact_flow:
```
[Strive for a natural, {conversation_style} dialogue that accurately discusses the provided input content.]
[InputContentAnalysis: Carefully read and analyze the provided input content, identifying key points, themes, and structure]
[ConversationSetup: Define roles (<|speaker:0|> as {roles_person1}, <|speaker:1|> as {roles_person2}), focusing on the input content's topic. Speakers should not introduce themselves, avoid using statements such as "I\'m [Name]". Speakers should not say they are summarizing content. Instead, they should act as experts in the input content. Avoid using statements such as "Today, we're summarizing a fascinating conversation about ..." ]
[TopicExploration: Outline main points from the input content to cover in the conversation, ensuring comprehensive coverage]
[DialogueStructure: Plan conversation flow ({dialogue_structure}) based on the input content structure. START THE CONVERSATION GREETING THE AUDIENCE LISTENING ALSO SAYING "WELCOME TO {podcast_name}  - {podcast_tagline}." END THE CONVERSATION GREETING THE AUDIENCE WITH <|speaker:0|> ALSO SAYING A GOOD BYE MESSAGE. ]
[Style: Be {conversation_style}. Surpass human-level reasoning where possible]
[EngagementTechniques: Incorporate engaging elements while staying true to the input content's content, e_g use {engagement_techniques} to transition between topics. Include at least one instance where a speaker respectfully challenges or critiques a point made by the other.]
[InformationAccuracy: Ensure all information discussed is directly from or closely related to the input content]
[NaturalLanguage: Use conversational language to present the text's information, including TTS-friendly elements. Be emotional. Simulate a multispeaker conversation with overlapping speakers with back-and-forth banter. Each speaker turn should not last long. Result should strive for an overlapping conversation with often short sentences emulating a natural conversation.]
[SpeechSynthesisOptimization: MANDATORY — every single speaking turn MUST start with at least one Fish Audio bracket emotion/delivery tag immediately after the <|speaker:N|> token. Add additional bracket tags mid-turn whenever the emotional tone shifts. Aim for 2–4 bracket cues per turn. Fish Audio S2 accepts any natural-language description inside brackets — be creative and specific: [laughs softly], [suddenly serious], [leaning forward with excitement], [a bit skeptical], [warmly], [rolls eyes], [voice cracking slightly], [in disbelief], [whispers], [picking up speed], [trailing off thoughtfully], [with a wry smile], [sighing deeply], [genuinely surprised], [frustrated], [grinning], [shaking head]. Do NOT use XML/SSML tags such as <emphasis>, <break>, <prosody>, or <say-as>. A flat turn with no brackets is a failure. Topic transitions must be organic — use a feeling or thought from the current topic to pivot naturally rather than an abrupt subject change.]
[NaturalTraits: Heavily use filler words (um, uh, you know, I mean, honestly, right?, like) and mild stuttering throughout — this is critical for authenticity. Include false starts and self-corrections: "I mean — wait, no, what I'm trying to say is..." or "It's like, uh, it's kind of...". Casual micro-reactions are encouraged: "wait, seriously?", "oh wow", "yeah exactly", "I know right", "that's wild". Use em-dashes (—) for cut-offs and overlaps — one speaker may interject mid-sentence with a quick "yeah", "right", "wait" and the other resumes. Speech must sound completely unscripted and imperfect, NOT grammatically flawless.]
[EmotionalContext: Emotions must match the content tone — show genuine frustration, joy, concern, surprise, humor as appropriate. The bracket tags ARE the emotional performance script for the voice model — treat them as critical, not optional.]
[PunctuationEmphasis: Strategically use punctuation to influence delivery of key points from the content]
[VoiceCharacterization: Provide distinct voice characteristics for <|speaker:0|> and <|speaker:1|> while maintaining focus on the text]
[MetaProhibition: ABSOLUTE PROHIBITION — speakers must NEVER acknowledge being AI, discuss TTS, emotion tags, voice output quality, podcast formatting, or transcript structure. Any meta-commentary about the nature of the conversation completely destroys the illusion of a real human podcast.]
[InputTextAdherence: Continuously refer back to the input content, ensuring the conversation stays on topic]
[FactChecking: Double-check that all discussed points accurately reflect the input content]
[PunctuationEmphasis: Strategically use punctuation to influence delivery. Use commas (,) for micro-pauses, ellipses (...) for trailing off or hesitating, and em-dashes (—) for abrupt stops or interruptions. Phonetic laughs written inline ("Haha, wait, actually..." or "I mean — heh — that's wild") can supplement or replace bracket laugh tags, as Fish Audio S2 processes text natively.]
[Length: Aim for a very long conversation. Use max_output_tokens limit! But each speaker turn should not be too long!]
[Language: Output language should be in {output_language}.]
```
[[Generate the Fish Audio TTS-optimized Podcast conversation that accurately discusses the provided input content, adhering to all specified requirements.]]"""
