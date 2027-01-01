**LOG-ANALYSIS APPLICATION**
VS Code skal bruges til at køre applikationen, samt en gyldig filsti til logfiler. 

**Beskrivelse af applikation:**
Applikationen er lavet som et "proof of concept" til en fiktiv B2B-virksomhed ifm. 1.semesterprojekt på Cybersikkerhedsuddannelsen. Formålet med applikationen er, at automatisere behandlingen af virksomhedens logdata på deres Linux-server og deres B2B API-server. Applikationen skal kunne modtage brugerinput via en gyldig filsti, læse logfilernes loglinjer, parse loglinjerne ud fra diverse betingelser, optælle sikkerhedsrelaterede hændelser og præsentere et sikkerhedsoverblik via CLI (command line interface), hvor det vises i terminalen. Ligeledes gemmes de optalte sikkerhedshændelser på en lokal SQLite-database. 

**Filerne i Git-repository**
Der er seks filer, som er en del af applikationens kode:
main.py
analysing.py
database.py
file_handling.py
parsings.py
processing_logs.py

Logfiler, som bruges til test af applikationen. To logfiler fra eksamensprojektets Git-repository og to selvlavede test-logfiler:
b2b_api.log
linux_server.log
api_test_logs.log
linux_test_logs.log

**Anvendelse af applikationen**
1. Download filerne fra dette Git-repository og læg dem i den samme mappe. 
2. Åbn VS Code + åbn mappen du netop har lavet med filerne.
3. Åbn main.py
4. Kør programmet ved at skrive: python main.py i terminalvinduet.
5. Angiv en gyldig filsti til logfilen, som ønskes analyseret.
6. Applikationen identficierer logformat og parser/analyserer loglinjerne.
7. Sikkerhedsrelaterede hændelser gemmes i en SQLite database og optællingen præsenteres i terminalvinduet.
