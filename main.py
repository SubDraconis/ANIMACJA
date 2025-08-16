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

# --- Główna konfiguracja ---
SZEROKOSC_EKRANU = 2400
WYSOKOSC_EKRANU = 1400
FPS = 60

def main():
    """Główna funkcja, która reżyseruje całą prezentację."""
    pygame.init()
    pygame.mixer.init()
    
    screen = pygame.display.set_mode((SZEROKOSC_EKRANU, WYSOKOSC_EKRANU))
    pygame.display.set_caption("Prezentacja w Pythonie")
    clock = pygame.time.Clock()

    # --- Uruchamianie scen po kolei ---
    run_scene1(screen, clock)
    time.sleep(2)
    run_scene2(screen, clock)
    time.sleep(2)
    run_scene3(screen, clock)
    time.sleep(2)
    run_scene4(screen, clock)
    time.sleep(2)
    run_scene5(screen, clock)
    time.sleep(2)
    run_scene6(screen, clock)
    time.sleep(2)
    run_scene7(screen, clock)
    time.sleep(2)
    run_scene7_5(screen, clock)
    time.sleep(2)
    run_scene8(screen, clock)
    time.sleep(4)


    print("Część główna prezentacji zakończona.")
    pygame.quit()
    quit()

if __name__ == '__main__':
    main()