import pygame
import time
from scena1 import run_scene1
from scena2 import run_scene2
from scena3 import run_scene3
from scena4 import run_scene4
from scena5 import run_scene5
from scena6 import run_scene6
from scena7 import run_scene7
from scena7_5 import run_scene7_5
from scena8 import run_scene8

def main():
    """Główna funkcja, która reżyseruje całą prezentację."""
    pygame.init()
    pygame.mixer.init()

    # Pobierz rozmiar ekranu użytkownika
    info = pygame.display.Info()
    szerokosc_ekranu = int(info.current_w * 0.8)
    wysokosc_ekranu = int(info.current_h * 0.8) 
    FPS = 60

    screen = pygame.display.set_mode((szerokosc_ekranu, wysokosc_ekranu))
    pygame.display.set_caption("Prezentacja w Pythonie")
    clock = pygame.time.Clock()

    # --- Uruchamianie scen po kolei ---
    run_scene1(screen, clock, szerokosc_ekranu, wysokosc_ekranu)
    time.sleep(2)
    run_scene2(screen, clock, szerokosc_ekranu, wysokosc_ekranu)
    time.sleep(2)
    run_scene3(screen, clock, szerokosc_ekranu, wysokosc_ekranu)
    time.sleep(2)
    run_scene4(screen, clock, szerokosc_ekranu, wysokosc_ekranu)
    time.sleep(2)
    run_scene5(screen, clock, szerokosc_ekranu, wysokosc_ekranu)
    time.sleep(2)
    run_scene6(screen, clock, szerokosc_ekranu, wysokosc_ekranu)
    time.sleep(2)
    run_scene7(screen, clock, szerokosc_ekranu, wysokosc_ekranu)
    time.sleep(2)
    run_scene7_5(screen, clock, szerokosc_ekranu, wysokosc_ekranu)
    time.sleep(2)
    run_scene8(screen, clock, szerokosc_ekranu, wysokosc_ekranu)
    time.sleep(4)

    print("Część główna prezentacji zakończona.")
    pygame.quit()
    quit()

if __name__ == '__main__':
    main()
