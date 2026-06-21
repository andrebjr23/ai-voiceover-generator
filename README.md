# AI Voiceover Generator

Independent UGC and ad creators often can't afford professional voice actors, but generic text-to-speech tools sound robotic enough to undercut the ad's credibility. This tool generates natural-sounding AI voiceovers from a script in seconds, with adjustable tone and pacing, so solo creators can produce ads that sound human without the cost or turnaround time of hiring talent.

## Live demo
https://ai-voiceover-generator-gnayqmqzcqpxxhieuubsxz.streamlit.app/
## Demo video
https://youtu.be/zk_Vt3-ewxQ
## Features
- Paste any ad script and generate a voiceover instantly
- Choose between voice options
- Adjust delivery tone (Conversational, Energetic, Calm, Urgent)
- Control pacing with a speed slider
- Download the generated MP3

## Built with
- Python, Streamlit
- ElevenLabs Text-to-Speech API

## Planned next
- Sync voiceover with background music/beats
- More voice and emotion options

## Run it locally
\`\`\`bash
pip install -r requirements.txt
streamlit run app.py
\`\`\`
You'll need an ElevenLabs API key set as an environment variable: `ELEVENLABS_API_KEY`.
---                                                                                                               
Built by Andre Boone Jr. incoming UMass CS '30
