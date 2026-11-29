<p align="center">
  <img src="bestAiaI-banner.jpg" alt="bestAiaI — OKiełZNAJ AI" width="100%">
</p>

# bestAiaI

**BestJob** pomaga przejść od ogłoszenia do decyzji o aplikowaniu. Codziennie sprawdza oferty pod kątem Twoich warunków, przygotowuje CV i wykorzystuje odpowiedzi na poprzednie rekomendacje. W wersji 2.0 możesz też wybierać umiejętności do nauki i odpowiadać na pytania rekrutacyjne.

## Uruchom własny BestJob

1. Załóż **nowe konto Gmail przeznaczone wyłącznie dla BestJob**. To skrzynka operatora do wysyłania raportów i odbierania odpowiedzi. Uczestnicy używają swoich dotychczasowych adresów. Na nowym koncie utwórz prywatny folder Google Drive na arkusze i dokumenty.
2. Utwórz prywatny projekt BestJob w ChatGPT. Połącz Gmail oraz Google Drive z dostępem do Arkuszy Google. Wybierz konto operatora. Do pełnego trybu potrzebujesz też wyszukiwania w internecie, generowania PDF i obsługi harmonogramów z dostępem do tych samych narzędzi.
3. Pobierz [reguły wspólne](bestjob/REGULY.md), [BestJob](bestjob/BESTJOB.md), [BestJobSender](bestjob/BESTJOB_SENDER.md) i [formaty 1.0/2.0](bestjob/FORMATY.md); dodaj do źródeł projektu. BestJob zbiera odpowiedzi i oferty do prywatnej kolejki, BestJobSender weryfikuje je, przygotowuje mini-quizy i wysyła raport. Każdy moduł stosuje własne reguły i wspólny kontrakt.
4. Do prywatnego projektu dodaj swoje CV lub wskaż dokumenty, do których masz dostęp. Wklej [prompt pierwszego uruchomienia](bestjob/START.md) jako wiadomość. Zbuduje profil z Twoich materiałów, przygotuje arkusze i pokaże próbny raport. Jeśli korzystasz już z BestJob, wskaż istniejący arkusz, żeby zachować historię.
5. Po próbie skorzystaj z [poleceń do harmonogramu i obsługi](bestjob/OBSLUGA.md). Samo dodanie plików do projektu nie uruchamia wysyłki. W pierwszym rzeczywistym przebiegu sprawdź wiadomość w Wysłanych, jej załącznik oraz odpowiadający jej wpis w arkuszu.

Reguły są instrukcjami wykonywanymi przez ChatGPT. GitHub służy do ich dystrybucji. Własną instalację możesz prowadzić bez łączenia GitHuba. Prywatne profile, CV, wyniki quizów, adresy i historia aplikacji powstają na koncie operatora.

Przed migracją istniejącej instalacji wykonaj procedurę z OBSLUGA.md; nie uruchamiaj dwóch nadawców równolegle. W pierwotnej konfiguracji jeden harmonogram obsługiwał cztery osoby, a wersję 2.0 uruchomiono pilotażowo dla jednej. To przykład organizacji pracy. Dostępność wysyłki w tle i liczba obsługiwanych osób zależą od narzędzi, limitów konta, zakresu skanu i liczby generowanych CV. Przed dodaniem kolejnych osób sprawdź pełny przebieg dla siebie.


## BestFood

**BestFood** to asystent AI do prowadzenia dziennika żywieniowego: rozpoznaje posiłki ze zdjęć, szacuje gramaturę i kcal, obsługuje prywatnie konfigurowane skróty posiłków i może zapisywać dane do prywatnego arkusza po podłączeniu odpowiedniego narzędzia.

Aby rozpocząć, otwórz [instrukcję BestFood](bestfood/README.md), dołącz [reguły](bestfood/REGULY.md) do własnego projektu ChatGPT i wykorzystaj [prompt startowy](bestfood/START.md). [Konfiguracja arkusza](bestfood/SETUP.md) jest opcjonalna. Repozytorium nie zawiera historii posiłków ani danych zdrowotnych.

## Feedback i sugestie

Feedback i sugestie dotyczące BestJob kieruj na adres [bartosz.pawliczak.ai@gmail.com](mailto:bartosz.pawliczak.ai@gmail.com).
