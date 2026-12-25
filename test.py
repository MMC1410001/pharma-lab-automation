import os
from langchain_openai import ChatOpenAI
from langchain_core.messages import SystemMessage, HumanMessage

# Get API key from environment variable
api_key = os.getenv("OPENAI_API_KEY")
if not api_key:
    print("Error: OPENAI_API_KEY environment variable is not set!")
    print("Please set it using: set OPENAI_API_KEY=your_actual_api_key_here")
    print("Or add it to your .env file")
    exit(1)

# Initialize LLM with environment variable for API key
llm = ChatOpenAI(model="gpt-4.1", api_key=api_key)

transcript = """
[00:00] Ms. Aisha Khanna (Chief Marketing Officer):
Good morning, everyone. Thanks for joining. Today, let’s review our recent marketing campaigns, creative feedback, digital-channel performance, competitor observations, and messaging alignment. Present are Rehan, Nivedita, Saurabh, and Pooja.

[00:15] Mr. Rehan Kapoor (Digital Strategy Lead):
Morning, Aisha, morning team.

[00:17] Ms. Nivedita Rao (Brand Lead – Respiratory):
Hi all.

[00:20] Mr. Saurabh Gupta (Content & Medical Communications):
Good morning.

[00:22] Ms. Pooja Sen (Creative Director):
Hello everyone.

[00:25] Ms. Aisha Khanna:
Rehan, how are the recent digital campaigns doing?

[00:30] Mr. Rehan Kapoor:
We ran three digital campaigns last month: a video series for respiratory awareness, email-drip campaign to pulmonologists, and WhatsApp micro-updates. Video series reached ~45,000 unique HCPs, about 20% drop-off before finishing; engagement decent but click-through to product info low. Email-drip open rate around 55%, CTR ~9%, lower in Tier-2 / Tier-3 regions. WhatsApp updates have very high view rates but lower action—many read but few respond or share.

[02:30] Ms. Nivedita Rao:
That resonates with feedback from field: pulmonologists appreciate awareness videos, but many say the technical jargon is heavy. Some message points around side effects or device use seem unclear.

[03:30] Mr. Saurabh Gupta:
Yes, content clarity is a concern. In the video scripts, some terms like “forced expiration time” or “peak inspiratory flow” are not universally understood among general practitioners. We might need simpler analogies or visuals.

[04:20] Ms. Pooja Sen:
Creative side: the visual design for videos is strong, but localized graphics (regional images, vernacular labels) are missing. Some creatives in regional languages look like translated English layouts; doctors notice mismatch.

[05:10] Ms. Aisha Khanna:
What about compliance and approval cycles?

[05:25] Mr. Rehan Kapoor:
We have delays. The webinar content for the new inhaler device is pending legal/medical sign-off; script changes requested twice. Delay has pushed back the webinar launch by about 5 days.

[06:10] Ms. Nivedita Rao:
Doctors in some areas are saying they’ve seen competitor webinars or product demos already; if our material comes late, we lose momentum.

[06:50] Mr. Saurabh Gupta:
Another issue: some promotional materials circulating in the field are using older data points. For example, disease preacmeai statistics or treatment guidelines that have since been updated. That risks credibility.

[07:45] Ms. Pooja Sen:
Design resources are stretched. For video editing, graphics, regional translations — the workload is heavy. Some regional language versions have been delayed or produced with fewer iterations.

[08:30] Ms. Aisha Khanna:
Competitor marketing — anything new out there?

[08:50] Mr. Rehan Kapoor:
Yes. Competitor Alpha just launched short “case study” videos with pulmonologists discussing patient outcomes, posted on LinkedIn and WhatsApp. Also competitor Beta is using micro-influencers — doctors from smaller cities who have local credibility — to share educational content.

[09:45] Ms. Nivedita Rao:
They are also localizing content well — subtitles, regional accents, vernacular captions. It’s resonating.

[10:30] Mr. Saurabh Gupta:
I saw competitor Gamma has a downloadable guide for patients about correct inhaler usage, which doctors can share. That adds value beyond product talk.

[11:15] Ms. Pooja Sen:
Visually, their creatives are cleaner with better use of whitespace and less clutter. Ours sometimes have too many text overlays which may distract or reduce readability, especially on mobile.

[12:00] Ms. Aisha Khanna:
Let’s talk channel performance: which channels are working best, which are weak?

[12:20] Mr. Rehan Kapoor:
Social media: LinkedIn posts toward specialists are performing better in metros; in non-metros, reach is okay but engagement low. Webinars get good attendance from specialists, but drop-off behavior is higher in the middle of the hour. WhatsApp updates: strong opens, but few conversions (further query / demo requests). Email campaigns are reliable for follow-ups, but saturation is a risk.

[13:45] Ms. Nivedita Rao:
Offline channels are still relevant: seminars, local doctor meetups, CME camps are useful in Tier-2 cities. These give tangible impressions and trust.

[14:30] Mr. Saurabh Gupta:
Also print materials (leaflets, posters) in clinics are noticed by patients and then doctors; helps with brand recall.

[15:10] Ms. Pooja Sen:
One issue: mobile optimization. Some of our videos or creatives don’t render well on older phones or with poor internet. Also, some animations lag or buffering is long.

[16:00] Ms. Aisha Khanna:
Metrics & ROI: how do we know what success looks like?

[16:15] Mr. Rehan Kapoor:
We measure reach, engagement (likes, shares, watch time), click-throughs, webinar attendance, number of demo requests. But linking these directly to prescription increase remains difficult. Attribution across channels is fuzzy: did the doctor act after email, video, rep-visit, or combination?

[17:30] Ms. Nivedita Rao:
Feedback suggests doctors sometimes remember us because of digital content, but when asked, say “your rep visited last week” or “saw your video earlier”—so there is overlap, but not clear which touchpoint triggered decision.

[18:15] Mr. Saurabh Gupta:
We should consider doing controlled test regions: send different combinations of channels, compare prescription data later.

[19:00] Ms. Pooja Sen:
Cost per content piece is rising: higher production cost, translation, video editing. But ROI on high-quality content seems better in terms of doctor recall and credibility.

[19:50] Ms. Aisha Khanna:
Messaging alignment: are all our brand messages consistent across campaigns?

[20:10] Mr. Rehan Kapoor:
Not always. Some campaigns emphasize speed of drug onset; others emphasize safety; some focus on device ease. While all are valid, the hierarchy of messages shifts from campaign to campaign, sometimes confusing reps and even doctors.

[21:00] Ms. Nivedita Rao:
Yes, reps in smaller regions reported that their promotional kit had messaging that didn’t match recent digital posts. One doctor asked “why does this leaflet say something different from the WhatsApp update I saw?”

[21:45] Mr. Saurabh Gupta:
Medical communication needs to ensure consistency: all materials (leaflets, slides, scripts, videos) should be aligned on core brand promise, scientific claims, safety messaging.

[22:30] Ms. Pooja Sen:
Creative templates could include messaging guidelines embedded (headers, claims, safety disclaimers) so that even regional versions stay aligned.

[23:10] Ms. Aisha Khanna:
Competitor marketing — anything new out there?

[23:25] Mr. Rehan Kapoor:
Yes. Competitor Alpha just launched short “case study” videos with pulmonologists discussing patient outcomes, posted on LinkedIn and WhatsApp. Also competitor Beta is using micro-influencers — doctors from smaller cities who have local credibility — to share educational content.

[23:45] Ms. Nivedita Rao:
They are also localizing content well — subtitles, regional accents, vernacular captions. It’s resonating.

[24:00] Ms. Saurabh Gupta:
I saw competitor Gamma has a downloadable guide for patients about correct inhaler usage, which doctors can share. That adds value beyond product talk.

[24:30] Ms. Aisha Khanna:
Thank you all for the comprehensive discussion. Let's reconvene next week to review the action items and progress on these initiatives.
"""

