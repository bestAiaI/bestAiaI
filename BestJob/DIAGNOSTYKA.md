# Diagnostyka niezawodności BestJob — 02.12.2026

Wspólny kontrakt diagnostyczny dla producenta, Sendera i Monitora. Dane wykonawcze, identyfikatory instalacji, adresy, sloty, linki do prywatnych arkuszy oraz logi rzeczywistych przebiegów pozostają wyłącznie w prywatnej konfiguracji operatora. Nie kopiuj pełnych prywatnych promptów do repozytorium.

## Etapy Sendera

| Etap | Operacje |
|---|---|
| A PREFLIGHT | Faktyczne get_profile, zgodność skonfigurowanego konta, kompletne SENT, uzgodnienie istniejących wysyłek i odbiorcy |
| B PREPARE | Kolejka, uzupełnienie ofert, przygotowanie raportu, opcjonalne CV i quiz, prywatny zapis klucza quizu |
| C SEND | Ponowna kontrola konta, odbiorcy i SENT, jedna rzeczywista wysyłka |
| D RECONCILE | Potwierdzenie Gmail ID, zapis dziennika, naprawa braków |

W A i C ponawiaj przejściowe błędy odczytu maksymalnie dwa razy (łącznie trzy próby na operację). Możesz zmienić sposób wyszukiwania SENT na równoważny; sprawdź kompletność i paginację. Przy wymaganiu Connect/Reconnect/zgody lub innym koncie nie ponawiaj bezskutecznie, nie wysyłaj. Pusty poprawny wynik SENT jest OK_EMPTY; niepełny wynik i błąd nie są dowodem braku wiadomości. W C ponawiaj wyłącznie odczyty bezpieczeństwa; nie powtarzaj send po niejednoznacznym wyniku. Najpierw uzgodnij SENT; jeśli niepewność pozostaje, SEND_UNCERTAIN i następny slot. Błąd D nie powoduje powtórnej wysyłki, napraw log z Gmail ID. Awaria globalna Gmail kończy przebieg po ograniczonych próbach; awaria jednej osoby nie blokuje innych. Przy ograniczeniach wykonania uprość B, nigdy A/C. Checkpoint B jest opcjonalny i nie nadpisuje statusu producenta.

## Telemetria (prywatna, nie blokuje wysyłki)

Prowadź chronologiczny dziennik od START do END, również dla sukcesów i pominiętych kroków. W BestJobSenderLog (utwórz tylko jeśli brak i masz prawo edycji) zapisuj: timestamp w skonfigurowanej strefie, rzeczywisty run ID lub jawnie oznaczony lokalny correlation ID, slot, data raportu, ID osoby, etap, operacja/nazwa narzędzia, numer próby, status, czas trwania jeśli faktycznie mierzalny, rzeczywisty kod HTTP/API jeśli zwrócony, typ błędu, oczyszczony komunikat, identyfikator żądania jeśli zwrócony, liczba wyników/paginacja, decyzja i następny krok.

Dla get_profile, SENT, ponownego sprawdzenia przed wysyłką, send i potwierdzenia zapisz CALL_START i CALL_RESULT (lub CALL_NOT_EXECUTED z rzeczywistym powodem). Zapisz zgodność konta: tak/nie/nieustalone. Nie wymyślaj kodów, czasów ani przyczyn. Gdy brak danych, wpisz N/D. Gdy nie wywołano narzędzia, nie raportuj awarii integracji bez dowodu. Nie zapisuj sekretów, tokenów, adresów uczestników, treści maili, quizów ani CV w telemetrii. Nie zmieniaj uprawnień logów.

| Klasa diagnostyczna | Znaczenie |
|---|---|
| TOOL_UNAVAILABLE | Brak dostępnego narzędzia |
| NOT_INVOKED | Wywołanie nie nastąpiło |
| AUTH_REQUIRED | Wymagana autoryzacja |
| ACCOUNT_MISMATCH | Niezgodne konto |
| PERMISSION_DENIED | Odmowa uprawnień |
| RATE_LIMIT | Potwierdzony limit |
| TIMEOUT | Potwierdzony timeout |
| SERVICE_ERROR | Błąd usługi |
| INCOMPLETE_RESULT | Niepełny odczyt/paginacja |
| SEND_UNCERTAIN | Nieustalony wynik send |
| LOG_WRITE_FAILED | Błąd zapisu dziennika |
| INSTRUCTION_SKIP | Pominięcie kroku wynikające z instrukcji |
| UNKNOWN | Przyczyna nieustalona |

Klasy nie są kodami API. Ostatni raport zawsze zawiera liczbę osób kwalifikujących się, wysłanych, już wysłanych i zablokowanych; ostatni udany krok, pierwszy brakujący/nieudany krok, liczbę prób i rzeczywiste wyniki, status wysyłki i zapisu osobno, następny krok. Porównuj powtarzające się błędy po klasie i etapie. Nie udawaj dostępu do infrastruktury. Jeśli arkusz logu jest niedostępny, zachowaj dziennik w prywatnym raporcie przebiegu, nie blokuj wysyłki i nie ponawiaj send.

## Rejestr działania

BestJob — raport działania: A:M = czas, data logiczna, moduł, ID osoby, run ID (lub lokalny oznaczony), operacja, status, próba, faktyczny kod błędu, komunikat, wynik/liczba, Gmail ID, następny krok. Rejestr prywatny, bez sekretów i treści uczestników. Monitor używa go niezależnie od logu Sendera. Statusy MISSING, ERROR, SENT, SEND_UNCERTAIN, LOG_WRITE_FAILED, NOT_INVOKED, READY, BLOCKED, OK wynikają z rzeczywistych dowodów, nie domysłów.
