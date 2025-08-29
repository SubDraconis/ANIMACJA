import pygame
import time
import multiprocessing
import turtle

CZARNY = (0, 0, 0)
KOLOR_TEKSTU = (0, 255, 0)
KOLOR_NAGLOWKA = (0, 180, 0)

KOD_TURTLE = [
    "import turtle",
    "",
    "t = turtle.Turtle()",
    "t.color('cyan')",
    "t.speed(0)",
    "",
    "for i in range(100):",
    "    t.forward(i * 4)",
    "    t.right(91)"
]

def rysuj_spirale():
    t = turtle.Turtle()
    t.color('cyan')
    t.speed(0)
    turtle.bgcolor("black")
    for i in range(100):
        t.forward(i * 4)
        t.right(91)
    time.sleep(2)
    turtle.bye()

def run_scene6(screen, clock, szerokosc_ekranu, wysokosc_ekranu):
    font_naglowek_glowny = pygame.font.Font("cour.ttf", 70)
    font_naglowek_sceny = pygame.font.Font("cour.ttf", 90)
    font_kodu = pygame.font.Font("cour.ttf", 36)
    font_analogii = pygame.font.Font("cour.ttf", 48)

    pow_naglowek_glowny = font_naglowek_glowny.render("Python: Siła, Elastyczność i Możliwości", True, KOLOR_NAGLOWKA)
    rect_naglowek_glowny = pow_naglowek_glowny.get_rect(center=(szerokosc_ekranu / 2, 80))
    
    pow_naglowek_sceny = font_naglowek_sceny.render("Magia Bibliotek", True, KOLOR_TEKSTU)
    rect_naglowek_sceny = pow_naglowek_sceny.get_rect(center=(szerokosc_ekranu / 2, 200))

    # --- Faza 1: Animacja pisania kodu ---
    wyswietlony_kod = [""] * len(KOD_TURTLE)
    for i, linia in enumerate(KOD_TURTLE):
        for j, litera in enumerate(linia):
            wyswietlony_kod[i] = linia[:j+1]
            
            screen.fill(CZARNY)
            screen.blit(pow_naglowek_glowny, rect_naglowek_glowny)
            screen.blit(pow_naglowek_sceny, rect_naglowek_sceny)
            
            # Rysuj kod linia po linii, wyśrodkowany
            start_y = 300
            for k, tekst_linii in enumerate(wyswietlony_kod):
                pow_linii = font_kodu.render(tekst_linii, True, KOLOR_TEKSTU)
                rect_linii = pow_linii.get_rect(center=(szerokosc_ekranu / 2, start_y + k * 40))
                screen.blit(pow_linii, rect_linii)

            pygame.display.flip()
            time.sleep(0.02)
    
    time.sleep(1)

    # --- Pokazanie efektu kodu turtle ---
    multiprocessing.Process(target=rysuj_spirale).start()

    font_info = pygame.font.Font("cour.ttf", 48)
    pow_info = font_info.render("Kod rysuje spiralę w nowym oknie!", True, KOLOR_NAGLOWKA)
    rect_info = pow_info.get_rect(center=(szerokosc_ekranu / 2, int(szerokosc_ekranu * 0.7)))
    screen.blit(pow_info, rect_info)
    pygame.display.flip()
    time.sleep(5)

    # --- Faza 2: Analogia do skrzynki z narzędziami ---
    tekst1 = "Biblioteka w Pythonie jest jak..."
    tekst2 = "...skrzynka z gotowymi narzędziami."
    tekst3 = "Nie budujesz młotka od zera, po prostu go bierzesz."

    pow_t1 = font_analogii.render(tekst1, True, KOLOR_TEKSTU)
    pow_t2 = font_analogii.render(tekst2, True, KOLOR_TEKSTU)
    pow_t3 = font_analogii.render(tekst3, True, KOLOR_TEKSTU)

    # Animacja zanikania kodu i pojawiania się analogii
    for alpha in range(0, 256, 5):
        screen.fill(CZARNY)
        screen.blit(pow_naglowek_glowny, rect_naglowek_glowny)
        screen.blit(pow_naglowek_sceny, rect_naglowek_sceny)

        # Zanikający kod
        start_y = 300
        for k, tekst_linii in enumerate(wyswietlony_kod):
            pow_linii = font_kodu.render(tekst_linii, True, KOLOR_TEKSTU)
            pow_linii.set_alpha(255 - alpha)
            rect_linii = pow_linii.get_rect(center=(szerokosc_ekranu / 2, start_y + k * 40))
            screen.blit(pow_linii, rect_linii)

        # Pojawiająca się analogia
        pow_t1.set_alpha(alpha)
        pow_t2.set_alpha(alpha)
        pow_t3.set_alpha(alpha)
        screen.blit(pow_t1, pow_t1.get_rect(center=(szerokosc_ekranu / 2, 400)))
        screen.blit(pow_t2, pow_t2.get_rect(center=(szerokosc_ekranu / 2, 500)))
        screen.blit(pow_t3, pow_t3.get_rect(center=(szerokosc_ekranu / 2, 600)))
        
        pygame.display.flip()
        clock.tick(60)

    time.sleep(3)

if __name__ == '__main__':
    pygame.init()
    info = pygame.display.Info()
    szerokosc_ekranu = int(info.current_w * 0.8)
    wysokosc_ekranu = int(info.current_h * 0.8)
    screen = pygame.display.set_mode((szerokosc_ekranu, wysokosc_ekranu))
    clock = pygame.time.Clock()
    run_scene6(screen, clock, szerokosc_ekranu, wysokosc_ekranu)
    pygame.quit()
    quit()