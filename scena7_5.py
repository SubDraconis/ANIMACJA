import pygame
import time
import qrcode
import os

CZARNY = (0, 0, 0)
KOLOR_TEKSTU = (255, 255, 255) # Zmieniłem na biały, jak w Twoim pliku
KOLOR_NAGLOWKA = (200, 200, 200)
KOLOR_QR_FILL = (0, 255, 0) # Zielony dla kodu QR
GITHUB_URL = "https://github.com/SubDraconis/ANIMACJA" 
QR_CODE_FILE = "qr_code.png"

def generate_qr_code():
    """Generuje obraz z kodem QR, jeśli nie istnieje."""
    if not os.path.exists(QR_CODE_FILE):
        print("Generowanie kodu QR...")
        qr = qrcode.QRCode(version=1, box_size=10, border=5)
        qr.add_data(GITHUB_URL)
        qr.make(fit=True)
        img = qr.make_image(fill_color=KOLOR_QR_FILL, back_color="black")
        img.save(QR_CODE_FILE)
        print("Kod QR gotowy.")

def load_code_text():
    """Wczytuje zawartość wszystkich plików .py do jednego tekstu i liczy linie."""
    code_text = ""
    total_lines = 0
    # Upewnij się, że lista plików jest poprawna dla Twojego projektu
    files_to_read = ['main.py', 'scena1.py', 'scena2.py', 'scena3.py', 'scena4_offline.py', 'scena5.py', 'scena6.py', 'scena7.py', 'scena7_5.py', 'scena8.py', 'scena9.py']
    for filename in files_to_read:
        code_text += f"# --- Plik: {filename} ---\n\n"
        try:
            with open(filename, 'r', encoding='utf-8') as f:
                lines = f.readlines()
                total_lines += len(lines)
                code_text += "".join(lines)
            code_text += "\n\n"
        except FileNotFoundError:
            code_text += f"# Błąd: Nie znaleziono pliku {filename}\n\n"
    return code_text, total_lines

def run_scene7_5(screen, clock, SZEROKOSC_EKRANU, WYSOKOSC_EKRANU):
    generate_qr_code()
    
    font_naglowek_glowny = pygame.font.Font("cour.ttf", 70)
    font_naglowek_sceny = pygame.font.Font("cour.ttf", 90)
    font_info = pygame.font.Font("cour.ttf", 42)
    font_kodu = pygame.font.Font("cour.ttf", 18)

    pow_naglowek_glowny = font_naglowek_glowny.render("Python: Siła, Elastyczność i Możliwości", True, KOLOR_NAGLOWKA)
    rect_naglowek_glowny = pow_naglowek_glowny.get_rect(center=(SZEROKOSC_EKRANU / 2, 80))
    
    pow_naglowek_sceny = font_naglowek_sceny.render("Za Kulisami: Kod tej Prezentacji", True, KOLOR_TEKSTU)
    rect_naglowek_sceny = pow_naglowek_sceny.get_rect(center=(SZEROKOSC_EKRANU / 2, 200))

    # Przygotowanie przewijanego tekstu kodu
    kod_do_przewijania, ilosc_linii = load_code_text()
    linie_kodu = kod_do_przewijania.split('\n')
    wysokosc_linii = font_kodu.get_height()
    
    pow_kodu = pygame.Surface((SZEROKOSC_EKRANU, len(linie_kodu) * wysokosc_linii))
    pow_kodu.fill(CZARNY)
    for i, linia in enumerate(linie_kodu):
        pow_linii = font_kodu.render(linia, True, KOLOR_NAGLOWKA)
        rect_linii = pow_linii.get_rect(centerx=SZEROKOSC_EKRANU / 2, top=i * wysokosc_linii)
        pow_kodu.blit(pow_linii, rect_linii)

    # Animacja przewijania
    scroll_y = WYSOKOSC_EKRANU
    while scroll_y > -pow_kodu.get_height():
        for event in pygame.event.get():
            if event.type == pygame.QUIT or (event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE):
                pygame.quit(), quit()
        
        scroll_y -= 2
        screen.fill(CZARNY)
        screen.blit(pow_kodu, (0, scroll_y))
        screen.blit(pow_naglowek_glowny, rect_naglowek_glowny)
        screen.blit(pow_naglowek_sceny, rect_naglowek_sceny)
        pygame.display.flip()
        clock.tick(60)

    # --- NOWA SEKCJA: Pokazanie kodu QR i informacji ---
    qr_img = pygame.image.load(QR_CODE_FILE)
    qr_img = pygame.transform.scale(qr_img, (400, 400))
    # Pozycja kodu QR po lewej stronie
    rect_qr = qr_img.get_rect(center=(SZEROKOSC_EKRANU / 4, WYSOKOSC_EKRANU / 2 + 100))
    
    # Przygotowanie tekstu z informacjami
    info_texts = [
        "Statystyki Projektu:",
        "",
        f"- Linie kodu: {ilosc_linii}",
        "- Czas pracy: Około 2 godziny",
        "- Biblioteki: pygame, gTTS, qrcode, turtle"
    ]
    info_surfaces = [font_info.render(text, True, KOLOR_TEKSTU) for text in info_texts]
    
    # Animacja pojawiania się (fade-in) końcowego ekranu
    for alpha in range(0, 256, 5):
        screen.fill(CZARNY)
        screen.blit(pow_naglowek_glowny, rect_naglowek_glowny)
        screen.blit(pow_naglowek_sceny, rect_naglowek_sceny)
        
        # Kod QR
        qr_img.set_alpha(alpha)
        screen.blit(qr_img, rect_qr)
        
        # Informacje po prawej
        start_y_info = WYSOKOSC_EKRANU / 2 - 50
        for i, surf in enumerate(info_surfaces):
            surf.set_alpha(alpha)
            # Pozycjonowanie tekstu na prawo od środka
            rect_info = surf.get_rect(midleft=(SZEROKOSC_EKRANU / 2 + 100, start_y_info + i * 60))
            screen.blit(surf, rect_info)

        pygame.display.flip()
        clock.tick(60)
        
    time.sleep(5)

if __name__ == '__main__':
    pygame.init()
    # Używam Twojej rozdzielczości testowej
    szerokosc_ekranu, wysokosc_ekranu = 2400, 1400
    screen = pygame.display.set_mode((szerokosc_ekranu, wysokosc_ekranu))
    clock = pygame.time.Clock()
    run_scene7_5(screen, clock, szerokosc_ekranu, wysokosc_ekranu)
    pygame.quit()
    quit()