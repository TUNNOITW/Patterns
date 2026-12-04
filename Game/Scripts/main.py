import pygame
pygame.font.init()


from Game.Scripts.GameState.GameState import GameState
from Game.Scripts.GameState.Render.Render import Render
from Game.Scripts.GameState.Handlers.Handler import Handler


class Game:
    def __init__(self):
        self.clock = pygame.time.Clock()

        self.gameState = GameState()
        self.render = Render(self.gameState.screen)
        self.handler = Handler()

    def Run(self):

        pygame.display.set_caption("PATTERNS")

        while True:
            dt = self.clock.tick(60) / 1000.0

            events = pygame.event.get()
            for event in events:
                if event.type == pygame.QUIT:
                    exit()

            self.gameState.CurrentButtonsRectDictSetter(self.render.Render(self.gameState.currentScreenName, self.gameState.mouseCords,
                                                                           self.gameState.SaveData, self.gameState.InputData))
            self.handler.Handle(mouseCords= self.gameState.mouseCords, mouseButtonsPressed=self.gameState.mouseButtonsPressed,
                                keyboardButtonsPressed= self.gameState.keyboardButtonsPressed, buttonsRectDict= self.gameState.buttonsRectDict,
                                saveData= self.gameState.SaveData, inputData= self.gameState.InputData,
                                CurrentScreenName= self.gameState.currentScreenName, ScreenNameSetter=  self.gameState.CurrentScreenNameSetter)
            self.gameState.EveryTickUpdateData()

            pygame.display.flip()


if __name__ == '__main__':
    game = Game()
    game.Run()