import pygame
import sys
import random

pygame.init()
pygame.mixer.init()

WIDTH, HEIGHT = 700, 260
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("piano_84")

white_keys = [
    ("A", "c1.wav"),
    ("S", "d1.wav"),
    ("D", "e1.wav"),
    ("F", "f1.wav"),
    ("G", "g1.wav"),
    ("H", "a1.wav"),
    ("J", "b1.wav"),
]

black_key_info = [
    ("W", "c1s.wav", 0, 1),
    ("E", "d1s.wav", 1, 2),
    ("T", "f1s.wav", 3, 4),
    ("Y", "g1s.wav", 4, 5),
    ("U", "a1s.wav", 5, 6),
]

sounds = {}

def load_sound(filename):
    try:
        return pygame.mixer.Sound(filename)
    except pygame.error:
        print("音を読み込めませんでした:", filename)
        return None

for keyname, filename in white_keys:
    sounds[keyname.lower()] = load_sound(filename)
for keyname, filename, _, _ in black_key_info:
    sounds[keyname.lower()] = load_sound(filename)

white_rects = []
black_rects = []

white_w = 70
white_h = 150
black_w = 42
black_h = 100

total_white_width = len(white_keys) * white_w
margin_left = (WIDTH - total_white_width) // 2
top = 70

clock = pygame.time.Clock()
running = True

# 小さな光の粒を適当に作っておく（背景に載せるだけ）
sparkles = []
for _ in range(18):
    x = random.randint(20, WIDTH - 20)
    y = random.randint(10, 90)
    r = random.randint(2, 4)
    sparkles.append((x, y, r))

while running:
    # 背景（上が少しピンク寄り、下が白寄り）
    screen.fill((236, 225, 232))
    pygame.draw.rect(screen, (245, 247, 250), (0, HEIGHT // 2 - 5, WIDTH, HEIGHT // 2 + 5))

    # 光の粒
    for x, y, r in sparkles:
        pygame.draw.circle(screen, (255, 255, 255), (x, y), r)

    # ピアノの土台の影
    base_rect = pygame.Rect(40, 50, WIDTH - 80, 170)
    shadow_rect = base_rect.move(4, 4)
    pygame.draw.rect(screen, (210, 210, 220), shadow_rect, border_radius=16)
    pygame.draw.rect(screen, (252, 252, 253), base_rect, border_radius=16)
    pygame.draw.rect(screen, (220, 220, 230), base_rect, 2, border_radius=16)

    # 白鍵
    white_rects.clear()
    for i, (_, _) in enumerate(white_keys):
        x = margin_left + i * white_w
        rect = pygame.Rect(x, top, white_w, white_h)
        pygame.draw.rect(screen, (255, 255, 255), rect)
        pygame.draw.rect(screen, (140, 140, 140), rect, 1)
        white_rects.append((rect, white_keys[i][0].lower()))

    # 黒鍵（白鍵2枚のちょうど真ん中）
    black_rects.clear()
    for keyname, _, left_index, right_index in black_key_info:
        left_rect, _ = white_rects[left_index]
        right_rect, _ = white_rects[right_index]
        center_x = (left_rect.x + right_rect.x + right_rect.width) // 2
        x = center_x - black_w // 2
        rect = pygame.Rect(x, top, black_w, black_h)
        pygame.draw.rect(screen, (15, 15, 15), rect, border_radius=5)
        # 上に少し光を入れる
        highlight = pygame.Rect(x+4, top+6, black_w-8, 12)
        pygame.draw.rect(screen, (50, 50, 50), highlight, border_radius=4)
        black_rects.append((rect, keyname.lower()))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                running = False
            else:
                key_name = pygame.key.name(event.key)
                snd = sounds.get(key_name)
                if snd:
                    snd.play()

        elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            mx, my = event.pos
            played = False
            # 黒鍵優先
            for rect, keyname in black_rects:
                if rect.collidepoint(mx, my):
                    snd = sounds.get(keyname)
                    if snd:
                        snd.play()
                    played = True
                    break
            if not played:
                for rect, keyname in white_rects:
                    if rect.collidepoint(mx, my):
                        snd = sounds.get(keyname)
                        if snd:
                            snd.play()
                        break

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
sys.exit()
