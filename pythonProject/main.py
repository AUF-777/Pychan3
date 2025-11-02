import pygame, random, time, sys

pygame.init()

w = 800
h = 600
p = pygame.Rect(180, 180, 40, 40)

enemy = pygame.Rect(400, 300, 30, 30)
ex, ey = 10, 5
lives = 3

# pygame.mixer.init()
# coin_sound = pygame.mixer.Sound('Звук нажатия на копку паузы в игре.mp3')
# hit_sound = pygame.mixer.Sound('toby_fox_-_megalovania_original_60999331.mp3')
# pygame.mixer.music.load('toby_fox_-_megalovania_original_60999331.mp3')
# pygame.mixer.music.play(-1)




s = pygame.display.set_mode((w, h))
clock = pygame.time.Clock()

TIME_LIMIT = 60
end_time = time.time() + TIME_LIMIT

f = pygame.font.Font('ofont.ru_Wild Rune.ttf', 36)

COIN_TYPES = [((255, 215, 0), +1),
              ((255, 0, 0), -2),
              ((255, 255, 255), +2),
              ((4, 0, 255), +5),
              ((0, 238, 255), -3)]


def new_coin():
    (r, g, d), value = random.choice(COIN_TYPES)
    x = random.randint(20, w - 20)
    y = random.randint(20, h - 20)
    return {"pos": (x, y), "color": (r, g, d), "value": value}


coins = [new_coin() for _ in range(5)]
score = 0

run = True
SPEED = 5

def show_menu():
    while True:
        for e in pygame.event.get():
            if e.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if e.type == pygame.KEYDOWN and e.key == pygame.K_RETURN:
                return

        title = f.render("Собери монетки", True, (255, 255, 255))
        subtitl = f.render("Нажми ENTER для старта", True, (200, 220, 255))
        s.blit(title, (90, 150))
        s.blit(subtitl, (60, 200))
        pygame.display.flip()
        clock.tick(60)

def run_game():
    global score, lives, ex, ey
    score = 0
    lives = 3
    end_time = time.time() + TIME_LIMIT
    p.y, p.x = 180,180
    enemy.x , enemy.y = 100,100
    run = True
    reason = "time"

    while run:
        for e in pygame.event.get():
            if e.type == pygame.QUIT:
                run = False

        K = pygame.key.get_pressed()

        if K[pygame.K_a]:
            p.x -= SPEED
        if K[pygame.K_d]:
            p.x += SPEED
        if K[pygame.K_w]:
            p.y -= SPEED
        if K[pygame.K_s]:
            p.y += SPEED

        p.x = max(0, min(w - p.w, p.x))
        p.y = max(0, min(h - p.h, p.y))

        enemy.x += ex
        enemy.y += ey
        if enemy.left <= 0 or enemy.right >= w: ex *= -1
        if enemy.top <= 0 or enemy.bottom >= h: ey *= -1

        if p.colliderect(enemy):
            lives -= 1

            p.x, p.y = w // 2 - p.w // 2, h - 60
            pygame.time.wait(250)

            if lives <= 0:
                reason = "lives"
                break

        for c in coins:
            if p.collidepoint(c["pos"]):
                score += 1
                nc = new_coin()
                c["pos"], c["color"], c["value"] = nc["pos"], nc["color"], nc["value"]

        def load_best():
            try:
                with open("best_score.txt", "r") as f:
                    return int(f.read().strip())
            except:
                return 0

        def save_best(score):
            with open("best_score.txt", "w") as f:
                f.write(str(score))

        best_score = load_best()

        s.fill((30, 30, 30))
        pygame.draw.rect(s, (0, 200, 255), p)
        pygame.draw.rect(s, (255, 170, 0), enemy)

        for c in coins:
            pygame.draw.circle(s, c["color"], c["pos"], 10)

        t_left = max(0, int(end_time - time.time()))

        s.blit(f.render(f'ТЕКУЩИЙ Счёт: {score}', True, (234, 255, 0)), (300, 0))
        s.blit(f.render(f'Время: {t_left}', True, (0, 255, 102)), (440, 40))
        s.blit(f.render(f'Жизни: {lives}', True, (51, 0, 255)), (440, 80))
        s.blit(f.render(f'Рекорд: {best_score}', True, (34, 255, 0)), (440, 110))

        pygame.display.flip()
        clock.tick(60)

        if t_left <= 0:
            reason = "time"
            break


    s.fill((20, 20, 20))
    msg = "Game Over (жизни кончились)" if reason == "lives" else "Время вышло"
    s.blit(f.render(msg, True, (255, 0, 0)), (130, 160))
    s.blit(f.render(f'Счёт: {score}', True, (255, 255, 255)), (128, 200))
    s.blit(f.render("Нажми ENTER для меню", True, (180, 200, 255)), (130, 280))

    if score > best_score:
        save_best(score)
        best_score = score
        s.blit(f.render("НОВЫЙ РЕКОРД!", True, (255, 255, 0)), (100, 240))
    else:
        s.blit(f.render(f"Рекорд: {best_score}", True, (200, 200, 200)), (130, 240))

    pygame.display.flip()
    pygame.time.wait(2000)
    pygame.quit()

    # ждём нажатия
    waiting = True
    while waiting:
        for e in pygame.event.get():
            if e.type == pygame.QUIT: pygame.quit(); sys.exit()
            if e.type == pygame.KEYDOWN and e.key == pygame.K_RETURN:
                waiting = False

