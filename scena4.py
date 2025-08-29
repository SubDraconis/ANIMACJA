# Plik: scene4.py (Wersja 100% Offline)

import pygame
import time
import random
import math

# --- Konfiguracja ---
CZARNY = (0, 0, 0)
KOLOR_TEKSTU = (0, 255, 0)
KOLOR_NAGLOWKA = (0, 180, 0)
KOLOR_LINII = (0, 100, 0)

def run_scene4(screen, clock, szerokosc_ekranu, wysokosc_ekranu):
    """Główna funkcja uruchamiająca animację dla Sceny 4."""
    
    font_naglowek_glowny = pygame.font.Font("cour.ttf", 70)
    font_naglowek_sceny = pygame.font.Font("cour.ttf", 90)
    font_mapy = pygame.font.Font("cour.ttf", 36)
    font_api = pygame.font.Font("cour.ttf", 42)

    pow_naglowek_glowny = font_naglowek_glowny.render("Python: Siła, Elastyczność i Możliwości", True, KOLOR_NAGLOWKA)
    rect_naglowek_glowny = pow_naglowek_glowny.get_rect(center=(szerokosc_ekranu / 2, 80))

    pow_naglowek_sceny = font_naglowek_sceny.render("Jeden Język, Wiele Zastosowań", True, KOLOR_TEKSTU)
    rect_naglowek_sceny = pow_naglowek_sceny.get_rect(center=(szerokosc_ekranu / 2, 200))
    
    centrum_x, centrum_y = szerokosc_ekranu / 2, wysokosc_ekranu / 2 + 50
    promien = min(szerokosc_ekranu, wysokosc_ekranu) // 4
    
    dziedziny = [
        {"nazwa": "Web Development", "ikona": "</>", "kat": 150, "api": True},
        {"nazwa": "Analiza Danych & AI", "ikona": "[?]", "kat": 225},
        {"nazwa": "Automatyzacja", "ikona": "{...}", "kat": 315},
        {"nazwa": "Tworzenie Gier", "ikona": "oOo", "kat": 30},
    ]

    # --- Faza 1: Animacja linii ---
    dlugosc_linii = 0
    while dlugosc_linii < promien:
        for event in pygame.event.get():
            if event.type == pygame.QUIT or (event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE):
                pygame.quit(), quit()
        
        dlugosc_linii += promien // 35
        
        screen.fill(CZARNY)
        screen.blit(pow_naglowek_glowny, rect_naglowek_glowny)
        screen.blit(pow_naglowek_sceny, rect_naglowek_sceny)
        pygame.draw.circle(screen, KOLOR_TEKSTU, (int(centrum_x), int(centrum_y)), 10)
        
        for d in dziedziny:
            kat_rad = math.radians(d["kat"])
            koniec_x = centrum_x + dlugosc_linii * math.cos(kat_rad)
            koniec_y = centrum_y + dlugosc_linii * math.sin(kat_rad)
            pygame.draw.line(screen, KOLOR_LINII, (centrum_x, centrum_y), (koniec_x, koniec_y), 2)
            
        pygame.display.flip()
        clock.tick(60)
        
    # --- Faza 2: Pojawienie się tekstów i SYMULACJA API ---
    alpha = 0
    api_start_time = 0
    api_simulation_started = False
    github_repos = None
    licznik_api = 0

    uruchomiony = True
    while uruchomiony:
        for event in pygame.event.get():
            if event.type == pygame.QUIT or (event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE):
                pygame.quit(), quit()
        
        screen.fill(CZARNY)
        screen.blit(pow_naglowek_glowny, rect_naglowek_glowny)
        screen.blit(pow_naglowek_sceny, rect_naglowek_sceny)
        
        if alpha < 255:
            alpha = min(255, alpha + 8)
        
        for d in dziedziny:
            kat_rad = math.radians(d["kat"])
            koniec_x = centrum_x + promien * math.cos(kat_rad)
            koniec_y = centrum_y + promien * math.sin(kat_rad)
            pygame.draw.line(screen, KOLOR_LINII, (centrum_x, centrum_y), (koniec_x, koniec_y), 2)
            
            pow_nazwa = font_mapy.render(d["nazwa"], True, KOLOR_TEKSTU)
            pow_ikona = font_mapy.render(d["ikona"], True, KOLOR_TEKSTU)
            pow_nazwa.set_alpha(alpha)
            pow_ikona.set_alpha(alpha)

            rect_nazwa = pow_nazwa.get_rect(center=(koniec_x, koniec_y + 40))
            rect_ikona = pow_ikona.get_rect(center=(koniec_x, koniec_y - 20))
            screen.blit(pow_nazwa, rect_nazwa)
            screen.blit(pow_ikona, rect_ikona)

            if alpha >= 255 and d.get("api") and not api_simulation_started:
                api_simulation_started = True
                api_start_time = pygame.time.get_ticks()

        if api_simulation_started:
            elapsed_time = pygame.time.get_ticks() - api_start_time
            if github_repos is None:
                kropki = "." * (int(elapsed_time / 500) % 4)
                api_text = font_api.render(f"Pobieranie danych{kropki}", True, KOLOR_TEKSTU)
                rect_api = api_text.get_rect(center=(szerokosc_ekranu / 2, wysokosc_ekranu - 100))
                screen.blit(api_text, rect_api)
                if elapsed_time > 2000:
                    github_repos = 24718921
            else:
                if licznik_api < github_repos:
                    licznik_api += 500000 + random.randint(0, 500000)
                    licznik_api = min(licznik_api, github_repos)
                
                api_text = font_api.render(f"Repozytoria na GitHub: {licznik_api:,}".replace(",", " "), True, KOLOR_TEKSTU)
                rect_api = api_text.get_rect(center=(szerokosc_ekranu / 2, wysokosc_ekranu - 100))
                screen.blit(api_text, rect_api)
                
                if licznik_api == github_repos:
                    uruchomiony = False

        pygame.display.flip()
        clock.tick(60)

    screen.fill(CZARNY)
    pygame.display.flip()
    time.sleep(2)

if __name__ == '__main__':
    pygame.init()
    info = pygame.display.Info()
    szerokosc_ekranu = int(info.current_w * 0.8)
    wysokosc_ekranu = int(info.current_h * 0.8)
    screen = pygame.display.set_mode((szerokosc_ekranu, wysokosc_ekranu))
    clock = pygame.time.Clock()
    run_scene4(screen, clock, szerokosc_ekranu, wysokosc_ekranu)
    pygame.quit()
    quit()