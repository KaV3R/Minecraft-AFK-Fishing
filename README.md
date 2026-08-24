# Minecraft AFK Fishing – Jobb Klikk Tartó
(AI- Readme.md)

Egyszerű Windows-os Python szkript, ami a **jobb egérgombot folyamatosan lenyomva tartja** egy gombnyomásra – ideális Minecraft AFK horgászáshoz (fishing farm), ahol a horgászbot bevetéséhez/bepattintásához tartós jobb klikk kell.

## Hogyan működik?

A program a Windows `user32.dll` API-ját használja (`mouse_event`, `GetAsyncKeyState`) a jobb klikk szimulálására és az **F6** billentyű állapotának figyelésére.

- **F6 megnyomása**: be- vagy kikapcsolja a jobb klikk tartását (kapcsoló/toggle logika, nem kell nyomva tartani).
- Amikor be van kapcsolva, a szkript folyamatosan lenyomva tartja a jobb egérgombot, amíg újra meg nem nyomod az F6-ot.
- **Ctrl+C**: kilépés a terminálból – kilépéskor a szkript automatikusan felengedi a jobb klikket, hogy ne ragadjon be.

## Követelmények

- Windows (a `ctypes.windll` miatt csak Windows alatt fut)
- Python 3.x

Külső csomag nincs, a szkript kizárólag a Python beépített `ctypes` és `time` moduljait használja.

## Telepítés

```powershell
git clone https://github.com/<felhasznalonev>/<repo-nev>.git
cd <repo-nev>
```

## Használat

1. Indítsd el a Minecraft-ot, és állj rá a horgász pozícióra (pl. AFK fish farm).
2. Indítsd el a szkriptet:

   ```powershell
   python right_click_hold.py
   ```

3. Kattints a Minecraft ablakára, hogy az legyen aktív/fókuszban.
4. Nyomd meg az **F6**-ot – a jobb klikk tartva lesz (a konzolban megjelenik: `Jobb klikk: BEKAPCSOLVA (tartva)`).
5. Nyomd meg újra az **F6**-ot a kikapcsoláshoz, vagy zárd be a terminált **Ctrl+C**-vel.

## Megjegyzések és figyelmeztetés

- A szkript egy globális billentyűzet-figyelést végez (`GetAsyncKeyState`), ezért az F6 lenyomása bármely aktív ablakban kiváltja a váltást – ügyelj rá, hogy a Minecraft legyen fókuszban, amikor bekapcsolod.
- Egyes Minecraft szerverek (pl. versenyeken alapuló vagy anti-cheatet futtató szerverek) szabályzata tilthatja az automatizált kattintást/makrókat, még ha az csak egy gomb lenyomva tartását szimulálja is. **Saját felelősségedre használd**, és mindig ellenőrizd az adott szerver szabályzatát, mielőtt AFK farmon használnád. Singleplayer és saját/privát szerver esetén nincs ilyen aggály.
- A szkriptet rendszergazdai jogosultság nélkül futó ablakok esetén használd – ha a Minecraft rendszergazdaként fut, előfordulhat, hogy a szimulált egérgomb-esemény nem jut el hozzá (Windows UAC izoláció miatt), ilyenkor futtasd a szkriptet is rendszergazdaként.

## Licenc

Szabadon felhasználható, módosítható a saját céljaidra.
