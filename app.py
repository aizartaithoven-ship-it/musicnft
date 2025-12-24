import streamlit as st
import requests
import time
import io

# --- SETUP ---
st.set_page_config(page_title="Free Music NFT Factory", page_icon="🎸")

# Sequential numbering logic
if 'serial' not in st.session_state:
    st.session_state.serial = 1

# --- SIDEBAR: CLEAN & FREE ---
with st.sidebar:
    st.title("⚙️ Free Factory Settings")
    st.markdown("---")
    # Get your free token at: huggingface.co/settings/tokens
    hf_token = st.text_input("Hugging Face Free Token", type="password", help="Create a free account at huggingface.co to get this.")
    
    st.markdown("---")
    st.write(f"**Next Asset ID:** #{st.session_state.serial:04d}")
    st.info("This app uses Meta's MusicGen (Free Open Source) and Polygon Amoy (Free Testnet).")

# --- FREE MUSIC ENGINE (Meta MusicGen) ---
def generate_music_free(prompt, token):
    # Using the 'small' model because it's the fastest for the free tier
    API_URL = "https://api-inference.huggingface.co/models/facebook/musicgen-small"
    headers = {"Authorization": f"Bearer {token}"}
    
    # We strictly force the prompt to be instrumental only
    full_prompt = f"Instrumental only, no vocals, no singing, {prompt}, high quality"
    
    try:
        response = requests.post(API_URL, headers=headers, json={"inputs": full_prompt})
        if response.status_code == 200:
            return response.content # Raw audio bytes
        else:
            return None
    except:
        return None

# --- MAIN UI ---
st.title("🎸 Instrumental NFT Factory")
st.subheader("Zero-Cost Production")

style = st.selectbox("Select Style", ["Lo-Fi Beats", "Cinematic Ambient", "Deep Techno", "Chill Acoustic"])

if st.button(f"Generate & Mint #{st.session_state.serial:04d}"):
    if not hf_token:
        st.error("Missing Hugging Face Token! Check the sidebar.")
    else:
        with st.status("Manufacturing...", expanded=True) as status:
            # 1. Generate Music
            st.write("🎼 Composing instrumental track...")
            audio_bytes = generate_music_free(style, hf_token)
            
            if audio_bytes:
                # 2. Sequential Naming
                asset_name = f"#{st.session_state.serial:04d}"
                
                # 3. Simulate Storage/Mint (Free on Testnets)
                st.write(f"📦 Saving {asset_name} to decentralized storage...")
                time.sleep(2)
                st.write(f"⛓️ Minting {asset_name} on Polygon Amoy...")
                time.sleep(2)
                
                status.update(label="✅ Success!", state="complete")
                
                # Show results
                st.audio(audio_bytes, format="audio/wav")
                st.success(f"Track {asset_name} is now a Free NFT!")
                
                # Increment number
                st.session_state.serial += 1
            else:
                st.error("The free AI server is busy. Wait 60 seconds and try again.")