from pathlib import Path

# 화면 설정
WIDTH = 1280
HEIGHT = 720
FPS = 60

# 기본 색상
BACKGROUND_COLOR = (25, 25, 35)
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GRAY = (150, 150, 150)

# 버튼 색상
BUTTON_COLOR = (48, 48, 66)
BUTTON_HOVER_COLOR = (85, 85, 112)
BUTTON_BORDER_COLOR = (100, 100, 120)

# 버튼 크기
BUTTON_WIDTH = 320
BUTTON_HEIGHT = 55
BUTTON_GAP = 15
BUTTON_RADIUS = 6

# 타이틀
TITLE = "Visual Novel"

# 버전
VERSION = "0.10"

# 대사창 설정
DIALOGUE_WIDTH = 1200
DIALOGUE_HEIGHT = 220
DIALOGUE_MARGIN = 40
DIALOGUE_PADDING = 25

# 대사창 색상
DIALOGUE_COLOR = (35, 35, 50)
DIALOGUE_BORDER_COLOR = (100, 100, 120)
SPEAKER_COLOR = (180, 200, 255)

# 대사 폰트 크기
DIALOGUE_FONT_SIZE = 28
SPEAKER_FONT_SIZE = 26

# 프로젝트 경로 설정
BASE_DIR = Path(__file__).resolve().parent.parent

# 리소스 경로
ASSETS_DIR = BASE_DIR / "assets"
DATA_DIR = BASE_DIR / "data"

# 이미지 경로
IMAGES_DIR = ASSETS_DIR / "images"
BACKGROUNS_DIR = IMAGES_DIR / "backgrounds"
CHARACTERS_DIR = IMAGES_DIR / "characters"
UI_DIR = IMAGES_DIR / "ui"

# 오디오 경로
AUDIO_DIR = ASSETS_DIR / "audio"
BGM_DIR = AUDIO_DIR / "bgm"
SE_DIR = AUDIO_DIR / "se"

# 폰트 경로
FONTS_DIR = ASSETS_DIR / "fonts"

# 폰트 파일 경로
FONT_FILE = FONTS_DIR / "Pretendard-Regular.ttf"

# 대사 줄 간격
DIALOGUE_LINE_GAP = 8

# 스토리 파일 경로
STORY_FILE = DATA_DIR / "story.json"