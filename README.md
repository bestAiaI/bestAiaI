## [🌐 Otwórz stronę bestAiaI](https://bestaiai.github.io/bestAiaI/)

<p align="center">
  <img src="bestAiaI-banner.jpg" alt="bestAiaI — Okiełznaj AI" width="100%">
</p>

# bestAiaI

**Twój ekosystem rozwoju z AI.** Rozwijaj siebie klasycznie lub urozmaicaj swoją drogę mechaniką RPG. Oryginalny smok jest symbolem twórczej przygody, nie warunkiem korzystania.

| Agent | Obszar | Wersja |
|---|---|---|
| bestJob | Kariera i kompetencje zawodowe | 2.0 – pilotaż; 2.1 w opracowaniu |
| [bestKnowledge](BestKnowledge/README.md) | Nauka i rozwój umiejętności | **2.1 – profil umiejętności wspólny z bestJob** |
| bestFood | Ciało i nawyki żywieniowe | 1.0 |

## bestModel

[Z czego warto korzystać?](https://bestaiai.github.io/bestAiaI/#narzedzia) · [Oszczędność](https://bestaiai.github.io/bestAiaI/#rank-value) · [Metodyka](https://bestaiai.github.io/bestAiaI/#metodyka)

[Rankingi modeli AI](https://bestaiai.github.io/bestAiaI/#rank) · [Metodologia, dane i obliczenia](BestModel/README.md)

## Co oznaczają numery wersji?

**bestKnowledge 2.1** pozwala prowadzić jeden prywatny profil umiejętności niezależnie od kursu. Wybierasz tryb klasyczny (1.0) albo RPG z postacią i mapą nauki (2.0). Po quizie możesz ocenić jedną umiejętność spoza kursu w skali 1–5. Po połączeniu z bestJob te same oceny pomogą Ci przygotować się do rozmowy o pracę.

Dla pozostałych agentów obowiązują poniższe oznaczenia.

- **1.x – etap testów indywidualnych.** Rozwiązanie jest testowane przez autora, bez informacji zwrotnej od innych użytkowników.
- **2.x – etap pilotażu z użytkownikami.** Rozwiązanie zostało przetestowane przez autora oraz innych użytkowników. W pilotażu uczestniczy co najmniej kilka osób, a dalszy rozwój opiera się na ich doświadczeniach i informacjach zwrotnych.

Numer główny określa etap dojrzałości projektu, a nie gwarancję pełnej stabilności. Kolejne wydania w danej serii mogą pozostawać w opracowaniu (np. bestJob 2.1).

## Mail + Arkusz + Chat
Mail wspiera regularność i indywidualną komunikację; arkusz przechowuje prywatne dane i postępy; chat służy rozmowie, analizie i personalizacji. Dostępność kanałów zależy od agenta i konfiguracji.

Tryb RPG możesz wybrać w bestJob i bestKnowledge. W trybie RPG bestKnowledge tworzysz postać, wybierasz cel i śledzisz na mapie tematy, powtórki oraz zadania praktyczne. bestFood działa bez RPG.

[Manifest](MANIFESTO.md) · [Zasady zarządzania](GOVERNANCE.md) · [Roadmapa](ROADMAP.md) · [Społeczność na Facebooku](https://www.facebook.com/share/g/1EMBjhTcqC/)


**bestJob** pomaga przejść od ogłoszenia do decyzji o aplikowaniu. Codziennie sprawdza oferty pod kątem Twoich warunków, przygotowuje CV i wykorzystuje odpowiedzi na poprzednie rekomendacje. W wersji 2.0 możesz też wybierać umiejętności do nauki i odpowiadać na pytania rekrutacyjne.

### bestJob 2.1 – w trakcie prac

Obecnie pracuję nad wersją 2.1, której celem jest zwiększenie wydajności i stabilności obsługi wielu uczestników przez jedno konto operatora. Priorytetem jest ograniczenie zbędnych operacji i zużycia zasobów przy zachowaniu indywidualnego dopasowania, jakości oraz separacji danych uczestników. Efekty zmian będą weryfikowane w pilotażu; wersja 2.1 nie jest jeszcze wydana.

## Uruchom własny bestJob

1. Załóż **nowe konto Gmail przeznaczone wyłącznie dla bestJob**. To skrzynka operatora do wysyłania raportów i odbierania odpowiedzi. Uczestnicy używają swoich dotychczasowych adresów. Na nowym koncie utwórz prywatny folder Google Drive na arkusze i dokumenty.
2. Utwórz prywatny projekt bestJob w ChatGPT. Połącz Gmail oraz Google Drive z dostępem do Arkuszy Google. Wybierz konto operatora. Do pełnego trybu potrzebujesz też wyszukiwania w internecie, generowania PDF i obsługi harmonogramów z dostępem do tych samych narzędzi.
3. Pobierz [reguły wspólne](BestJob/REGULY.md), [bestJob](BestJob/BESTJOB.md), [BestJobSender](BestJob/BESTJOB_SENDER.md), [BestJobMonitor](BestJob/BESTJOB_MONITOR.md), [diagnostykę](BestJob/DIAGNOSTYKA.md) i [formaty 1.0/2.0](BestJob/FORMATY.md); dodaj do źródeł projektu. bestJob zbiera odpowiedzi i oferty do prywatnej kolejki, BestJobSender weryfikuje je, przygotowuje miniquizy i wysyła raport. BestJobMonitor niezależnie sprawdza należne wysyłki i raportuje braki operatorowi, bez wysyłania maili. Każdy moduł stosuje własne reguły i wspólny kontrakt.
4. Do prywatnego projektu dodaj swoje CV lub wskaż dokumenty, do których masz dostęp. Wklej [prompt pierwszego uruchomienia](BestJob/START.md) jako wiadomość. Zbuduje profil z Twoich materiałów, przygotuje arkusze i pokaże próbny raport. Jeśli korzystasz już z bestJob, wskaż istniejący arkusz, żeby zachować historię.
5. Po próbie skorzystaj z [poleceń do harmonogramu i obsługi](BestJob/OBSLUGA.md). Samo dodanie plików do projektu nie uruchamia wysyłki. W pierwszym rzeczywistym przebiegu sprawdź wiadomość w Wysłanych, jej załącznik (jeżeli wymagany), odpowiadający jej wpis w arkuszu oraz log diagnostyczny. 

ChatGPT jest przykładem konfiguracji. Wybór platformy opisuje [bestModel](BestModel/README.md). Na GitHubie udostępniamy instrukcje i reguły projektów. Własną instalację możesz prowadzić bez łączenia GitHuba. Prywatne profile, CV, wyniki quizów, adresy i historia aplikacji powstają na koncie operatora.

Przed migracją istniejącej instalacji wykonaj procedurę z OBSLUGA.md; nie uruchamiaj dwóch nadawców równolegle. W pierwotnej konfiguracji jeden harmonogram obsługiwał cztery osoby. Wersję 2.0 początkowo testował autor, a następnie pilotaż rozszerzono na kilku użytkowników. Dalszy rozwój uwzględnia ich informacje zwrotne. Dostępność wysyłki w tle i liczba obsługiwanych osób zależą od narzędzi, limitów konta, zakresu skanu i liczby generowanych CV. Przed dodaniem kolejnych osób sprawdź pełny przebieg dla siebie.


## bestFood

**bestFood** to asystent AI do prowadzenia dziennika żywieniowego: rozpoznaje posiłki ze zdjęć, szacuje gramaturę i kcal, obsługuje prywatnie konfigurowane skróty posiłków i może zapisywać dane do prywatnego arkusza po podłączeniu odpowiedniego narzędzia.

Aby rozpocząć, otwórz [instrukcję bestFood](BestFood/README.md), dołącz [reguły](BestFood/REGULY.md) do własnego projektu ChatGPT i wykorzystaj [prompt startowy](BestFood/START.md). [Konfiguracja arkusza](BestFood/SETUP.md) jest opcjonalna. Repozytorium nie zawiera historii posiłków ani danych zdrowotnych.

## Feedback i sugestie

Feedback i sugestie dotyczące całego bestAiaI kieruj na adres [bartosz.pawliczak.ai@gmail.com](mailto:bartosz.pawliczak.ai@gmail.com).

Zachowuj odnośnik do [oryginalnego repozytorium bestAiaI](https://github.com/bestAiaI/bestAiaI) także w zmodyfikowanych wersjach. Obowiązuje CC BY 4.0 dla instrukcji, promptów i dokumentacji.

## Autorstwo i licencja

Twórca: Bartosz Pawliczak. Oryginał: https://github.com/bestAiaI/bestAiaI. Instrukcje, prompty i dokumentacja: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.pl), ze wskazaniem autorstwa, źródła i zmian zgodnie z [LICENSE](LICENSE).

Kod strony: [MIT](LICENSE-CODE). Logo i oryginalna grafika smoka pozostają wyłączone z licencji otwartych. Autorem i założycielem bestAiaI jest Bartosz Pawliczak; ewentualny wkład społeczności będzie rozpatrywany indywidualnie, z poszanowaniem praw rzeczywistych współtwórców.
