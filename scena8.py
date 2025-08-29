import multiprocessing
import turtle
import time
import pygame
import string

CZARNY = (0, 0, 0)
KOLOR_TEKSTU = (0, 255, 0)
KOLOR_SERCA = (255, 0, 0) # Czerwony

def rysuj_serce():
    turtle.Screen().bgcolor("black")  # Ustaw czarne tło
    t = turtle.Turtle()
    t.hideturtle()
    t.color("red")
    t.pensize(5)
    t.speed(0)  # Maksymalna szybkość
    t.penup()
    t.goto(0, -150)
    t.pendown()
    t.begin_fill()
    t.left(140)
    t.forward(224)
    for _ in range(200):
        t.right(1)
        t.forward(2)
    t.left(120)
    for _ in range(200):
        t.right(1)
        t.forward(2)
    t.forward(224)
    t.end_fill()
    time.sleep(3)
    turtle.bye()

def run_scene8(screen, clock, szerokosc_ekranu, wysokosc_ekranu):
    font_duzy = pygame.font.Font("cour.ttf", 120)
    tekst_docelowy = "DZIĘKUJĘ"
    alfabet = " " + string.ascii_uppercase + string.digits

    # --- Faza 1: Odwrócona animacja napisu ---
    pozostaly_tekst = list(tekst_docelowy)
    for i in range(len(tekst_docelowy) - 1, -1, -1):
        docelowa_litera = tekst_docelowy[i]
        indeks_docelowy = alfabet.find(docelowa_litera)
        for j in range(len(alfabet) * 2 + indeks_docelowy + 1):
            for event in pygame.event.get():
                if event.type == pygame.QUIT or (event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE):
                    pygame.quit(), quit()
            aktualna_litera = alfabet[j % len(alfabet)]
            screen.fill(CZARNY)
            temp_text = "".join(pozostaly_tekst)
            temp_text = temp_text[:i] + aktualna_litera + temp_text[i+1:]
            pow_tekstu = font_duzy.render(temp_text, True, KOLOR_TEKSTU)
            rect_tekstu = pow_tekstu.get_rect(center=(szerokosc_ekranu / 2, wysokosc_ekranu / 2))
            screen.blit(pow_tekstu, rect_tekstu)
            pygame.display.flip()
            # Usunięto time.sleep() na rzecz clock.tick() dla płynności
            clock.tick(120) # Zwiększamy tickrate dla szybszej animacji liter
        pozostaly_tekst[i] = " " # Usuń literę

    # --- Faza 2: Rysowanie serca przez turtle w osobnym oknie ---
    proc = multiprocessing.Process(target=rysuj_serce)
    proc.start()

    # Pętla, która czeka na zakończenie procesu turtle,
    # ale wciąż obsługuje zdarzenia Pygame, aby okno nie zamarzało.
    while proc.is_alive():
        for event in pygame.event.get():
            if event.type == pygame.QUIT or (event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE):
                proc.terminate() # Zakończ proces turtle, jeśli zamykamy aplikację
                pygame.quit()
                quit()
        screen.fill(CZARNY)
        pygame.display.flip()
        clock.tick(30) # Nie potrzebujemy wysokiego FPS, gdy tylko czekamy

if __name__ == '__main__':
    pygame.init()
    szerokosc_ekranu, wysokosc_ekranu = 2400, 1400
    screen = pygame.display.set_mode((szerokosc_ekranu, wysokosc_ekranu))
    clock = pygame.time.Clock()
    run_scene8(screen, clock, szerokosc_ekranu, wysokosc_ekranu)
    pygame.quit()
    quit()