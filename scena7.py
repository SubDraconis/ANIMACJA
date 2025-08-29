# Plik: scene7.py
import pygame
import time

CZARNY = (0, 0, 0)
KOLOR_TEKSTU = (0, 255, 0)
KOLOR_NAGLOWKA = (0, 180, 0)

def run_scene7(screen, clock, szerokosc_ekranu, wysokosc_ekranu):
    font_naglowek_glowny = pygame.font.Font("cour.ttf", 70)
    font_naglowek_sceny = pygame.font.Font("cour.ttf", 90)
    font_punktu = pygame.font.Font("cour.ttf", 52)

    pow_naglowek_glowny = font_naglowek_glowny.render("Python: Siła, Elastyczność i Możliwości", True, KOLOR_NAGLOWKA)
    rect_naglowek_glowny = pow_naglowek_glowny.get_rect(center=(szerokosc_ekranu / 2, 80))

    pow_naglowek_sceny = font_naglowek_sceny.render("Python w Pigułce", True, KOLOR_TEKSTU)
    rect_naglowek_sceny = pow_naglowek_sceny.get_rect(center=(szerokosc_ekranu / 2, 200))

    punkty = [
        "- Siła: Narzędzie dla profesjonalistów.",
        "- Prostota: Idealny język na start.",
        "- Elastyczność: Rozwiązanie niemal każdego problemu.",
        "- Możliwości: Ogromny ekosystem bibliotek."
    ]

    pow_punktow = [font_punktu.render(p, True, KOLOR_TEKSTU).convert_alpha() for p in punkty]

    for i in range(len(pow_punktow)):
        for alpha in range(0, 256, 15):
            for event in pygame.event.get():
                if event.type == pygame.QUIT or (event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE):
                    pygame.quit()
                    quit()
            screen.fill(CZARNY)
            screen.blit(pow_naglowek_glowny, rect_naglowek_glowny)
            screen.blit(pow_naglowek_sceny, rect_naglowek_sceny)

            start_y = 350
            for j, pow_p in enumerate(pow_punktow):
                rect_punkt = pow_p.get_rect(center=(szerokosc_ekranu / 2, start_y + j * 100))
                if j < i:  # Rysuj poprzednie w pełni widoczne
                    pow_p.set_alpha(255)
                    screen.blit(pow_p, rect_punkt)
                elif j == i:  # Animuj obecny
                    pow_p.set_alpha(alpha)
                    screen.blit(pow_p, rect_punkt)

            pygame.display.flip()
            clock.tick(60)
        time.sleep(0.5)

    time.sleep(3)

if __name__ == '__main__':
    pygame.init()
    info = pygame.display.Info()
    szerokosc_ekranu = int(info.current_w * 0.8)
    wysokosc_ekranu = int(info.current_h * 0.8)
    screen = pygame.display.set_mode((szerokosc_ekranu, wysokosc_ekranu))
    clock = pygame.time.Clock()
    run_scene7(screen, clock, szerokosc_ekranu, wysokosc_ekranu)
    pygame.quit()