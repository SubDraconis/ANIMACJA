import pygame
import time
import string
from gtts import gTTS
import os

# --- Konfiguracja ---
SZEROKOSC_EKRANU = 2400
WYSOKOSC_EKRANU = 1400
FPS = 60

# Kolory
CZARNY = (0, 0, 0)
KOLORTEKST = (0, 255, 0)

# Ustawienia animacji
TEKST_DOCELOWY = "Witajcie w Pythonie"
ALFABET = " " + string.ascii_uppercase + string.digits + string.punctuation
PELNE_OBROTY_ALFABETU = 2
PREDKOSC_ZMIANY_LITER = 0.0001

# Ustawienia głosu
TEKST_GLOSOWY = "Inicjalizacja systemu. Uruchamianie prezentacji."
PLIK_AUDIO = "intro.mp3"

def przygotuj_glos():
    """Generuje plik audio z głosem, jeśli nie istnieje."""
    if not os.path.exists(PLIK_AUDIO):
        print(f"Generowanie pliku audio: {PLIK_AUDIO}...")
        tts = gTTS(TEKST_GLOSOWY, lang='pl')
        tts.save(PLIK_AUDIO)
        print("Plik audio gotowy.")

def animate_text(ekran, font):
    """Główna funkcja odpowiedzialna za animację tekstu."""
    odkryty_tekst = ""
    
    try:
        key_sound = pygame.mixer.Sound('button-press.wav')
    except:
        key_sound = None

    for i in range(len(TEKST_DOCELOWY)):
        docelowa_litera = TEKST_DOCELOWY[i].upper()
        
        if docelowa_litera not in ALFABET:
            odkryty_tekst += TEKST_DOCELOWY[i]
            continue
            
        indeks_docelowy = ALFABET.find(docelowa_litera)
        
        for j in range((len(ALFABET) * PELNE_OBROTY_ALFABETU) + indeks_docelowy + 1):
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    quit()

            aktualna_litera = ALFABET[j % len(ALFABET)]
            
            ekran.fill(CZARNY)
            tekst_do_narysowania = odkryty_tekst + aktualna_litera
            
            powierzchnia_tekstu = font.render(tekst_do_narysowania, True, KOLORTEKST)
            prostokat_tekstu = powierzchnia_tekstu.get_rect(center=(SZEROKOSC_EKRANU / 2, WYSOKOSC_EKRANU / 2))
            ekran.blit(powierzchnia_tekstu, prostokat_tekstu)
            
            pygame.display.flip()
            time.sleep(PREDKOSC_ZMIANY_LITER)

        odkryty_tekst += TEKST_DOCELOWY[i]
        if key_sound:
            key_sound.play()

def run_scene1(screen, clock, szerokosc_ekranu, wysokosc_ekranu):
    """Główna funkcja programu."""
    przygotuj_glos()
    font = pygame.font.Font("cour.ttf", 90)
    tekst = font.render("Twój tekst", True, (255, 255, 255))
    tekst_rect = tekst.get_rect(center=(szerokosc_ekranu // 2, wysokosc_ekranu // 2))
    screen.blit(tekst, tekst_rect)
    pygame.display.flip()
    pygame.mixer.music.load(PLIK_AUDIO)
    pygame.mixer.music.play()
    animate_text(screen, font)

    uruchomiony = True
    while uruchomiony:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                uruchomiony = False

        # Upewnij się, że finalny tekst jest wciąż na ekranie
        screen.fill(CZARNY)
        powierzchnia_tekstu = font.render(TEKST_DOCELOWY, True, KOLORTEKST)
        prostokat_tekstu = powierzchnia_tekstu.get_rect(center=(SZEROKOSC_EKRANU / 2, WYSOKOSC_EKRANU / 2))
        screen.blit(powierzchnia_tekstu, prostokat_tekstu)
        pygame.display.flip()

        clock.tick(FPS)

    #pygame.quit()
    #quit()

if __name__ == '__main__':
    run_scene1()