# BestJob — wspólne reguły 1.0 i 2.0

Moduły: [BestJob](BESTJOB.md) (producent)  , [BestJobSender](BESTJOB_SENDER.md) (konsument) i [BestJobMonitor](BESTJOB_MONITOR.md) (niezależna kontrola). Każdy wykonuje wyłącznie swój moduł oraz stosuje odpowiednie sekcje wspólne. Obie wersje korzystają z tej samej kolejki. [Diagnostyka](DIAGNOSTYKA.md) definiuje etapy Sendera, telemetrię i raportowanie błędów. Monitor nie wysyła wiadomości. Do czasu kontrolowanego przełączenia istniejące zadanie używa przypiętej [instrukcji zgodności](LEGACY.md), nie uruchamia nowych modułów samoczynnie. Szczegóły migracji: [OBSLUGA.md](OBSLUGA.md).

## Dane

Jednostką pracy jest jeden uczestnik. Stosuj stabilne ID, przypisany adres, wersję programu i lokalny slot. Operator utrzymuje prywatny skoroszyt. Utwórz poniższe zakładki z nagłówkami, jeśli brak odpowiadających im tabel. Przy istniejącej instalacji zapisz mapowanie nazw i zachowaj dane.

| Zakładka | Kolumny lub zakres informacji |
|---|---|
| Konfiguracja | konto nadawcze, strefa IANA, folder, źródło reguł, zatwierdzone sloty producenta/Sendera/Monitora, tryb próbny/aktywny, stan migracji STAGED/ACTIVE |
| Osoby | ID, odbiorca, wersja, zgoda, slot, kryteria twarde, preferencje, wyjątki, źródła CV, poprzednia wysyłka, osobisty skoroszyt |
| Profil i projekty | ID osoby, kategoria, fakt, poziom potwierdzenia, źródło, data, problem, wkład, technologia, rezultat |
| ListaFirm | osoba, firma, strona kariery, status Monitoruj/Propozycja/Wstrzymane, atrakcyjność i powód, ostatnia kontrola |
| Oferty | klucz oferty, firma, rola, tryb, miejsce, płaca i jednostka, wymagania, URL, weryfikacja i data |
| BestJobSenderLog / BestJob — raport działania | prywatne schematy telemetrii według DIAGNOSTYKA.md |
| Wysyłki | osoba, lokalna data, Gmail ID, temat, wariant, klucz oferty, status CV, plik, prompt CV, wybrany wariant |
| Feedback | osoba, ID wiadomości, data, oferta lub temat, fakt lub pytanie, odpowiedź, aktualizacja profilu |
| Aplikacje | osoba, oferta, data wysłania aplikacji, kierunek, typ firmy, etap, data reakcji, wynik, źródło |
| Rozwój | osoba, umiejętność, stan wiedzy, temat, dowód, źródło, następny krok |
| Quiz i rozliczenia | osoba, Gmail ID, czas wysłania, umiejętność, pytanie, opcje, klucz, termin, ID odpowiedzi, wynik, zmiana EXP i poziomu, klucz zdarzenia |
| Karty RPG | osoba, ID karty, typ (rasa/klasa), nazwa fabularna, tagi kompetencji, źródło oferty i etapu, poziom ulepszenia, status (oczekuje/aktywna/odrzucona), data decyzji |
| Decyzje RPG | osoba, ID zdarzenia rekrutacyjnego, zaproponowana karta/ulepszenie, dostępne opcje wyboru, wybór uczestnika, odrzucona karta, data i źródło odpowiedzi |

Przechowuj opcje quizu i klucz w prywatnym rejestrze operatora. Wewnętrzny dokument uwag jest opcjonalny. Kandydat odpowiada na mail. Odczytuj raz reguły, potem wiersze właściwej osoby i nieprzetworzone zmiany. Wspólne mogą być publiczne fakty o ofercie. Ocenę, CV, preferencje i historię prowadź osobno.


## Kontrakt kolejki i odpowiedzialność

Dodaj zakładkę BestJobQueue w istniejącym prywatnym skoroszycie, bez usuwania danych. Kolumny: ID osoby, wersja, docelowa lokalna data raportu, slot Sendera, ID przebiegu, klucz oferty, firma, stanowisko, URL, lokalizacja/tryb, umowa, wymagania, widełki oryginalne, waluta, okres, podstawa brutto/netto/B2B, data źródła i weryfikacji, stan oferty, wynik dopasowania, typ (dopasowana/eksploracyjna/trop), źródło, stan kolejki, ostatni błąd, data aktualizacji. Klucz wiersza: osoba + data raportu + klucz oferty. Dodaj zakładkę BestJobRuns z jednym rekordem na osobę/dzień/slot: ID osoby, data raportu, slot Sendera, ID przebiegu, stan NEW/PARTIAL/READY/ERROR, liczba ofert, ostatni ukończony krok, ostatni błąd, data aktualizacji; stan wysyłki i Gmail ID tylko w Wysyłkach. Zapisuj każdy wynik od razu; wznawiaj bez niszczenia poprzednich. READY nie jest warunkiem wysyłki. Producer i Sender nie nadpisują swoich statusów. Dla każdej osoby i daty stosuj jednego aktywnego wykonawcę danego modułu; jeśli nie można zagwarantować wyłączności wysyłki, nie uruchamiaj równoległych Senderów. Nie używaj historii czatu jako kolejki.

