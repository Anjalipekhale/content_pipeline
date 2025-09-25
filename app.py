import streamlit as st
from utils import generate_content, analyze_sentiment
import base64

# --- Page Config ---
st.set_page_config(
    page_title="Content Repurposer 🚀",
    page_icon="📝",
    layout="wide"
)

# --- Formal Gradient Background ---
st.markdown(
    """
    <style>
    .stApp {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        font-family: 'Segoe UI', 'Inter', 'SF Pro Display', -apple-system, sans-serif;
        min-height: 100vh;
    }
    
    /* Main content container with glass morphism effect */
    .main .block-container {
        background: rgba(255, 255, 255, 0.95);
        backdrop-filter: blur(20px);
        border-radius: 20px;
        padding: 3rem;
        margin: 2rem auto;
        max-width: 1200px;
        box-shadow: 0 8px 32px rgba(0, 0, 0, 0.1);
        border: 1px solid rgba(255, 255, 255, 0.2);
    }
    
    /* INCREASED TEXT SIZES */
    /* Title and header sizes */
    .stTitle {
        color: #2d3748 !important;
        font-weight: 700;
        text-align: center;
        margin-bottom: 1rem;
        font-size: 2.5rem !important;
    }
    
    .stSubheader {
        color: #4a5568 !important;
        font-weight: 500;
        text-align: center;
        margin-bottom: 2rem;
        font-size: 1.8rem !important;
    }
    
    /* Main text content */
    .stMarkdown {
        color: #2d3748 !important;
        font-size: 1.2rem !important;
        line-height: 1.6;
    }
    
    /* Labels styling with increased size */
    .stTextArea label, .stSelectbox label {
        color: #2d3748 !important;
        font-weight: 600;
        font-size: 1.4rem !important;
        margin-bottom: 0.8rem;
    }
    
    /* Text area content */
    .stTextArea textarea {
        font-size: 1.3rem !important;
        line-height: 1.5;
    }
    
    /* Button text size */
    .stButton>button {
        font-size: 1.3rem !important;
    }
    
    /* Selectbox text */
    .stSelectbox [data-baseweb="select"] input {
        font-size: 1.3rem !important;
    }
    
    /* Success and warning messages */
    .stSuccess, .stWarning {
        font-size: 1.2rem !important;
    }
    
    /* Custom button text sizes */
    .copy-btn, .download-btn {
        font-size: 1.3rem !important;
    }
    
    /* Sentiment badge */
    .sentiment-badge {
        font-size: 1.2rem !important;
    }

    /* Enhanced Button Styles */
    .stButton>button {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border-radius: 12px;
        padding: 16px 32px;
        transition: all 0.3s ease;
        border: none;
        font-weight: 600;
        width: 100%;
        margin-top: 1rem;
        box-shadow: 0 4px 15px rgba(102, 126, 234, 0.3);
        height: auto;
        min-height: 60px;
    }
    .stButton>button:hover {
        transform: translateY(-2px);
        box-shadow: 0 8px 25px rgba(102, 126, 234, 0.4);
        background: linear-gradient(135deg, #5a6fd8 0%, #6a4190 100%);
    }
    
    /* Enhanced Text Area Styling */
    .stTextArea textarea {
        border-radius: 12px;
        padding: 20px;
        background: rgba(255, 255, 255, 0.9);
        border: 2px solid #e2e8f0;
        color: #2d3748 !important;
        transition: all 0.3s ease;
        font-family: 'SF Mono', 'Monaco', 'Inconsolata', monospace;
    }
    .stTextArea textarea:focus {
        border-color: #667eea;
        box-shadow: 0 0 0 3px rgba(102, 126, 234, 0.1);
        background: rgba(255, 255, 255, 0.95);
    }
    
    /* Custom Button Styles with Gradients */
    .copy-btn {
        background: linear-gradient(135deg, #2196F3 0%, #1976D2 100%) !important;
        color: white !important;
        padding: 16px 32px;
        border-radius: 10px;
        cursor: pointer;
        text-decoration: none;
        border: none;
        font-weight: 600;
        display: inline-block;
        transition: all 0.3s ease;
        box-shadow: 0 4px 15px rgba(33, 150, 243, 0.3);
        width: 100%;
        text-align: center;
        height: auto;
        min-height: 60px;
        line-height: 1.4;
    }
    .copy-btn:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 20px rgba(33, 150, 243, 0.4);
        color: white !important;
        text-decoration: none;
    }
    
    .download-btn {
        background: linear-gradient(135deg, #FF9800 0%, #F57C00 100%) !important;
        color: white !important;
        padding: 16px 32px;
        border-radius: 10px;
        text-decoration: none;
        border: none;
        font-weight: 600;
        display: inline-block;
        transition: all 0.3s ease;
        box-shadow: 0 4px 15px rgba(255, 152, 0, 0.3);
        width: 100%;
        text-align: center;
        height: auto;
        min-height: 60px;
        line-height: 1.4;
    }
    .download-btn:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 20px rgba(255, 152, 0, 0.4);
        color: white !important;
        text-decoration: none;
    }
    
    /* Enhanced Success and Warning Messages */
    .stSuccess {
        background: linear-gradient(135deg, #d4edda 0%, #c3e6cb 100%);
        color: #155724 !important;
        border: 1px solid #b1dfbb;
        border-radius: 10px;
        padding: 1.5rem;
        border-left: 4px solid #28a745;
    }
    .stWarning {
        background: linear-gradient(135deg, #fff3cd 0%, #ffeaa7 100%);
        color: #856404 !important;
        border: 1px solid #ffdf7e;
        border-radius: 10px;
        padding: 1.5rem;
        border-left: 4px solid #ffc107;
    }
    
    /* Selectbox Styling */
    .stSelectbox [data-baseweb="select"] {
        background: rgba(255, 255, 255, 0.9);
        border-radius: 10px;
        border: 2px solid #e2e8f0;
    }
    .stSelectbox [data-baseweb="select"]:hover {
        border-color: #667eea;
    }
    
    /* Spinner styling */
    .stSpinner > div {
        border-color: #667eea transparent transparent transparent !important;
    }
    
    /* Card-like containers for better organization */
    .content-card {
        background: rgba(255, 255, 255, 0.8);
        border-radius: 15px;
        padding: 2rem;
        margin: 1.5rem 0;
        border: 1px solid rgba(255, 255, 255, 0.3);
        box-shadow: 0 4px 20px rgba(0, 0, 0, 0.05);
    }
    
    /* Sentiment badge styling */
    .sentiment-badge {
        display: inline-block;
        padding: 1rem 1.5rem;
        border-radius: 20px;
        font-weight: 600;
        margin-top: 1.5rem;
    }
    
    /* Custom heading styles for larger text */
    .custom-title {
        color: #2d3748 !important;
        text-align: center;
        font-weight: 700;
        margin-bottom: 1.5rem;
        font-size: 2.8rem !important;
    }
    
    .custom-subtitle {
        color: #4a5568 !important;
        text-align: center;
        font-weight: 500;
        margin-bottom: 2.5rem;
        font-size: 2rem !important;
    }
    
    .custom-label {
        color: #2d3748 !important;
        font-weight: 600;
        font-size: 1.5rem !important;
        margin-bottom: 1rem;
    }
    
    /* Responsive design */
    @media (max-width: 768px) {
        .main .block-container {
            margin: 1rem;
            padding: 2rem;
            border-radius: 15px;
        }
        
        .custom-title {
            font-size: 2.2rem !important;
        }
        
        .custom-subtitle {
            font-size: 1.6rem !important;
        }
        
        .stTextArea textarea {
            font-size: 1.1rem !important;
        }
    }
    </style>
    """,
    unsafe_allow_html=True
)

