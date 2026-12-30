import pygame


from src.dialogue import Dialogue
from src.story_loader import StoryLoader
from src.ui.button import Button
from src.settings import (
    WIDTH,
    HEIGHT,
    WHITE,
    GRAY,
    BACKGROUND_COLOR,
    DIALOGUE_WIDTH,
    DIALOGUE_HEIGHT,
    DIALOGUE_MARGIN,
    DIALOGUE_PADDING,
    DIALOGUE_COLOR,
    DIALOGUE_BORDER_COLOR,
    SPEAKER_COLOR,
    DIALOGUE_FONT_SIZE,
    SPEAKER_FONT_SIZE,
)


class StoryScene:

    def __init__(self, game):
        self.game = game

        # 폰트 설정
        self.dialogue_font = pygame.font.Font(
            None, DIALOGUE_FONT_SIZE
        )

        self.speaker_font = pygame.font.Font(
            None, SPEAKER_FONT_SIZE
        )

        self.button_font = pygame.font.Font(None, 28)

        # 뒤로가기 버튼
        self.back_button = Button(
            20,
            20,
            200,
            50,
            "BACK TO TITLE",
            self.button_font,
        )

        # JSON 스토리 데이터 불러오기
        self.story_data = StoryLoader.load_story()

        # 챕터 정보
        self.chapter = self.story_data["chapter"]
        self.chapter_title = self.story_data["title"]
        
        # 대사 객체 생성
        self.dialogue = Dialogue(
            self.story_data["dialogues"]
        )

        # 대사창 영역 설정
        self.dialogue_rect = pygame.Rect(
            (WIDTH - DIALOGUE_WIDTH) // 2,
            HEIGHT - DIALOGUE_HEIGHT - DIALOGUE_MARGIN,
            DIALOGUE_WIDTH,
            DIALOGUE_HEIGHT,
        )

    def handle_event(self, event):

        # 뒤로가기 버튼 클릭
        if self.back_button.is_clicked(event):
            self.return_to_title()
            return

        # 키보드 입력
        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_ESCAPE:
                self.return_to_title()

            elif event.key in (
                pygame.K_SPACE,
                pygame.K_RETURN,
            ):
                self.advance_dialogue()

        # 마우스 좌클릭
        elif event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1:
                self.advance_dialogue()

    def advance_dialogue(self):
        if not self.dialogue.is_finished():
            self.dialogue.next_dialogue()

    def return_to_title(self):
        from src.scenes.title import TitleScene

        self.game.change_scene(TitleScene(self.game))

    def update(self):
        pass

    def draw(self, screen):
        # 배경 출력
        screen.fill(BACKGROUND_COLOR)

        # 뒤로가기 버튼 출력
        self.back_button.draw(screen)

        # 대사창 출력
        self.draw_dialogue(screen)

    def draw_dialogue(self, screen):

        # 대사창 배경
        pygame.draw.rect(
            screen,
            DIALOGUE_COLOR,
            self.dialogue_rect,
            border_radius=8,
        )

        # 대사창 테두리
        pygame.draw.rect(
            screen,
            DIALOGUE_BORDER_COLOR,
            self.dialogue_rect,
            width=1,
            border_radius=8,
        )

        # 현재 대사 가져오기
        current = self.dialogue.get_current_dialogue()

        # 모든 대사가 종료된 경우
        if current is None:
            speaker = "SYSTEM"
            text = "End of story."

        else:
            speaker = current["speaker"]
            text = current["text"]

        # 화자 이름 생성
        speaker_surface = self.speaker_font.render(
            speaker,
            True,
            SPEAKER_COLOR,
        )

        # 대사 텍스트 생성
        text_surface = self.dialogue_font.render(
            text,
            True,
            WHITE,
        )

        # 텍스트 시작 좌표
        text_x = self.dialogue_rect.x + DIALOGUE_PADDING
        text_y = self.dialogue_rect.y + DIALOGUE_PADDING

        # 화자 이름 출력
        screen.blit(
            speaker_surface,
            (text_x, text_y),
        )

        # 대사 출력
        screen.blit(
            text_surface,
            (text_x, text_y + 45),
        )

        # 다음 대사 안내
        if not self.dialogue.is_finished():

            hint_surface = self.button_font.render(
                "Click / Space / Enter",
                True,
                GRAY,
            )

            hint_rect = hint_surface.get_rect(
                bottomright=(
                    self.dialogue_rect.right - 20,
                    self.dialogue_rect.bottom - 15,
                )
            )

            screen.blit(hint_surface, hint_rect)