# Polecenia operatora — wdrożenie trzech modułów

## Migracja bez przerywania działania

1. Odczytaj istniejące zadanie, pełny prompt, harmonogram, strefę, sloty, konta, wersje i prywatne skoroszyty. Zapisz kopię ustawień prywatnie. Jeżeli nie można odczytać lub edytować aktywnej automatyzacji, nie wyłączaj jej ani nie twórz drugiego aktywnego nadawcy. GitHub nie zmienia harmonogramów ChatGPT.
2. Dodaj BestJobQueue i BestJobRuns oraz mapowanie kolumn bez usuwania istniejących danych. Zachowaj ID, historię wysyłek, quizów, aplikacji, EXP, karty oraz zgody. Nie resetuj 1.0 ani 2.0. Odtwórz stan z istniejących danych, nie naliczaj punktów ponownie.
3. Przetestuj producenta i Sendera w trybie próbnym na istniejących danych, bez wysyłki, naliczeń i zmian statusu ofert. Sprawdź scenariusze: 1.0 i 2.0, pełna kolejka, jedna oferta, zero, awaria producenta, wiadomość już wysłana, awaria logu po wysłaniu, spóźniona odpowiedź, powtórzony quiz, niedostępny Gmail/arkusz, przejście przez północ, niezależność osób. Nie uznawaj testu za wykonany bez odczytu wyników.
4. Dopiero po testach utwórz zadanie BestJob bez wysyłki, 2 h przed każdym dotychczasowym slotem Sendera, z właściwą datą raportu. Przekształć istniejące zadanie w BestJobSender, zachowując jego dotychczasowe sloty i dodając godzinowe ponowienia do końca dnia, z mapowaniem osób i kontrolą duplikatów na etapie wysyłki. Nie uruchamiaj równoległego starego i nowego nadawcy. Jeżeli platforma nie pozwala na bezpieczne ponowienia lub harmonogram, pozostaw stary nadawca aktywny i zgłoś blokadę. Reguły REGULY.md, BESTJOB.md, BESTJOB_SENDER.md, FORMATY.md, BESTJOB_MONITOR.md i DIAGNOSTYKA.md muszą być dostępne w każdym przebiegu odpowiedniego modułu.
5. Dodaj niezależny BestJobMonitor zgodnie z BESTJOB_MONITOR.md; ustaw kontrole po slotach wysyłki (np. 30 minut po godzinowych próbach, jeśli platforma pozwala). Monitor nie wysyła ani nie ponawia wiadomości. Skonfiguruj prywatne BestJobSenderLog oraz BestJob — raport działania według DIAGNOSTYKA.md; brak logu nie blokuje bezpiecznej wysyłki.
6. Zweryfikuj rzeczywiste zapisane zadania, harmonogramy, konta, dostęp do narzędzi i pierwszy pełny cykl. W razie niepowodzenia przywróć dokładną poprzednią konfigurację pojedynczego nadawcy, uzgodnij Gmail i log przed ponowieniem. LEGACY.md jest kopią poprzedniej wersji reguł z repozytorium, nie zastępuje kopii prywatnego aktywnego promptu. Nie deklaruj migracji za zakończoną przed weryfikacją.

## Zaległy raport

W bestJob 2.1 możesz zainstalować [bestPonów 1.0](skills/bestponow1v0/SKILL.md) w ChatGPT. Pobierz plik SKILL.md, dołącz go do rozmowy i poproś o instalację. W projekcie z konfiguracją bestJob wpisz `/bestponow1v0 bestJob status`, żeby sprawdzić zaległości bez zmian. Polecenie `/bestponow1v0 bestJob` wznawia brakujące etapy i prosi o zgodę przed wysyłką. Działa też dla jednej osoby. Przy niepewnym wyniku poprzedniej próby wstrzymuje wysyłkę.

Samo `/bestponow1v0` sprawdza również bestKnowledge, jeśli masz skonfigurowany kurs. Bez instalacji możesz użyć poniższego polecenia.