# --- Main Content Container ---
st.markdown("""
    <div style='background: rgba(255, 255, 255, 0.95); backdrop-filter: blur(20px); 
                border-radius: 20px; padding: 3rem; margin: 2rem auto; 
                box-shadow: 0 8px 32px rgba(0, 0, 0, 0.1); border: 1px solid rgba(255, 255, 255, 0.2);'>
""", unsafe_allow_html=True)

# --- Title with Custom Styling ---
st.markdown('<h1 class="custom-title">📝 Content Repurposer - Multi-Platform AI 🚀</h1>', unsafe_allow_html=True)
st.markdown('<h2 class="custom-subtitle">Generate Twitter, LinkedIn, or Newsletter Content with Tone Selection</h2>', unsafe_allow_html=True)

# --- User Input Card ---
st.markdown("""
    <div class="content-card">
        <div style="margin-bottom: 2rem;">
""", unsafe_allow_html=True)

st.markdown('<p class="custom-label">✍️ Enter your content here:</p>', unsafe_allow_html=True)
user_text = st.text_area("", height=250, placeholder="Paste your content here...", label_visibility="collapsed")

st.markdown("</div>", unsafe_allow_html=True)

# --- Platform and Tone Selection ---
col1, col2 = st.columns(2)

with col1:
    st.markdown("""
        <div class="content-card">
    """, unsafe_allow_html=True)
    st.markdown('<p class="custom-label">📌 Choose a platform:</p>', unsafe_allow_html=True)
    platform = st.selectbox(
        "",
        ["Twitter Thread", "LinkedIn Post", "Newsletter"],
        label_visibility="collapsed"
    )
    st.markdown("</div>", unsafe_allow_html=True)