show_menu()
while True:
    run_game()import pygame, random, time, sys

pygame.init()

w = 800
h = 600
p = pygame.Rect(180, 180, 40, 40)

enemy = pygame.Rect(400, 300, 30, 30)
ex, ey = 10, 5
lives = 3

# pygame.mixer.init()
# coin_sound = pygame.mixer.Sound('Звук нажатия на копку паузы в игре.mp3')
# hit_sound = pygame.mixer.Sound('toby_fox_-_megalovania_original_60999331.mp3')
# pygame.mixer.music.load('toby_fox_-_megalovania_original_60999331.mp3')
# pygame.mixer.music.play(-1)




s = pygame.display.set_mode((w, h))
clock = pygame.time.Clock()

TIME_LIMIT = 60
end_time = time.time() + TIME_LIMIT

f = pygame.font.Font('ofont.ru_Wild Rune.ttf', 36)

COIN_TYPES = [((255, 215, 0), +1),
              ((255, 0, 0), -2),
              ((255, 255, 255), +2),
              ((4, 0, 255), +5),
              ((0, 238, 255), -3)]


def new_coin():
    (r, g, d), value = random.choice(COIN_TYPES)
    x = random.randint(20, w - 20)
    y = random.randint(20, h - 20)
    return {"pos": (x, y), "color": (r, g, d), "value": value}


coins = [new_coin() for _ in range(5)]
score = 0

run = True
SPEED = 5

def show_menu():
    while True:
        for e in pygame.event.get():
            if e.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if e.type == pygame.KEYDOWN and e.key == pygame.K_RETURN:
                return

        title = f.render("Собери монетки", True, (255, 255, 255))
        subtitl = f.render("Нажми ENTER для старта", True, (200, 220, 255))
        s.blit(title, (90, 150))
        s.blit(subtitl, (60, 200))
        pygame.display.flip()
        clock.tick(60)

def run_game():
    global score, lives, ex, ey
    score = 0
    lives = 3
    end_time = time.time() + TIME_LIMIT
    p.y, p.x = 180,180
    enemy.x , enemy.y = 100,100
    run = True
    reason = "time"

    while run:
        for e in pygame.event.get():
            if e.type == pygame.QUIT:
                run = False

        K = pygame.key.get_pressed()

        if K[pygame.K_a]:
            p.x -= SPEED
        if K[pygame.K_d]:
            p.x += SPEED
        if K[pygame.K_w]:
            p.y -= SPEED
        if K[pygame.K_s]:
            p.y += SPEED

        p.x = max(0, min(w - p.w, p.x))
        p.y = max(0, min(h - p.h, p.y))

        enemy.x += ex
        enemy.y += ey
        if enemy.left <= 0 or enemy.right >= w: ex *= -1
        if enemy.top <= 0 or enemy.bottom >= h: ey *= -1

        if p.colliderect(enemy):
            lives -= 1

            p.x, p.y = w // 2 - p.w // 2, h - 60
            pygame.time.wait(250)

            if lives <= 0:
                reason = "lives"
                break

        for c in coins:
            if p.collidepoint(c["pos"]):
                score += 1
                nc = new_coin()
                c["pos"], c["color"], c["value"] = nc["pos"], nc["color"], nc["value"]

        def load_best():
            try:
                with open("best_score.txt", "r") as f:
                    return int(f.read().strip())
            except:
                return 0

        def save_best(score):
            with open("best_score.txt", "w") as f:
                f.write(str(score))

        best_score = load_best()

        s.fill((30, 30, 30))
        pygame.draw.rect(s, (0, 200, 255), p)
        pygame.draw.rect(s, (255, 170, 0), enemy)

        for c in coins:
            pygame.draw.circle(s, c["color"], c["pos"], 10)

        t_left = max(0, int(end_time - time.time()))

        s.blit(f.render(f'ТЕКУЩИЙ Счёт: {score}', True, (234, 255, 0)), (300, 0))
        s.blit(f.render(f'Время: {t_left}', True, (0, 255, 102)), (440, 40))
        s.blit(f.render(f'Жизни: {lives}', True, (51, 0, 255)), (440, 80))
        s.blit(f.render(f'Рекорд: {best_score}', True, (34, 255, 0)), (440, 110))

        pygame.display.flip()
        clock.tick(60)

        if t_left <= 0:
            reason = "time"
            break


    s.fill((20, 20, 20))
    msg = "Game Over (жизни кончились)" if reason == "lives" else "Время вышло"
    s.blit(f.render(msg, True, (255, 0, 0)), (130, 160))
    s.blit(f.render(f'Счёт: {score}', True, (255, 255, 255)), (128, 200))
    s.blit(f.render("Нажми ENTER для меню", True, (180, 200, 255)), (130, 280))

    if score > best_score:
        save_best(score)
        best_score = score
        s.blit(f.render("НОВЫЙ РЕКОРД!", True, (255, 255, 0)), (100, 240))
    else:
        s.blit(f.render(f"Рекорд: {best_score}", True, (200, 200, 200)), (130, 240))

    pygame.display.flip()
    pygame.time.wait(2000)
    pygame.quit()

    # ждём нажатия
    waiting = True
    while waiting:
        for e in pygame.event.get():
            if e.type == pygame.QUIT: pygame.quit(); sys.exit()
            if e.type == pygame.KEYDOWN and e.key == pygame.K_RETURN:
                waiting = False

show_menu()
while True:
    run_game()
    show_menu()
    show_menu()