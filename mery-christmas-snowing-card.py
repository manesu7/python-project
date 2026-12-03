import random
import pygame

pygame.init()

forest = pygame.image.load("merry_christmas.jpeg")
width, height = forest.get_size()
screen = pygame.display.set_mode((width, height))
pygame.display.set_caption("Forest Snowfall")
clock = pygame.time.Clock()

# Each flake: [x, y, radius, speed_y, drift_x]
flakes = [
    [
        random.randint(0, width),
        random.randint(-height, height),
        random.randint(2, 4),
        random.uniform(1.0, 3.0),
        random.uniform(-0.6, 0.6),
    ]
    for _ in range(150)
]

running = True
while running:
  for event in pygame.event.get():
    if event.type == pygame.QUIT:
      running = False

  screen.blit(forest, (0, 0))

  for flake in flakes:
    flake[1] += flake[3]
    flake[0] = (flake[0] + flake[4]) % width

    if flake[1] > height:
      flake[1] = random.randint(-20, -5)
      flake[0] = random.randint(0, width)

    pygame.draw.circle(
        screen, (255, 255, 255), (int(flake[0]), int(flake[1])), flake[2]
    )

  pygame.display.flip()
  clock.tick(60)

pygame.quit()
