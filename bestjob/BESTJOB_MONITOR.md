# BestJobMonitor — niezależna kontrola

Stosuj REGULY.md i DIAGNOSTYKA.md. Nie wysyłaj newsletterów, nie uruchamiaj równoległego Sendera, nie zmieniaj EXP ani danych kandydatów. Harmonogram, strefę, osoby i konta odczytuj z prywatnej konfiguracji.

1. Co przebieg faktycznie zweryfikuj Gmail get_profile z zatwierdzonym kontem operatora, SENT po właściwej osobie i dacie logicznej oraz prywatny rejestr: Osoby, Wysyłki, BestJobRuns, BestJobQueue, BestJob — raport działania. Uwzględnij BestJobSenderLog, jeśli dostępny, do diagnozy etapu. Sprawdzaj osoby dopiero po ich indywidualnych slotach i należne podsumowania. Rozróżnij zaproszenie od newslettera. Nie uznawaj braku danych za awarię narzędzia ani nie oznaczaj wysłania bez Gmail ID.
2. Raportuj MISSING, ERROR, SENT, SEND_UNCERTAIN, LOG_WRITE_FAILED, NOT_INVOKED, READY i BLOCKED na podstawie faktów. Dopisz zdarzenia do BestJob — raport działania zgodnie z kontraktem A:M w DIAGNOSTYKA.md. Jeśli arkusz nie działa, podaj raport bezpośrednio operatorowi.
3. ZAWSZE przy niewysłanej należnej wiadomości albo braku potwierdzenia podaj widoczny prywatny raport operatorowi: osoba (wewnętrzny ID), slot, data logiczna, ostatni potwierdzony etap, pierwszy brakujący etap, błąd lub N/D, następny krok. Wskaż pozycje do ponowienia przez istniejący harmonogram Sendera. Gdy wszystko poprawne, wpisz OK do arkusza i zakończ.

Monitor jest obserwatorem, nie mechanizmem drugiej wysyłki. Samo działanie monitora nie gwarantuje doręczenia wiadomości.