```text
Sprawdź brakujące wysyłki za wskazany przeze mnie dzień i dla wskazanej osoby. Porównaj Wysłane z dziennikiem. Jeśli mail istnieje, napraw tylko wpis. Jeśli wysyłka rzeczywiście nie nastąpiła, wykonaj jeden raport za wskazany dzień z aktualną weryfikacją ofert i zapisz rzeczywisty czas wysyłki. Jeżeli trwa drugi przebieg, najpierw ustal jego wynik.
```

## Dodanie osoby

```text
Dodaj uczestnika przez procedurę START.md, zachowując dotychczasową konfigurację i historię pozostałych. Ustal zgodę, właściwy adres, własne źródła danych i wolny slot. Wygeneruj profil z jego materiałów. Po zatwierdzeniu dołącz slot do harmonogramów producenta, Sendera i kontroli Monitora (producent 2 h przed Senderem). Na moją wyraźną prośbę przygotuj indywidualne zaproszenie do 2.0 według FORMATY.md.
```

## Rozwój dwa razy w miesiącu · 2.2

**15. dnia miesiąca** sprawdź wydarzenia i meetupy, porównaj ceny i korzyści droższych opcji oraz odpowiedz na krótkie pytania o motywację.

**W ostatnim dniu miesiąca** podsumuj postępy i wybierz jeden z trzech praktycznych kursów na kolejny miesiąc. Limit 20 zł za kurs obejmuje certyfikat i wszystkie obowiązkowe opłaty.

bestJob bierze pod uwagę oferty, Twoje reakcje, aplikacje i odpowiedzi rekruterów. bestKnowledge kieruje się tym, co lubisz i czego chcesz spróbować. Jeśli korzystasz z obu projektów, otrzymasz dwa osobno uzasadnione zestawy. Propozycje mogą się powtarzać.

[Włącz harmonogram i pobierz polecenie](../KURSY.md).

## Miesięczna ocena skuteczności

```text
Dla wskazanej osoby i okresu porównaj kierunki zawodowe i typy pracodawców. Policz lejek: wysłane aplikacje, merytoryczne odpowiedzi, rozmowy/testy, oferty. Jako główną miarę przyjmij zaproszenie do rozmowy/testu w ciągu 14 dni. Uwzględnij w mianowniku tylko aplikacje z pełnym oknem i rozpoznanym statusem. Osobno pokaż sprawy oczekujące, brak informacji, odmowy i potwierdzony brak reakcji. Autopotwierdzenie odbioru nie jest reakcją rekrutera. Podaj x/n oraz procent tylko przy znanym mianowniku większym od zera. Oceń jakość doboru, CV, regularność, follow-upy i luki. Porównaj 1.0 i 2.0 tylko przy dostatecznych danych, uwzględnij czas na reakcję i różnice profilu ofert. Oddziel niezawodność wysyłek i wartość nauki od wyniku rekrutacji. Zaproponuj trzy konkretne zmiany na następny miesiąc. Nie wysyłaj maili ani aplikacji.
```

## Diagnostyka braku wysyłki

Porównaj prywatne BestJobRuns, BestJobQueue, BestJobSenderLog, BestJob — raport działania, Wysyłki i Gmail SENT. Ustal ostatni potwierdzony oraz pierwszy brakujący krok A–D. Rozróżnij brak wywołania, błąd integracji, nieustaloną wysyłkę i brak zapisu. Nie uruchamiaj drugiego Sendera. Testy: poprawny pusty SENT, błędny/niepełny SENT, niezgodne konto, limit lub timeout, brak wywołania, niejednoznaczny send, potwierdzony mail bez logu, niedostępny log, brak ofert, niezależność uczestników. Zapisuj tylko faktycznie wykonane testy; nie deklaruj skuteczności produkcyjnej na podstawie samego GitHuba.