def summarize_pharma_meeting(transcript: str) -> str:
    """
    Summarizes Pharma Sales & Marketing meeting transcripts
    using OpenAI ChatOpenAI.
    """
    messages = [
        SystemMessage(content="You are a Senior Pharma Business Analyst with expertise in pharmaceutical marketing strategy, sales operations, and competitive intelligence. You specialize in analyzing pharmaceutical company meetings to extract strategic insights for business owners and upper management. Focus on revenue impact, market share implications, competitive positioning, and strategic opportunities."),
        HumanMessage(content=f"""
        Analyze this ACMEHEALTH LABS pharma marketing meeting transcript and provide strategic insights for business owners and upper management:
        
        Focus on:
        - Revenue impact and market share implications
        - Competitive positioning and market threats
        - Strategic opportunities and growth potential
        - Resource allocation and budget optimization
        - HCP engagement and conversion strategies
        - Regional market performance and expansion
        - Regulatory compliance and market access
        - Operational efficiency and process improvements
        
        Provide actionable insights for C-suite executives and business owners.
        
        IMPORTANT: Do not generate any tables, charts, or structured data formats. Provide all information in plain text format only.
        
        Meeting transcript: {transcript}
        """)
    ]
    
    response = llm.invoke(messages)
    return response.content

# Example usage
if __name__ == "__main__":
    summary_text = summarize_pharma_meeting(transcript)
    print("==== Pharma Sales & Marketing Summary ====")
    print(summary_text)

