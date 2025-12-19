import streamlit as st
import openai
import os
from moviepy.video.io.VideoFileClip import VideoFileClip
import whisper
import json

# تنظیمات برای خواندن کلید از محیط امن
if "OPENAI_API_KEY" in st.secrets:
    openai.api_key = st.secrets["OPENAI_API_KEY"]

st.set_page_config(page_title="AI Video Analyzer", layout="wide")
st.title("🎬 تحلیل‌گر جنجالی ویدیو")

def process_video(path):
    # استخراج صدا
    video = VideoFileClip(path)
    audio_path = "temp_audio.mp3"
    video.audio.write_audiofile(audio_path, logger=None)
    # تبدیل به متن
    model = whisper.load_model("base")
    result = model.transcribe(audio_path)
    return result['text'], result['segments'], video

def get_highlights(text):
    prompt = f"متن زیر را تحلیل کن و ۲ بخش جنجالی زیر ۱ دقیقه را به صورت JSON خروجی بده:\n{text[:3000]}"
    response = openai.chat.completions.create(
        model="gpt-4o",
        messages=[{"role": "user", "content": prompt}]
    )
    return json.loads(response.choices[0].message.content)

up = st.file_uploader("ویدیو را آپلود کنید", type=["mp4"])
if up:
    with open("v.mp4", "wb") as f: f.write(up.getbuffer())
    if st.button("شروع جادو"):
        txt, segs, vid = process_video("v.mp4")
        st.success("تحلیل انجام شد!")
        # ادامه عملیات برش و نمایش...
        st.write("در حال آماده‌سازی کلیپ‌ها...")
      