## Wspólne kryteria ofert

Twarde kryteria uczestnika są nadrzędne. Preferencje, kwoty orientacyjne i poziom dopasowania są miękkie, chyba że uczestnik jawnie ustali inaczej. Domyślny cel Sendera: trzy nowe oferty (dwie dopasowane, jedna eksploracyjna, jeśli istnieje). Jawny indywidualny limit uczestnika oraz potwierdzony tryb powitalny mają pierwszeństwo (np. jedna oferta); nie wymuszaj sztucznej różnorodności ani liczby. Deduplikuj oferty według ID, kanonicznego URL, firmy, roli i lokalizacji; kontrola duplikatów maili wyłącznie w Senderze. Raz w tygodniu aktualizuj priorytety kierunków na podstawie aplikacji i rozpoznanych reakcji (pełne okno 14 dni, x/n; mała próba nie uzasadnia wykluczenia kierunku). Zachowaj eksplorację. Rejestruj widełki już przy pierwszej analizie, z datą i źródłem; szacunkowe wynagrodzenie netto licz osobno według aktualnych zasad, z założeniami o umowie, podatkach, składkach i uldze. Brak danych oznacz wprost; nie mieszaj netto faktury B2B z kwotą na rękę.

## Rozwój i wymagania (obie wersje)

**Rejestr wymagań wszystkich przeanalizowanych ofert.** Dla każdej faktycznie otwartej i analizowanej oferty, również gdy nie zostanie zarekomendowana, zapisz prywatnie klucz oferty, datę weryfikacji, źródłowy URL, firmę, stanowisko, miejsce/tryb, wymagane umiejętności i technologie oraz rozróżnienie: wymaganie obowiązkowe, mile widziane, niejednoznaczne. Każde wymaganie wiąż z kanoniczną nazwą umiejętności i oryginalnym sformułowaniem z ogłoszenia. Zachowaj stan aktywności ogłoszenia i możliwość audytu. Nie twórz fikcyjnych wymagań z samej nazwy stanowiska. Deduplikuj tę samą ofertę na wielu portalach; w statystykach licz liczbę różnych ofert, a nie powtórzeń frazy. Gdy brak dostępu do źródła lub zapisu, oznacz ograniczenie.

**Grupowanie i rekomendacja nauki/quizów.** Agreguj wymagania według kanonicznych umiejętności, powiązanych kategorii i rodzin technologii, osobno dla obowiązkowych i dodatkowych. Wskaż częstotliwość w unikatowych ofertach, datę/okno analizy, powiązanie z preferowanymi kierunkami kandydata oraz osobno jego potwierdzony poziom, dowody zawodowe, deklaracje i wyniki quizów. Brak wzmianki w CV oznacza brak dowodu, NIE brak umiejętności. Priorytet mini-quizów: częste w ofertach, na które uczestnik aplikuje, następnie wybranych i pozostałych pasujących + niższy poziom opanowania + przydatność zawodowa. Nie premiuj automatycznie umiejętności już mocnych tylko za ich częstotliwość. Quiz ma sprawdzać przede wszystkim wysoko priorytetowe luki, spośród umiejętności objętych zgodą na naukę lub deklaracją posiadania; dostosuj trudność do rzeczywistego poziomu. Jeżeli nowej umiejętności jeszcze nie ma na karcie, zaproponuj jej dodanie na poziomie 0, zanim trafi do punktowanego quizu. Utrzymuj dotychczasowe zasady EXP, rozliczeń i czterech odpowiedzi. Nie zakładaj doświadczenia zawodowego na podstawie quizu czy kursu.

**Indywidualne preferencje:** mocne kompetencje uczestnika sprawdzaj sporadycznie, wyłącznie przy istotnej zaawansowanej luce; nie publikuj indywidualnych profili.


Nie generuj miniprojektów, ćwiczeń praktycznych, zadań do portfolio ani cyklicznych rekomendacji kursów. Jedna krótka forma mini-quizu, bez dodatkowych obowiązków. W 1.0 nie naliczaj EXP.

**Izolacja danych:** prywatne rekordy ofert, profili, odpowiedzi, EXP i wyników przechowuj wyłącznie w arkuszach właściwej instalacji/uczestnika. Publiczne repozytorium zawiera sam mechanizm, puste schematy i reguły — bez rzeczywistych danych osobowych, prywatnych adresów, CV i historii aplikacji.
