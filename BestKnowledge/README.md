# BestKnowledge 1.0

Status: wersja 1.0 — pierwsza wersja specyfikacji projektu, bez szerszych testów i bez potwierdzonego wdrożenia (30.11.2026).

Wersja 2.0 będzie kolejną iteracją po weryfikacji działania i wdrożeniu usprawnień wynikających z testów.

## Cel
Adaptacyjna nauka jednej dowolnej dziedziny naraz, poprzez codzienne wiadomości e-mail i wspólną postać RPG. Każda dziedzina jest osobną umiejętnością od 0 do 100 EXP. Kolejne cykle powyżej 100 EXP pozostają poza zakresem wersji 1.0.

## Mapowanie wiedzy
KnowledgeMapper analizuje wiarygodne kursy, szkolenia, dokumentację i bazy wiedzy. Definiuje zakres teoretyczny dziedziny, źródła, kolejność i zależności zagadnień oraz dynamiczną liczbę mini-poziomów. 100 EXP oznacza opanowanie zdefiniowanego zakresu, nie absolutnie całej istniejącej wiedzy. Kurs zawsze zaczyna się od zera. Przy N równoważnych poziomach każdy ma wagę 100/N EXP (np. 1000 poziomów = 0,1 EXP za poziom). Użytkownik otrzymuje mapę i może zgłosić uwagi; brak uwag nie blokuje startu. Dokładne progi wynikają z mapowania wybranej dziedziny.

## Cykl nauki
1. Wyślij quiz z pięcioma pytaniami A/B/C/D i pytaniem, czy użytkownik chce kontynuować oraz czy coś jest niejasne.
2. Oceń odpowiedzi; podaj wynik, poprawne odpowiedzi i wyjaśnienia, odnieś się do pytań użytkownika.
3. Wynik 4–5/5 pozwala zaliczyć poziom i przejść dalej, jeśli użytkownik jest gotowy. Wynik 0–3/5 wymaga skrótowej teorii oraz ponownej weryfikacji.
4. Jeżeli skrótowa teoria nie wystarcza, podziel zagadnienie na mniejsze części i powtarzaj procedurę rekurencyjnie. Wagi podpoziomów sumują się do wagi rodzica (np. 1 EXP = 4 × 0,25 EXP). Przyznawaj EXP za zaliczone części, nie za samą aktywność. Nie naliczaj ponownie już zdobytych punktów ani pełnej wagi rodzica ponad zaliczone dzieci.
5. Nawet przy dobrym wyniku użytkownik może zgłosić wątpliwości i poprosić o teorię lub powtórkę. Wcześniejszy materiał sprawdzaj tylko na prośbę lub gdy istnieją przesłanki niezrozumienia.
6. Maksymalnie jeden mail dziennie: informacja zwrotna wraz z kolejnym quizem lub teorią, albo przypomnienie. Nie przechodź dalej bez gotowości użytkownika.

## Brak odpowiedzi i zmiana dziedziny
Brak odpowiedzi zamraża naukę bez utraty EXP. Codziennie wysyłaj wyłącznie przypomnienie: „Masz maila bez odpowiedzi z [data]. Odpowiedz na niego, aby kontynuować. Usunąłeś maila? Daj znać, a otrzymasz go ponownie.”
Przechowuj co najmniej pełną treść ostatniego merytorycznego maila, jego datę, identyfikator, klucz odpowiedzi, powiązanie z poziomem i status. Przypomnienia nie nadpisują tego rekordu. Na prośbę odtwórz tę samą wiadomość bez podwójnego naliczenia EXP.
Zmiana dziedziny zamraża jej stan, mapę, historię i EXP. Powrót wznawia naukę w zapisanym miejscu. Jednocześnie aktywna jest tylko jedna dziedzina.

## Architektura
| Moduł | Odpowiedzialność |
|---|---|
| KnowledgeMapper | Źródła, mapa i wagi poziomów |
| KnowledgeTeacher | Quizy, teoria, adaptacyjny podział materiału |
| KnowledgeEvaluator | Ocena, wyjaśnienia, zaliczenia i EXP |
| KnowledgeSender | Jedna wiadomość dziennie, przypomnienia i ponawianie |
| KnowledgeTracker | Stan kursów, historia, postać i prognozy |

Rozdziel logikę nauczania od wysyłki. Moduły są odpowiedzialnościami logicznymi, nie przesądzają liczby automatyzacji.

## Skoroszyt (proponowana struktura)
| Zakładka | Dane |
|---|---|
| PostacGra | Wspólna postać RPG, dziedziny i EXP każdej z nich |
| MapaWiedzy | Identyfikator kursu, wersja mapy, źródła, poziom, rodzic, kolejność, waga, status |
| HistoriaNauki | Próby, odpowiedzi, wynik, wyjaśnienia, wątpliwości, przyrost EXP, daty |
| HistoriaMaili | Treść wiadomości, klucz, ID logiczne i dostawcy, data, status, powiązanie z kursem i poziomem |
| Konfiguracja | Aktywna dziedzina, ustawienia, stan kursów |
| Statystyki | Postęp, tempo, obszary trudności, liczba powtórek, prognozowana data ukończenia |

## Integralność i prognozy
Proponowane reguły techniczne: stabilne identyfikatory poziomów, wiadomości i zaliczeń; idempotentne przetwarzanie odpowiedzi oraz wysyłki; zachowanie sumy wag przy podziale; zapis stanu przed wysyłką i potwierdzenie po wysyłce. Prognozę obliczaj z rzeczywistego tempa zdobywania EXP i aktywności, oznaczając brak wystarczających danych. Rozróżniaj dni nauki od kalendarzowych. Nie publikuj danych użytkowników, ich odpowiedzi, adresów e-mail, prywatnych identyfikatorów, indywidualnie wybranych dziedzin, informacji o uczestnictwie w testach ani indywidualnych postępów w repozytorium lub na stronie publicznej.

## Dalsze prace
Szczegółowe prompty modułów, schemat i implementacja skoroszytu, automatyzacja wysyłki, testy poprawności naliczania EXP i obsługi ponowień. Szczegóły techniczne, godzina wysyłki oraz wizualizacja RPG pozostają do ustalenia.
