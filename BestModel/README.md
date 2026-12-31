# bestModel

[Aktualne rankingi](https://bestaiai.github.io/bestAiaI/bestmodel.html#rank) · [Ceny i pakiety TOP 3 dla osób indywidualnych w Polsce](https://bestaiai.github.io/bestAiaI/bestmodel.html#pakiety) · [Metodyka na stronie](https://bestaiai.github.io/bestAiaI/bestmodel.html#metodyka)

O medalach narzędzi decydują cztery zestawienia — tworzenie aplikacji, inżynieria oprogramowania, automatyzacja i oszczędność. Piąte zestawienie, [Opinie i popularność](https://bestaiai.github.io/bestAiaI/bestmodel.html#rank-popularity), pokazuje użycie modeli w OpenRouter i doświadczenia opisane na Reddicie. Nie wpływa na medale. Koszt API w rankingu oszczędności i cena miesięcznego abonamentu to osobne miary.

Archiwum obliczeń — [Dane z 12 grudnia 2026](2026-12-12.json) · [Obliczenia](calculate.py)

Na [stronie głównej](https://bestaiai.github.io/bestAiaI/#rank) znajdziesz TOP 3 narzędzi i pięciu kategorii. Kliknij kartę, żeby przejść do pełnej tabeli na podstronie bestModel.

**Jak czytać daty?** Data przeglądu mówi, kiedy sprawdziliśmy źródła. Przy aktualizacji częściowej poszczególne tabele mogą zawierać pomiary z różnych dni. Sprawdź datę przy wybranej kategorii oraz oznaczenia brakujących danych i szacunków. W [Oszczędności](https://bestaiai.github.io/bestAiaI/bestmodel.html#rank-value) pokazujemy również modele spoza pierwszej dziesiątki automatyzacji, jeśli mamy pomiar i cenę API.

## Z jakich rankingów korzystamy i kto je przygotowuje?

W każdej z trzech kategorii jakości 75% punktów pochodzi z testów, a 25% z głosów lub zachowań użytkowników. Najpierw sprawdzamy, jaki procent rywali model pokonał w danym zestawieniu. Remis liczymy jako pół wygranej. Następnie uśredniamy wyniki osobno dla testów i opinii, po czym stosujemy wagi 75% i 25%.

### Tworzenie aplikacji

**Testy.** Vals AI w [ProgramBench](https://vals-ai.com/benchmarks/programbench) sprawdza, czy odtworzony program przechodzi testy. DuelLab w [GameBench 2](https://benchmarks.duellab.org/track-intensive) ocenia tworzenie gier w wariancie Intensive.

**Opinie.** W [WebDev](https://arena.ai/leaderboard/code/webdev) użytkownicy Arena głosują na aplikacje. Intelligence w [Website Frontend Agentic](https://intelligence.ai/leaderboard/code/webapps) porządkuje interfejsy React według ocen użytkowników w systemie Elo.

### Inżynieria oprogramowania

**Testy.** Scale AI publikuje ogólny wynik zadań inżynierskich w [SWE Atlas](https://labs.scale.com/leaderboard/swe-atlas?tab=overall). Vals AI w [Terminal-Bench 4.1](https://vals-ai.com/benchmarks/terminal-bench-4-1) podaje odsetek zaliczonych zadań w terminalu. [Artificial Analysis](https://artificialanalysis.ai/evaluations/frontiercode-2-0) w FrontierCode-AA 2.0 sprawdza zmiany w istniejących repozytoriach. Wyniki konfiguracji odczytujemy z [BenchLeader](https://www.benchleader.com/benchmarks/aa_frontiercode_20).

**Opinie.** Z [Arena · Coding](https://arena.ai/leaderboard/agent/task-feedback?category=code) bierzemy wskaźnik ukończenia zadań programistycznych w sesjach użytkowników. To pośrednia miara doświadczeń użytkowników.

### Automatyzacja zadań

**Testy.** Zapier w [AutomationBench 1.5](https://zapier.com/benchmarks) liczy, jaki odsetek zadań agent wykonał poprawnie we wszystkich pięciu próbach. Zespół [Argo-Bench](https://argo-bench.com/) ocenia analizę danych firmowych. Vals AI w [Excel Modeling 1.1](https://www.vals-ai.com/benchmarks/emb-v1-1) mierzy poprawność modeli w arkuszach Excel.

**Opinie.** Arena analizuje sesje użytkowników. [Work Index](https://arena.ai/leaderboard/agent/work) uwzględnia pracę z narzędziami i kierowanie agentem, a [Task Outcome Index](https://arena.ai/leaderboard/agent/task-feedback) ukończenie zadań i reakcje użytkowników. Oba indeksy pochodzą od jednego wydawcy.

### Oszczędność i wybór narzędzia

**Obliczenia bestAiaI.** Wynik automatyzacji dzielimy przez koszt 40 tys. tokenów wejścia i 10 tys. wyjścia według cenników API firm [Anthropic](https://platform.claude.com/docs/en/models/overview), [OpenAI](https://developers.openai.com/api/docs/pricing) i [Google](https://cloud.google.com/model-garden/pricing). Lider otrzymuje 100 pkt. W rankingu narzędzi sumujemy najlepszy wynik każdej platformy z każdego z czterech TOP 10.

### Porównania poza punktacją

[Epoch AI · ECI](https://epoch.ai/eci?tab=leaderboard) łączy wyniki wielu testów ogólnych możliwości. [OpenRouter](https://openrouter.ai/rankings?view=model) pokazuje zużycie tokenów w ciągu 30 dni. Na [Reddicie](https://bestaiai.github.io/bestAiaI/bestmodel.html#rank-popularity) zespół bestAiaI zbiera opisy konkretnych prób użytkowników z ostatnich 120 dni. Te trzy źródła nie zmieniają punktów ani medali.

## Dodatkowe źródło od 24 grudnia 2026

[Epoch Capabilities Index (ECI)](https://epoch.ai/eci?tab=leaderboard) służy do porównania ogólnych możliwości modeli z wynikami w konkretnych zastosowaniach bestModel.

Przy każdej aktualizacji sprawdź liderów ECI i nowe modele. Porównaj dokładne wersje z liderami trzech kategorii jakości. Zapisz datę odczytu, wyniki, remisy i odnośniki do kart modeli. Gdy brakuje pomiaru, oznacz brak danych. Nowe modele sprawdź w źródłach właściwych dla danej kategorii. ECI łączy wiele testów, więc nie doliczaj go ponownie do punktów, liczby wydawców, pokrycia ani prognoz.

Stan na 24.12.2026 — [GPT-Ada](https://epoch.ai/models/gpt-ada) 177 ECI, [Claude Opus 5.6 i GPT-6.3 Astra](https://epoch.ai/models/claude-opus-5-6) po 175 ECI, Claude Fable 5.2 172 ECI.

## Archiwum · wydanie z 12 grudnia 2026

Poniższe tabele, ceny, przykłady i skrypt dotyczą próby z 12 grudnia. [Sprawdź bieżące wyniki](https://bestaiai.github.io/bestAiaI/bestmodel.html).

Poniższe tabele i instrukcja odtworzenia wyniku dotyczą archiwalnego wydania. Bieżące wyniki i daty aktualizacji znajdziesz na stronie.

| Zastosowanie | 1. miejsce | 2. miejsce | 3. miejsce |
|---|---|---|---|
| Tworzenie aplikacji | Claude Fable 5.2 | Claude Opus 5.5 | GPT-6.2 Astra |
| Inżynieria oprogramowania | Claude Fable 5.2 | Claude Opus 5.5 | Gemini 4 Neon |
| Automatyzacja zadań bestAiaI | Claude Fable 5.2 | Gemini 4 Neon | Gemini 4 Carbon |
| Oszczędność · jakość / cena | Gemini 4 Hydrogen | Gemini 4 Neon | Claude Sonnet 5.5 |

## Z czego warto korzystać?

| Platforma | Aplikacje | Inżynieria | Automatyzacja | Oszczędność | Suma |
|---|---:|---:|---:|---:|---:|
| Claude | 97,7 | 97,5 | 95,8 | 80,5 | **371,5** |
| Gemini | 79,6 | 62,2 | 76,9 | 100,0 | **318,7** |
| ChatGPT | 81,8 | 54,4 | 50,6 | 21,7 | **208,5** |

Warunkiem rekomendacji jest obecność co najmniej jednego modelu w TOP 10 automatyzacji. W każdym z czterech TOP 10 liczymy tylko najlepszy wynik platformy. Remis liczymy raz, a brak modelu w danej dziesiątce daje 0 pkt. Maksymalny wynik to 400 pkt. Automatyzacja wpływa też na oszczędność. Sprawdź dostęp do wybranego modelu i integracji na swoim koncie.

## Jak mierzymy oszczędność

Dla każdego modelu z TOP 10 automatyzacji dzielimy jego wynik przez koszt 40 000 tokenów wejścia i 10 000 wyjścia. Koszt w USD to 0,04 × cena wejścia za milion + 0,01 × cena wyjścia za milion. Najlepszy iloraz otrzymuje 100 pkt, pozostałe proporcjonalnie mniej. Przykładowo Gemini 4 Hydrogen uzyskał 43,8 pkt przy koszcie 0,135 USD, czyli 324,44 pkt/USD.

Używamy standardowych cen tekstowego API z 12.12.2026 bez rabatów, cache i dodatkowych opłat za narzędzia. Wskaźnik nie mierzy kosztu abonamentu ani rzeczywistej liczby prób potrzebnych do ukończenia zadania. Opinie użytkowników są częścią oceny jakości. Stawki pochodzą z cenników [Anthropic](https://platform.claude.com/docs/en/models/overview), [Google](https://ai.google.dev/gemini-api/docs/pricing) i [OpenAI](https://developers.openai.com/api/docs/pricing).

## Jak odtworzyć wynik

W katalogu głównym repozytorium uruchom `python3 BestModel/calculate.py BestModel/2026-12-12.json`. Wystarcza standardowa biblioteka Pythona 3. Skrypt odtwarza TOP 10 z zapisanej próby bez połączenia z siecią. Kolejne wydania mogą zmieniać zakres modeli i testów.

## Metodyka trzech rankingów jakości

1. Dla każdej kategorii wymagamy co najmniej czterech niezależnych źródeł i dziesięciu zakwalifikowanych modeli. Powtórzenie badania przez agregator liczymy tylko raz.
2. Model musi wystąpić w co najmniej 75% źródeł, w tym przynajmniej raz w pomiarach i raz w ocenach użytkowników. Zapis 3/4 oznacza trzy dostępne wyniki z czterech. Brak wyniku pomijamy. Nie dodajemy punktów za markę.
3. W każdym źródle liczymy procent pokonanych rywali wśród zakwalifikowanych modeli obecnych w danym teście. Remis z rywalem daje pół wygranej. Źródła w obrębie jednej grupy mają równą wagę.
4. Wynik to **75% średniej pomiarów i 25% średniej opinii użytkowników**. Zaokrąglamy na końcu do jednego miejsca po przecinku. Modele z takim samym wynikiem dzielą miejsce. Wynik opisuje względną pozycję w grupie.
5. Plik JSON zawiera dane modeli zakwalifikowanych do obliczeń, adresy źródeł, daty i opis przeliczeń. Dane w polu scores mają kierunek „więcej znaczy lepiej”. Testy dotyczą różnych konfiguracji. Niektóre źródła udostępniły tylko pierwsze pozycje.

## Jak czytać wyniki

GPT-6.3 Astra nie ma wymaganych ocen użytkowników w analizowanej próbie. W WebDev ma tylko ocenę automatyczną. Brak miejsca nie oznacza słabego wyniku. Pomiary i opinie pochodzą z różnych środowisk. Przy 3/4 jeden pomiar może decydować o całej części technicznej, jak u GPT-6.2 Astra i Neona w tworzeniu aplikacji. Przy uwzględnieniu wyłącznie pełnych danych DuelLab zmienia się kolejność za liderem. W każdym możliwym przeliczeniu bez jednego źródła w stałej grupie prowadzi Fable 5.2. Bez głosów Arena w inżynierii i automatyzacjach brakuje składowej użytkowników. Testy programistyczne nie mierzą bezpośrednio projektowania architektury.

W tworzeniu aplikacji uwzględniamy odtwarzanie programów, pisanie logiki gry i głosowania nad interfejsami. W pozostałych dwóch tabelach opinie pochodzą z [odpowiedzi użytkowników Arena o ukończeniu zadania](https://arena.ai/resources/agent-arena-signals). Dane FrontierCode-AA odczytano również przez [BenchLeader](https://www.benchleader.com/benchmarks/aa_frontiercode_20).

[Powrót do oryginalnego projektu bestAiaI](https://github.com/bestAiaI/bestAiaI)
