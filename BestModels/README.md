# BestModels

[Zobacz rankingi bestAiaI](https://bestaiai.github.io/bestAiaI/#rank) · [Dane z 12 grudnia 2026](2026-12-12.json) · [Obliczenia](calculate.py)

## Wydanie z 12 grudnia 2026

| Zastosowanie | 1. miejsce | 2. miejsce | 3. miejsce |
|---|---|---|---|
| Tworzenie aplikacji | Claude Fable 5.2 | Claude Opus 5.5 | GPT-6.2 Astra |
| Inżynieria oprogramowania | Claude Fable 5.2 | Claude Opus 5.5 | Gemini 4 Neon |
| Automatyzacja zadań bestAiaI | Claude Fable 5.2 | Gemini 4 Neon | Gemini 4 Carbon |

W kategorii **Jakość do ceny** brakuje porównywalnych opinii o kosztach udanego zadania dla dziesięciu modeli. Cena wpływa wyłącznie na tę kategorię.

## Jak odtworzyć wynik

W katalogu głównym repozytorium uruchom `python3 BestModels/calculate.py BestModels/2026-12-12.json`. Wystarcza standardowa biblioteka Pythona 3. Skrypt odtwarza TOP 10 z zapisanej próby bez połączenia z siecią. Kolejne wydania mogą zmieniać zakres modeli i testów.

## Metoda

1. Dla każdej kategorii wymagamy co najmniej czterech niezależnych źródeł i dziesięciu zakwalifikowanych modeli. Powtórzenie badania przez agregator liczymy tylko raz.
2. Model musi wystąpić w co najmniej 75% źródeł, w tym przynajmniej raz w pomiarach i raz w ocenach użytkowników. Zapis 3/4 oznacza trzy dostępne wyniki z czterech. Brak wyniku pomijamy. Nie dodajemy punktów za markę.
3. W każdym źródle liczymy procent pokonanych rywali wśród zakwalifikowanych modeli obecnych w danym teście. Remis z rywalem daje pół wygranej. Źródła w obrębie jednej grupy mają równą wagę.
4. Wynik to **75% średniej pomiarów i 25% średniej opinii użytkowników**. Zaokrąglamy na końcu do jednego miejsca po przecinku. Modele z takim samym wynikiem dzielą miejsce. Wynik opisuje względną pozycję w grupie.
5. Plik JSON zawiera dane modeli zakwalifikowanych do obliczeń, adresy źródeł, daty i opis przeliczeń. Dane w polu scores mają kierunek „więcej znaczy lepiej”. Testy dotyczą różnych konfiguracji. Niektóre źródła udostępniły tylko pierwsze pozycje.

## Jak czytać wyniki

GPT-6.3 Astra nie ma wymaganych ocen użytkowników w analizowanej próbie. W WebDev ma tylko ocenę automatyczną. Brak miejsca nie oznacza słabego wyniku. Pomiary i opinie pochodzą z różnych środowisk. Przy 3/4 jeden pomiar może decydować o całej części technicznej, jak u GPT-6.2 Astra i Neona w tworzeniu aplikacji. Przy uwzględnieniu wyłącznie pełnych danych DuelLab zmienia się kolejność za liderem. W każdym możliwym przeliczeniu bez jednego źródła w stałej grupie prowadzi Fable 5.2. Bez głosów Arena w inżynierii i automatyzacjach brakuje składowej użytkowników. Testy programistyczne nie mierzą bezpośrednio projektowania architektury.

W tworzeniu aplikacji uwzględniamy odtwarzanie programów, pisanie logiki gry i głosowania nad interfejsami. W pozostałych dwóch tabelach opinie pochodzą z [odpowiedzi użytkowników Arena o ukończeniu zadania](https://arena.ai/resources/agent-arena-signals). Dane FrontierCode-AA odczytano również przez [BenchLeader](https://www.benchleader.com/benchmarks/aa_frontiercode_20).

[Powrót do oryginalnego projektu bestAiaI](https://github.com/bestAiaI/bestAiaI)
