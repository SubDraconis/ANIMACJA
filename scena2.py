import pygame
import time
import random

# --- Konfiguracja ---
CZARNY = (0, 0, 0)
KOLOR_TEKSTU = (255, 255, 255)

class Particle:
    """
    Klasa reprezentująca pojedynczą cząsteczkę (piksel)
    dla efektu rozpadu napisu.
    """
    def __init__(self, x, y, color):
        self.x = x
        self.y = y
        self.color = color
        # Losowa prędkość i kierunek dla bardziej naturalnego efektu
        self.vx = random.uniform(-2.5, 2.5)
        self.vy = random.uniform(-3.5, 1.5)
        self.lifespan = 60 # Czas życia cząsteczki (w klatkach)

    def update(self):
        """Aktualizuje pozycję i czas życia cząsteczki."""
        self.x += self.vx
        self.y += self.vy
        self.vy += 0.1 # Prosty efekt grawitacji
        self.lifespan -= 1

    def draw(self, screen):
        """Rysuje cząsteczkę na ekranie."""
        # Zmniejszamy rozmiar cząsteczki w miarę upływu jej życia
        size = max(1, int(self.lifespan / 15))
        pygame.draw.rect(screen, self.color, (self.x, self.y, size, size))

def run_scene2(screen, clock, szerokosc_ekranu, wysokosc_ekranu):
    """Główna funkcja uruchamiająca animację dla Sceny 2."""
    font_duzy = pygame.font.Font("cour.ttf", 120)
    font_maly = pygame.font.Font("cour.ttf", 70)

    tekst_witajcie = "Witajcie w "
    tekst_pythonie = "Pythonie"
    tekst_python = "Python"
    tekst_podtytul = "Siła, Elastyczność i Możliwości"

    # Przygotowanie powierzchni z tekstami (renderowanie)
    pow_witajcie = font_duzy.render(tekst_witajcie, True, KOLOR_TEKSTU)
    pow_pythonie = font_duzy.render(tekst_pythonie, True, KOLOR_TEKSTU)
    pow_python = font_duzy.render(tekst_python, True, KOLOR_TEKSTU)

    # Wyśrodkowanie całości napisu "Witajcie w Pythonie"
    laczna_szerokosc = pow_witajcie.get_width() + pow_pythonie.get_width()
    start_x_witajcie = (szerokosc_ekranu - laczna_szerokosc) / 2
    start_x_pythonie = start_x_witajcie + pow_witajcie.get_width()
    pos_y = (wysokosc_ekranu / 2) - 100 # Podniesione lekko w górę

    # --- Faza 1: Przesunięcie napisu "Witajcie w" ---
    pos_x_witajcie_biezacy = start_x_witajcie
    while pos_x_witajcie_biezacy > -pow_witajcie.get_width():
        for event in pygame.event.get():
            if event.type == pygame.QUIT or (event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE):
                pygame.quit(), quit()
        
        pos_x_witajcie_biezacy -= 20
        
        screen.fill(CZARNY)
        screen.blit(pow_witajcie, (pos_x_witajcie_biezacy, pos_y))
        screen.blit(pow_pythonie, (start_x_pythonie, pos_y))
        pygame.display.flip()
        clock.tick(60)

    # --- Faza 2: Rozpad liter "-ie" ---
    particles = []
    # Pozycja liter "ie" (szacowana)
    pos_x_ie = start_x_pythonie + pow_python.get_width()
    # Stwórz cząsteczki w miejscu liter "ie"
    for _ in range(200): # Zwiększona liczba cząsteczek dla lepszego efektu
        particles.append(Particle(pos_x_ie + random.randint(-15, 60), pos_y + random.randint(0, 100), KOLOR_TEKSTU))

    while particles:
        for event in pygame.event.get():
            if event.type == pygame.QUIT or (event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE):
                pygame.quit(), quit()

        screen.fill(CZARNY)
        screen.blit(pow_python, (start_x_pythonie, pos_y))
        
        for p in particles:
            p.update(), p.draw(screen)
        
        particles = [p for p in particles if p.lifespan > 0]
        
        pygame.display.flip()
        clock.tick(60)
        
    # --- Faza 3: Pojawienie się podtytułu ---
    alpha = 0 # Przezroczystość
    pow_podtytul = font_maly.render(tekst_podtytul, True, KOLOR_TEKSTU)
    pow_python_z_dwukropkiem = font_duzy.render("Python:", True, KOLOR_TEKSTU)
    
    while alpha < 255:
        for event in pygame.event.get():
            if event.type == pygame.QUIT or (event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE):
                pygame.quit(), quit()
                
        alpha = min(255, alpha + 4)
        
        screen.fill(CZARNY)
        screen.blit(pow_python_z_dwukropkiem, (start_x_pythonie, pos_y))
        
        pow_podtytul.set_alpha(alpha)
        rect_podtytul = pow_podtytul.get_rect(center=(szerokosc_ekranu / 2, pos_y + 150))
        screen.blit(pow_podtytul, rect_podtytul)
        
        pygame.display.flip()
        clock.tick(60)
    
    time.sleep(2) # Chwila pauzy na gotowym napisie

# Ta część pozwala na samodzielne testowanie Sceny 2
if __name__ == '__main__':
    pygame.init()
    info = pygame.display.Info()
    szerokosc_ekranu = int(info.current_w * 0.8)
    wysokosc_ekranu = int(info.current_h * 0.8)
    screen = pygame.display.set_mode((szerokosc_ekranu, wysokosc_ekranu))
    clock = pygame.time.Clock()
    
    # Symulacja stanu po Scenie 1
    font_sceny1 = pygame.font.Font("cour.ttf", 120)
    tekst_pocz = font_sceny1.render("Witajcie w Pythonie", True, KOLOR_TEKSTU)
    rect_pocz = tekst_pocz.get_rect(center=(szerokosc_ekranu / 2, wysokosc_ekranu / 2 - 100))
    screen.fill(CZARNY)
    screen.blit(tekst_pocz, rect_pocz)
    pygame.display.flip()
    time.sleep(1) # Czekamy chwilę na tym napisie

    # Uruchomienie animacji Sceny 2
    run_scene2(screen, clock, szerokosc_ekranu, wysokosc_ekranu)

    pygame.quit()
    quit()