with col2:
    st.markdown("""
        <div class="content-card">
    """, unsafe_allow_html=True)
    st.markdown('<p class="custom-label">🎨 Choose a tone:</p>', unsafe_allow_html=True)
    tone = st.selectbox(
        "",
        ["Neutral", "Positive", "Persuasive"],
        label_visibility="collapsed"
    )
    st.markdown("</div>", unsafe_allow_html=True)

st.markdown("</div>", unsafe_allow_html=True)  # Close content-card

# --- Function to Generate Platform-Specific Content ---
def generate_platform_content(platform, text, tone="Neutral"):
    tone_instruction = ""
    if tone == "Positive":
        tone_instruction = "Rewrite in a positive and uplifting tone."
    elif tone == "Persuasive":
        tone_instruction = "Rewrite in a persuasive and engaging tone."

    if platform == "Twitter Thread":
        prompt = f"Convert the following text into a concise Twitter thread. Only include tweet content, no numbering. {tone_instruction}\n\n{text}"
    elif platform == "LinkedIn Post":
        prompt = f"Rewrite the following text as a professional LinkedIn post. Keep it clean, engaging, and concise. {tone_instruction}\n\n{text}"
    else:
        prompt = f"Convert the following text into a clean newsletter format. Include headings: Summary, Key Points, Conclusion. Do not add dates or greetings. {tone_instruction}\n\n{text}"
    
    return generate_content(prompt)

# --- Generate Button ---
if st.button("✨ Generate Content", use_container_width=True):
    if not user_text.strip():
        st.warning("⚠️ Please enter some text to generate content.")
    else:
        with st.spinner("🚀 Generating content..."):
            output = generate_platform_content(platform, user_text, tone)
            
            # Results Container
            st.markdown("""
                <div class="content-card" style="margin-top: 2rem;">
            """, unsafe_allow_html=True)
            
            st.success(f"✅ {platform} content generated!")

            # Display output
            st.markdown(f'<p class="custom-label">📄 {platform} Content:</p>', unsafe_allow_html=True)
            st.text_area("", value=output, height=350, label_visibility="collapsed")

            # Button container
            col1, col2 = st.columns(2)
            
            with col1:
                # Copy to clipboard
                st.markdown(
                    f"""
                    <button class="copy-btn" onclick="navigator.clipboard.writeText(`{output.replace('`','\\`')}`)">
                    📋 Copy to Clipboard
                    </button>
                    """,
                    unsafe_allow_html=True
                )
            
            with col2:
                # Download as TXT
                b64 = base64.b64encode(output.encode()).decode()
                st.markdown(
                    f'<a class="download-btn" href="data:file/txt;base64,{b64}" download="{platform}_content.txt">💾 Download Content</a>',
                    unsafe_allow_html=True
                )

            # Sentiment Analysis
            sentiment = analyze_sentiment(output)
            sentiment_color = "#155724" if "positive" in sentiment.lower() else "#856404" if "neutral" in sentiment.lower() else "#721c24"
            sentiment_bg = "#d4edda" if "positive" in sentiment.lower() else "#fff3cd" if "neutral" in sentiment.lower() else "#f8d7da"
            
            st.markdown(
                f'<div class="sentiment-badge" style="background: {sentiment_bg}; color: {sentiment_color}; border: 1px solid {sentiment_color}20;">🧠 Sentiment: {sentiment}</div>',
                unsafe_allow_html=True
            )
            
            st.markdown("</div>", unsafe_allow_html=True)  # Close results content-card

# Close main container
st.markdown("</div>", unsafe_allow_html=True)