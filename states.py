from aiogram.fsm.state import State, StatesGroup

class YouTubeState(StatesGroup):
    waiting_video_url = State()
    waiting_audio_url = State()

class QRState(StatesGroup):
    waiting_text = State()

class InstagramState(StatesGroup):
    waiting_url = State()

class TikTokState(StatesGroup):
    waiting_url = State()

class TwitterState(StatesGroup):
    waiting_url = State()

class SoundCloudState(StatesGroup):
    waiting_url = State()