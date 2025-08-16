# Plik: scene3.py

import pygame
import time
import random

# --- Konfiguracja ---
CZARNY = (0, 0, 0)
KOLOR_TEKSTU = (255, 255, 255)
KOLOR_NAGLOWKA = (180, 180, 180) # Lekko ciemniejszy zielony dla nagłówków

class FallingLetter:
    """Klasa reprezentująca pojedynczą spadającą literę."""
    def __init__(self, char, target_x, target_y, font):
        self.char = char
        self.font = font
        self.target_x = target_x
        self.target_y = target_y
        
        # Startuj losowo nad ekranem
        self.x = target_x
        self.y = random.randint(-400, -50)
        self.speed = random.uniform(5, 12)
        self.landed = False

    def update(self):
        """Aktualizuje pozycję litery, symulując jej opadanie."""
        if not self.landed:
            self.y += self.speed
            # "Hamowanie" w miarę zbliżania się do celu
            if self.y > self.target_y - 20:
                self.speed *= 0.85
            # Lądowanie
            if self.y >= self.target_y:
                self.y = self.target_y
                self.landed = True

    def draw(self, screen):
        """Rysuje literę na ekranie."""
        text_surface = self.font.render(self.char, True, KOLOR_TEKSTU)
        screen.blit(text_surface, (self.x, self.y))

def prepare_letters(text_lines, start_y, font, screen_width):
    """Przygotowuje listę obiektów FallingLetter dla całego bloku tekstu."""
    all_letters = []
    current_y = start_y
    for line in text_lines:
        # Wyśrodkowanie linii tekstu
        total_width = font.size(line)[0]
        current_x = (screen_width - total_width) / 2
        for char in line:
            if char != ' ':
                all_letters.append(FallingLetter(char, current_x, current_y, font))
            current_x += font.size(char)[0]
        current_y += font.get_height() + 10 # Odstęp między liniami
    return all_letters

def run_scene3(screen, clock):
    """Główna funkcja uruchamiająca animację dla Sceny 3."""
    font_naglowek_glowny = pygame.font.Font("cour.ttf", 70)
    font_naglowek_sceny = pygame.font.Font("cour.ttf", 90)
    font_tekst = pygame.font.Font("cour.ttf", 48)

    SZEROKOSC_EKRANU, WYSOKOSC_EKRANU = 2400, 1400

    # --- Przygotowanie treści ---
    # Nagłówek główny (przeniesiony ze Sceny 2)
    pow_naglowek_glowny = font_naglowek_glowny.render("Python: Siła, Elastyczność i Możliwości", True, KOLOR_NAGLOWKA)
    rect_naglowek_glowny = pow_naglowek_glowny.get_rect(center=(SZEROKOSC_EKRANU / 2, 80))

    # Tytuł tej sceny
    pow_naglowek_sceny = font_naglowek_sceny.render("Potęga i Prostota", True, KOLOR_TEKSTU)
    rect_naglowek_sceny = pow_naglowek_sceny.get_rect(center=(SZEROKOSC_EKRANU / 2, 200))
    
    # Teksty do animacji
    teksty_lewe = [
        "Ogromne możliwości:",
        "Używany przez Google, Netflix, NASA.",
        "AI, Analiza Danych, Web, Automatyzacja."
    ]
    teksty_prawe = [
        "Niski próg wejścia:",
        "Składnia czytelna jak język angielski.",
        "Idealny język na start."
    ]

    # Stworzenie obiektów liter do animacji
    litery_lewe = prepare_letters(teksty_lewe, 400, font_tekst, SZEROKOSC_EKRANU / 2)
    litery_prawe = prepare_letters(teksty_prawe, 400, font_tekst, SZEROKOSC_EKRANU + (SZEROKOSC_EKRANU / 2))
    
    wszystkie_litery = litery_lewe + litery_prawe
    random.shuffle(wszystkie_litery) # Mieszamy, aby spadały w losowej kolejności

    # --- Główna pętla animacji ---
    uruchomiony = True
    while uruchomiony:
        for event in pygame.event.get():
            if event.type == pygame.QUIT or (event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE):
                pygame.quit(), quit()
        
        # Rysowanie tła i statycznych elementów
        screen.fill(CZARNY)
        screen.blit(pow_naglowek_glowny, rect_naglowek_glowny)
        screen.blit(pow_naglowek_sceny, rect_naglowek_sceny)
        
        # Aktualizacja i rysowanie każdej litery
        wszystkie_wyladowaly = True
        for litera in wszystkie_litery:
            litera.update()
            litera.draw(screen)
            if not litera.landed:
                wszystkie_wyladowaly = False

        pygame.display.flip()
        
        # Zakończ scenę, gdy wszystkie litery wylądują
        if wszystkie_wyladowaly:
            uruchomiony = False

        clock.tick(60)
        
    time.sleep(2) # Chwila pauzy na gotowym ekranie

# Ta część pozwala na samodzielne testowanie Sceny 3
if __name__ == '__main__':
    pygame.init()
    screen = pygame.display.set_mode((2400, 1400))
    clock = pygame.time.Clock()
    run_scene3(screen, clock)
    pygame.quit()
    quit()