# Barbershop Időpontfoglaló Rendszer

Ez a projekt egy fodrászatnek a foglalási rendszerét mutatja be. Foglalási statisztikai megjelenítéssel (foglalások per időpont), adatbázis ürítése tesztelés céljából és adatbázis listázása.

## Architektúra
A projekt moduláris felépítésű, külön választva a logikai rétegeket:

**Backend (FastAPI):** REST API végpontok az adatok kezelésére.
**Frontend (Streamlit):** Webes felület megjelenítése, egyszerűen, letisztultan.
**Adatbázis (SQLAlchemy):** SQLite alapú tartós adattárolás.
**Automatizáció (Tasks):** Háttérben futó szál, amely figyeli a közelgő időpontokat.

## Alkalmazott technológiák és paradigmák
**Procedurális:** Lineáris adatfeldolgozás és segédfüggvények.
**Funkcionális:** Lambda kifejezések és list comprehension az adatok szűrésénél.
**Objektumorientált (OOP):** SQLAlchemy modellek és Pydantic sémák használata.

a futtatáshoz szükséges csomagok megtalálhatóak a requirements.txt file-ban
start.bat-tal futtatható
