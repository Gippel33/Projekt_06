## **TESTOVÁNÍ WEBOVÉ STRÁNKY**
## **Popis**
Tento projekt obsahuje tři automatizované testy webové stránky `www.hrej.cz`.
- První test hledá kontaktní e-email na provozovatele webové stránky.
- Druhý test hledá článek o hře GTA 6 na PS5 a v něm určitou větu.
- Třetí test hledá profil hry Ghost of Yotei.
## **Použité technologie a knihovny**
- Python 3.11.3
- pytest
- playwright
## **Instalace knihoven**
- Vytvoř nové virtuální prostředí.
- Nainstaluj potřebné knihovny:
```bash
$ pip install -r requirements.txt
```
## **Použití/spuštění**
- Otevři soubor `test_page.py`.
- Aktivuj virtuální prostředí.
- Spusť testování příkazem: 
```bash
$ pytest test_page.py
```