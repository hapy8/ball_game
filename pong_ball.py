import pygame
import sys
import random
import os


class PongGame:
    def __init__(self):
        # General setup
        pygame.init()
        self.clock = pygame.time.Clock()

        # Setting up the main window
        self.screen_width = 1280
        self.screen_height = 960
        self.screen = pygame.display.set_mode((self.screen_width, self.screen_height))
        pygame.display.set_caption("Pong")

        # Game rectangles
        self.ball = pygame.Rect(self.screen_width/2 - 15, self.screen_height/2 - 15, 30, 30)
        self.player = pygame.Rect(self.screen_width - 20, self.screen_height/2 - 70, 10, 140)
        self.opponent = pygame.Rect(10, self.screen_height/2 - 70, 10, 140)

        # Colors
        self.bg_color = pygame.Color("grey12")
        self.light_grey = (200, 200, 200)

        # Game physics
        self.ball_speed_x = 15 * random.choice((1, -1))
        self.ball_speed_y = 15 * random.choice((1, -1))
        self.player_speed = 0
        self.opponent_speed = 15

        # Sound setup
        self.setup_sound()

    def setup_sound(self):
        """Initialize sound system and load background music"""
        try:
            # Get the directory of this file
            dir_path = os.path.dirname(os.path.realpath(__file__))
            music_path = os.path.join(dir_path, "music.mp3")
            
            # Load and play background music
            pygame.mixer.music.load(music_path)
            pygame.mixer.music.play(-1)  # -1 means loop indefinitely
            pygame.mixer.music.set_volume(0.7)  # Set volume to 70%
        except pygame.error as e:
            print(f"Unable to load music file: {e}")

    def ball_animation(self):
        """Handles the ball movement and collision detection"""
        self.ball.x += self.ball_speed_x
        self.ball.y += self.ball_speed_y

        # Ball collision with top and bottom walls
        if self.ball.top <= 0 or self.ball.bottom >= self.screen_height:
            self.ball_speed_y *= -1
        # Ball collision with left and right walls (scoring)
        if self.ball.left <= 0 or self.ball.right >= self.screen_width:
            self.ball_restart()

        # Ball collision with paddles
        if self.ball.colliderect(self.player) or self.ball.colliderect(self.opponent):
            self.ball_speed_x *= -1

    def player_animation(self):
        """Handles player paddle movement and boundary checking"""
        self.player.y += self.player_speed

        # Prevent player from moving off screen
        if self.player.top <= 0:
            self.player.top = 0
        if self.player.bottom >= self.screen_height:
            self.player.bottom = self.screen_height

    def opponent_animation(self):
        """Handles opponent paddle AI movement and boundary checking"""
        # Simple AI to follow the ball
        if self.opponent.top < self.ball.y:
            self.opponent.top += self.opponent_speed
        if self.opponent.bottom > self.ball.y:
            self.opponent.bottom -= self.opponent_speed

        # Prevent opponent from moving off screen
        if self.opponent.top <= 0:
            self.opponent.top = 0
        if self.opponent.bottom >= self.screen_height:
            self.opponent.bottom = self.screen_height

    def ball_restart(self):
        """Resets the ball to the center and randomizes direction"""
        self.ball.center = (self.screen_width/2, self.screen_height/2)
        self.ball_speed_y *= random.choice((1, -1))
        self.ball_speed_x *= random.choice((1, -1))

    def handle_events(self):
        """Handles all game events"""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_DOWN:
                    self.player_speed += 15
                if event.key == pygame.K_UP:
                    self.player_speed -= 15
            if event.type == pygame.KEYUP:
                if event.key == pygame.K_DOWN:
                    self.player_speed -= 15
                if event.key == pygame.K_UP:
                    self.player_speed += 15

    def draw_elements(self):
        """Draws all game elements on the screen"""
        self.screen.fill(self.bg_color)
        pygame.draw.rect(self.screen, self.light_grey, self.player)
        pygame.draw.rect(self.screen, self.light_grey, self.opponent)
        pygame.draw.ellipse(self.screen, self.light_grey, self.ball)
        pygame.draw.aaline(self.screen, self.light_grey, 
                          (self.screen_width/2, 0), 
                          (self.screen_width/2, self.screen_height))

    def run(self):
        """Main game loop"""
        while True:
            self.handle_events()
            self.ball_animation()
            self.player_animation()
            self.opponent_animation()
            
            self.draw_elements()
            
            pygame.display.flip()
            self.clock.tick(60)


if __name__ == '__main__':
    game = PongGame()
    game.run()