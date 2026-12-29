import pygame

from src.settings import TITLE, WIDTH, HEIGHT, FPS
from src.scenes.title import TitleScene


class Game:

    def __init__(self):
        pygame.init()

        # 게임 화면 생성
        self.screen = pygame.display.set_mode(
            (WIDTH, HEIGHT)
        )

        pygame.display.set_caption(TITLE)

        # 프레임 관리
        self.clock = pygame.time.Clock()

        # 게임 실행 상태
        self.running = True

        # 현재 게임 화면
        self.current_scene = TitleScene(self)

    def handle_events(self):
        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                self.running = False

            else:
                self.current_scene.handle_event(event)

    def update(self):
        self.current_scene.update()

    def draw(self):
        self.current_scene.draw(self.screen)

        pygame.display.flip()

    def change_scene(self, scene):
        self.current_scene = scene

    def run(self):
        while self.running:
            self.handle_events()
            self.update()
            self.draw()

            self.clock.tick(FPS)

        pygame.quit()