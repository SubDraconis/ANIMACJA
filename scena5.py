import pygame
import time

CZARNY = (0, 0, 0)
KOLOR_TEKSTU = (0, 255, 0)
KOLOR_NAGLOWKA = (0, 180, 0)

def run_scene5(screen, clock):
    font_naglowek_glowny = pygame.font.Font("cour.ttf", 70)
    font_naglowek_sceny = pygame.font.Font("cour.ttf", 90)
    font_opisu = pygame.font.Font("cour.ttf", 48)
    
    SZEROKOSC_EKRANU, WYSOKOSC_EKRANU = screen.get_size()

    pow_naglowek_glowny = font_naglowek_glowny.render("Python: Siła, Elastyczność i Możliwości", True, KOLOR_NAGLOWKA)
    rect_naglowek_glowny = pow_naglowek_glowny.get_rect(center=(SZEROKOSC_EKRANU / 2, 80))
    
    pow_naglowek_sceny = font_naglowek_sceny.render("Realne Projekty, Globalny Wpływ", True, KOLOR_TEKSTU)
    rect_naglowek_sceny = pow_naglowek_sceny.get_rect(center=(SZEROKOSC_EKRANU / 2, 200))

    projekty = [
        {"obraz": "project1.jpg", "opis": "Analiza danych z teleskopu Hubble'a"},
        {"obraz": "project2.jpg", "opis": "System rekomendacji dla Netflix"},
        {"obraz": "project3.jpg", "opis": "Symulacje dla misji kosmicznych NASA"}
    ]

    for projekt in projekty:
        try:
            obraz = pygame.image.load(projekt["obraz"])
            # Skalowanie obrazu, aby pasował do ekranu
            obraz = pygame.transform.scale(obraz, (SZEROKOSC_EKRANU * 0.6, WYSOKOSC_EKRANU * 0.6))
            rect_obraz = obraz.get_rect(center=(SZEROKOSC_EKRANU / 2, WYSOKOSC_EKRANU / 2 + 50))
        except pygame.error:
            print(f"Błąd: Nie znaleziono pliku obrazu '{projekt['obraz']}'")
            obraz = None

        pow_opisu = font_opisu.render(projekt["opis"], True, KOLOR_TEKSTU)
        rect_opisu = pow_opisu.get_rect(center=(SZEROKOSC_EKRANU / 2, WYSOKOSC_EKRANU - 150))

        # Animacja pojawiania się (fade in)
        for alpha in range(0, 256, 5):
            screen.fill(CZARNY)
            screen.blit(pow_naglowek_glowny, rect_naglowek_glowny)
            screen.blit(pow_naglowek_sceny, rect_naglowek_sceny)
            
            if obraz:
                obraz.set_alpha(alpha)
                screen.blit(obraz, rect_obraz)
            pow_opisu.set_alpha(alpha)
            screen.blit(pow_opisu, rect_opisu)
            
            pygame.display.flip()
            clock.tick(60)

        time.sleep(3)

        # Animacja znikania (fade out)
        for alpha in range(255, 0, -5):
            screen.fill(CZARNY)
            screen.blit(pow_naglowek_glowny, rect_naglowek_glowny)
            screen.blit(pow_naglowek_sceny, rect_naglowek_sceny)

            if obraz:
                obraz.set_alpha(alpha)
                screen.blit(obraz, rect_obraz)
            pow_opisu.set_alpha(alpha)
            screen.blit(pow_opisu, rect_opisu)

            pygame.display.flip()
            clock.tick(60)
if __name__ == '__main__':
    pygame.init()
    screen = pygame.display.set_mode((2400, 1400))
    clock = pygame.time.Clock()
    run_scene5(screen, clock)
    pygame.quit()
    quit()