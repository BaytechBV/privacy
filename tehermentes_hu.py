# Privacy and support pages for Ingatlan vizsga – Tehermentes (tehermentes-hu/), hu.
#   python3 tehermentes_hu.py
import os
from build import CSS  # importing build also rewrites index.html: do not commit index.html (BILGI-GECMISI §1.3)

CONTACT = "utqsall@gmail.com"
OWNER = "Mustafa Utku Bayık"
UPDATED = "2026-12-31"
SLUG = "tehermentes-hu"
NAME = "Ingatlan vizsga – Tehermentes"
M = f"<a href='mailto:{CONTACT}'>{CONTACT}</a>"
REFUND = "<a href='https://reportaproblem.apple.com'>reportaproblem.apple.com</a>"

P = [("Adatvédelmi nyilatkozat", "Utolsó frissítés"),
 ("Kik vagyunk", f"Az alkalmazást {OWNER} adja ki. Kapcsolat: {M}."),
 ("Milyen adatokat kezel az alkalmazás", "Az alkalmazás nem kér fiókot, nevet, e-mail-címet vagy helyadatot. A gyakorlási eredményeid, a jelöléseid és a beállításaid kizárólag az eszközödön vannak. "
  "Minden tartalom (lapok, kérdések, számítások, próbavizsgák) az alkalmazásban található, szerverről nem töltődik le. Az alkalmazás nem szinkronizál adatot felhőszolgáltatással. Ha bekapcsoltad az eszköz biztonsági mentését, az alkalmazás adatai a saját mentésed részei. "
  "Saját szerverünk nincs, ezekhez az adatokhoz sosem férünk hozzá."),
 ("Használati statisztika (Google Analytics for Firebase)", "Hogy lássuk, az alkalmazás mely részeit használják, anonim használati eseményeket küld a Google Analytics for Firebase szolgáltatásnak "
  "(Google Ireland Ltd., Gordon House, Barrow Street, Dublin 4, Írország): melyik képernyőt nyitod meg, és olyan lépéseket, mint az első gyakorlókérdés, a vásárlási képernyő megjelenése és a vásárlás. "
  "A Firebase technikai adatokat is rögzít: alkalmazásverzió, iOS-verzió, eszköztípus, ország/régió (az IP-címből származtatva, amelyet nem tárolunk) és egy véletlenszerű alkalmazáspéldány-azonosító. "
  "Az alkalmazás nem használ mikrofont, kamerát vagy helyadatot. Az adatokat nem kapcsoljuk a személyedhez, hirdetési azonosítót (IDFA) nem használunk, és nem követünk téged. "
  "Jogalap: az alkalmazás fejlesztéséhez fűződő jogos érdekünk (GDPR 6. cikk (1) f)). A Google az adatokat az Egyesült Államokban is kezelheti (EU–US Data Privacy Framework). "
  "Az eseményadatokat 14 hónap után töröljük. A statisztikát a Beállításokban kikapcsolhatod."),
 ("Értesítések", "A napi emlékeztető opcionális, és helyi értesítés: csak a Beállításokban kapcsolhatod be, az engedélyt a rendszer kéri. Az értesítésekhez nem küldünk adatot szerverre."),
 ("Vásárlás", "Az egyszeri vásárlást teljes egészében az Apple intézi az App Store-on keresztül. A fizetési adataidat nem kapjuk meg."),
 ("Adataid törlése", "Ha törlöd az alkalmazást, az eszközön tárolt adatai is törlődnek. A biztonsági mentéseket az iOS Beállításokban kezelheted."),
 ("Jogaid", "Ha kérdésed van a nyilatkozatról vagy az adataidról (GDPR 15–21. cikk), írj a fenti címre. Saját szervereinken nem tárolunk rólad adatot."),
 ("Változások", "A nyilatkozatot módosíthatjuk. A fenti dátum a hatályos változatot mutatja.")]

S = ("Támogatás", f"Kérdésed vagy problémád van? Írj ide: {M}. Általában 2 munkanapon belül válaszolunk.", "Gyakori kérdések", [
  ("Kell internet hozzá?", "Nem. Minden tartalom az alkalmazásban van, és offline is működik."),
  ("Mi ingyenes, és mi tartozik a vásárlásba?", "Az ingyenes rész a tartalom egy részét tartalmazza. Az egyszeri vásárlás minden tartalmat megnyit, előfizetés nélkül."),
  ("Hogyan állítom vissza a vásárlást?", "Az alkalmazás Beállításai → „Vásárlás visszaállítása”. Ugyanazt az Apple-fiókot használd, amellyel vásároltál."),
  ("Hogyan kapom vissza a pénzt?", f"A visszatérítést az Apple intézi: {REFUND}."),
  ("Hogyan nullázom le a haladásomat?", "Töröld az alkalmazást, majd telepítsd újra; ekkor az eszközön lévő adatok törlődnek.")], "Adatvédelmi nyilatkozat")

def page(title, body):
    return (f"<!doctype html><html lang='hu'><head><meta charset='utf-8'><meta name='viewport' content='width=device-width,initial-scale=1'>"
            f"<title>{title}</title><style>{CSS}</style></head><body>{body}</body></html>")

(h, upd), *rest = P
priv = (f"<section id='hu' lang='hu'><h1>{h} – {NAME}</h1><p class='mu'>{upd}: {UPDATED}</p>"
        + "".join(f"<h2>{a}</h2><p>{b}</p>" for a, b in rest) + "</section>")
h, contact, faq, qs, pl = S
sup = (f"<section id='hu' lang='hu'><h1>{h} – {NAME}</h1><p>{contact}</p><h2>{faq}</h2>"
       + "".join(f"<p><b>{q}</b><br>{a}</p>" for q, a in qs) + f"<p><a href='../'>{pl}</a></p></section>")
os.makedirs(f"{SLUG}/support", exist_ok=True)
os.makedirs(f"{SLUG}/app", exist_ok=True)
open(f"{SLUG}/index.html", "w").write(page(f"{NAME} – Adatvédelem", priv))
open(f"{SLUG}/support/index.html", "w").write(page(f"{NAME} – Támogatás", sup))
open(f"{SLUG}/app/index.html", "w").write(
    f"<!doctype html><html lang='hu'><head><meta charset='utf-8'><title>{NAME} – gyakorlás az ingatlanközvetítő vizsgára</title><link rel='canonical' href='https://apps.baytech.nl/{SLUG}/'>"
    "<meta name='robots' content='noindex'><meta http-equiv='refresh' content='0;url=../'></head><body><a href='../'>" + f"{NAME}</a></body></html>")
for f in (f"{SLUG}/index.html", f"{SLUG}/support/index.html"):
    s = open(f).read(); assert CONTACT in s and "Apple" in s and "CloudKit" not in s, f
print("ok", SLUG)
