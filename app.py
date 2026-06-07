import streamlit as st
import base64

# Read and convert the image to base64 string
try:
    with open("Achille.jpg", "rb") as img_file:
        img_base64 = base64.b64encode(img_file.read()).decode()
    img_src = f"data:image/jpeg;base64,{img_base64}"
except FileNotFoundError:
    img_src = ""  # Fallback if image isn't found


# 1. Page Config
st.set_page_config(page_title="สุขสันต์วันเกิด Max!", page_icon="🎨", layout="centered")

# 2. Game State
if 'quiz_complete' not in st.session_state:
    st.session_state.quiz_complete = False

# 3. Quiz logic
if not st.session_state.quiz_complete:
    st.title("Thai Quiz")
    st.write("Solve the translations to open your 24th Birthday Card.")
    st.write("---")
    
    score = 0
    
    q1 = st.radio("Translate: **'เผ็ดน้อย' (Phet noi)**", ["Select...", "Extra spicy", "Less spicy", "Where is the bakery?"])
    if q1 == "Less spicy": score += 1

    q2 = st.radio("Translate: **'สวย' (Suay)**", ["Select...", "Beautiful", "Make the logo bigger", "Change it to Comic Sans"])
    if q2 == "Beautiful": score += 1

    q3 = st.radio("Translate: **'ยี่สิบสี่' (Yee-sip-see)**", ["Select...", "22", "23", "24"])
    if q3 == "24": score += 1

    if st.button("Unlock Card 🔓"):
        if score == 3:
            st.session_state.quiz_complete = True
            st.rerun()
        else:
            st.error("❌ Translation error! Try checking your answers again.")

# 4. The 3D Birthday Card Reveal
else:
    st.balloons()
    st.success("🎉 Access Granted! Hover or tap the card to flip it open.")
    
    # Injection of structural page styles
    st.html("""
    <style>
    .stApp { background-color: #0f1116 !important; }
    </style>
    """)

    # Pure HTML & CSS Sandbox for the 3D Card (Notice the 'f' added below)
    card_html = f"""
    <style>
    body {{
      background-color: transparent;
      margin: 0;
      display: flex;
      justify-content: center;
      align-items: center;
      font-family: sans-serif;
    }}

    /* Card viewport container */
    .flip-card {{
      background-color: transparent;
      width: 340px;
      height: 480px;
      perspective: 1000px;
      margin: 10px auto;
      cursor: pointer;
    }}

    /* Core 3D engine structure */
    .flip-card-inner {{
      position: relative;
      width: 100%;
      height: 100%;
      text-align: center;
      transition: transform 0.8s cubic-bezier(0.175, 0.885, 0.32, 1.275);
      transform-style: preserve-3d;
    }}

    /* Animation trigger */
    .flip-card:hover .flip-card-inner {{
      transform: rotateY(180deg);
    }}

    /* Layout rules for faces */
    .flip-card-front, .flip-card-back {{
      position: absolute;
      width: 100%;
      height: 100%;
      -webkit-backface-visibility: hidden;
      backface-visibility: hidden;
      border-radius: 16px;
      box-shadow: 0 15px 35px rgba(0,0,0,0.5);
      padding: 25px;
      box-sizing: border-box;
      display: flex;
      flex-direction: column;
      align-items: center;
    }}

    /* Visual configuration for the front view */
    .flip-card-front {{
      background: linear-gradient(135deg, #a8ff78, #78ffd6);
      color: #1e3c72;
      border: 4px solid #ffffff;
      justify-content: center;
    }}

    /* Visual configuration for the inside message view */
    .flip-card-back {{
      background: linear-gradient(135deg, #ffdee9, #b5fffc);
      color: #2b2b2b;
      transform: rotateY(180deg);
      border: 4px solid #ffffff;
      justify-content: flex-start;
      overflow-y: auto;
    }}
    
    /* Type systems */
    .card-title {{ 
      font-family: 'Helvetica Neue', sans-serif; 
      font-weight: bold; 
      font-size: 24px; 
      line-height: 1.3; 
      color: #1e3c72; 
      margin: 0; 
    }}
    .flip-card-back .card-title {{ 
      color: #ff4b4b; 
    }}
    .card-text {{ 
      font-family: 'Georgia', serif; 
      font-size: 14px; 
      line-height: 1.5; 
      text-align: left; 
      margin-top: 15px; 
      color: #2b2b2b; 
    }}
    </style>

    <div class="flip-card">
      <div class="flip-card-inner">
        
        <div class="flip-card-front">
          <div style="font-size: 50px;">🌍</div>
          <div class="card-title" style="margin-top: 20px;">To My Best Friend 🤗</div>
          <div style="font-size: 20px; margin-top: 30px;">🥂🥳🎀💗</div>
          <div style="font-size: 11px; margin-top: 40px; opacity: 0.7;">(Hover or click to flip)</div>
        </div>
        
        <div class="flip-card-back">
          <img src="{img_src}" style="width: 120px; height: 120px; border-radius: 50%; object-fit: cover; margin-bottom: 15px;">
          
          <p class="card-text">
            <b>Happy Birthday Achille</b><br><br>
            I'm sorry i could not be there for your birthday, but i promise to make up for it.<br><br>
            I hope you have the best day anyways and that your friends make a good celebration and bring you good gifts.<br><br>
            You are an amazing person and I hope that you will achive a lot of sucess during this year, beacuse that's what you deserve.<br><br>
            Hopefully we can create more fun moments together🤗 <br><br>
            <b>See you very soon, xx Helen😋</b>
          </p>
        </div>
        
      </div>
    </div>
    """
    
    # Safely render HTML Component (Now correctly indented)
    st.components.v1.html(card_html, height=520)
    
    if st.button("Restart 🔄"):
        st.session_state.quiz_complete = False
        st.rerun()