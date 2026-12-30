# Privacy and support pages for Schwungbein (schwungbein-dach/), de/sv.
#   python3 schwungbein_dach.py
import os
from build import CSS  # importing build also rewrites index.html: do not commit index.html (BILGI-GECMISI §1.3)

CONTACT = "utqsall@gmail.com"
OWNER = "Mustafa Utku Bayık"
UPDATED = "2026-12-30"
SLUG = "schwungbein-dach"
NAME = "Schwungbein"
M = f"<a href='mailto:{CONTACT}'>{CONTACT}</a>"

P = {
 "de": [("Datenschutzerklärung", "Zuletzt aktualisiert"),
  ("Wer wir sind", f"Die App wird herausgegeben von {OWNER}. Kontakt: {M}. Die App richtet sich an Gesundheitsfachpersonen in Aus- und Weiterbildung (Gangbeurteilung als Lernübung)."),
  ("Welche Daten die App verarbeitet", "Die App erfordert kein Konto bei uns. Dein Lernstand, deine Antworten (geübte Gangbilder und Phasenkarten) und Einstellungen werden auf deinem Gerät gespeichert. "
   "Alle Inhalte (gezeichnete, erfundene Personen, Gangbilder, Phasenkarten, Quellen) sind in der App enthalten und werden von keinem Server geladen. Die App synchronisiert keine Daten mit einem Cloud-Dienst und nutzt kein iCloud. "
   "Hast du die Geräte-Sicherung aktiviert, sind die App-Daten Teil deiner eigenen Sicherung. Das Widget zeigt eine Phase des Gangzyklus und erhält von der App über eine App-Gruppe nur eine Phasennummer auf deinem Gerät; Antworten und Lernstand werden nicht geteilt. "
   "Die App fragt keine Berechtigungen ab (keine Kamera, kein Mikrofon, kein Standort, keine Mitteilungen, kein HealthKit) und enthält keine Daten echter Personen (keine Fotos, keine Videos); es gibt kein Feld für Patientenwerte. Wir betreiben keinen Server und erhalten nie Zugriff auf diese Daten."),
  ("Nutzungsstatistik (Google Analytics for Firebase)", "Um zu sehen, welche Teile der App genutzt werden, sendet die App anonyme Nutzungsereignisse an Google Analytics for Firebase "
   "(Google Ireland Ltd., Gordon House, Barrow Street, Dublin 4, Irland): welche Bildschirme du öffnest sowie Schritte wie die erste Halle, der erste Fall, die Anzeige des Kaufbildschirms und der Kauf. "
   "Firebase erfasst außerdem technische Daten wie App-Version, iOS-Version, Gerätemodell, ungefähres Land/Region (aus der IP-Adresse abgeleitet, die nicht gespeichert wird) und eine zufällige App-Instanz-ID. "
   "Die Daten werden nicht mit deiner Identität verknüpft, die App verwendet keine Werbe-ID (IDFA) und trackt dich nicht. "
   "Rechtsgrundlage: unser berechtigtes Interesse an der Verbesserung der App (Art. 6 Abs. 1 lit. f DSGVO). Google kann Daten in den USA verarbeiten (EU-US Data Privacy Framework). "
   "Ereignisdaten werden nach 14 Monaten gelöscht. Du kannst die Statistik unter „Quellen und Einstellungen“ („Anonyme Nutzungsstatistik“) ausschalten."),
  ("Kauf", "Der Einmalkauf wird vollständig von Apple über den App Store abgewickelt. Wir erhalten keine Zahlungsdaten."),
  ("Daten löschen", "Wenn du die App löschst, werden die App-Daten auf dem Gerät gelöscht. Sicherungen verwaltest du in den iOS-Einstellungen."),
  ("Deine Rechte", "Bei Fragen zur Erklärung oder zu deinen Daten (Art. 15–21 DSGVO) kontaktiere uns unter der oben genannten Adresse. Wir speichern keine Daten über dich auf eigenen Servern."),
  ("Änderungen", "Wir können diese Erklärung ändern. Das Datum oben zeigt die gültige Fassung.")],
 "sv": [("Integritetspolicy", "Senast uppdaterad"),
  ("Vem vi är", f"Appen ges ut av {OWNER}. Kontakt: {M}. Appen riktar sig till vårdpersonal under utbildning och fortbildning."),
  ("Vilka data appen hanterar", "Appen kräver inget konto hos oss. Dina framsteg, dina svar (övade gångbilder och faskort) och inställningar sparas på din enhet. "
   "Allt innehåll (tecknade, påhittade personer, gångbilder, faskort, källor) finns i appen och hämtas inte från någon server. Appen synkar inte data till någon molntjänst och använder inte iCloud. "
   "Har du slagit på säkerhetskopiering av enheten ingår appens data i din egen säkerhetskopia. Widgeten visar en fas i gångcykeln och får av appen via en appgrupp bara ett fasnummer på din enhet; svar och framsteg delas inte. "
   "Appen ber inte om några behörigheter (ingen kamera, mikrofon, plats, notiser eller HealthKit) och innehåller inga data om verkliga personer (inga foton, inga videor); det finns inget fält för patientvärden. Vi har ingen server och får aldrig tillgång till dessa data."),
  ("Användningsstatistik (Google Analytics for Firebase)", "För att se vilka delar av appen som används skickar appen anonyma användningshändelser till Google Analytics for Firebase "
   "(Google Ireland Ltd., Gordon House, Barrow Street, Dublin 4, Irland): vilka skärmar du öppnar och steg som första hallen, första fallet, visning av köpskärmen och köp. "
   "Firebase registrerar även tekniska data som appversion, iOS-version, enhetsmodell, ungefärligt land/region (härlett ur IP-adressen, som inte sparas) och ett slumpmässigt app-instans-ID. "
   "Data kopplas inte till din identitet, appen använder inte reklam-ID (IDFA) och spårar dig inte. "
   "Rättslig grund: vårt berättigade intresse av att förbättra appen (GDPR art. 6.1 f). Google kan behandla data i USA (EU-US Data Privacy Framework). "
   "Händelsedata raderas efter 14 månader. Du kan stänga av statistiken under «Källor och inställningar» («Anonym användningsstatistik»)."),
  ("Köp", "Engångsköpet hanteras helt av Apple via App Store. Vi får inte dina betalningsuppgifter."),
  ("Radera dina data", "När du tar bort appen raderas appens data på enheten. Säkerhetskopior hanterar du i iOS Inställningar."),
  ("Dina rättigheter", "Har du frågor om policyn eller dina data (GDPR art. 15–21), kontakta oss på adressen ovan. Vi lagrar inga data om dig på egna servrar."),
  ("Ändringar", "Vi kan ändra denna policy. Datumet ovan visar gällande version.")],
}

REFUND = "<a href='https://reportaproblem.apple.com'>reportaproblem.apple.com</a>"
S = {
 "de": ("Support", f"Fragen oder Probleme? Schreib an {M}. Wir antworten in der Regel innerhalb von 2 Werktagen.", "Häufige Fragen", [
  ("Brauche ich Internet?", "Nein. Alle Inhalte sind in der App und funktionieren offline."),
  ("Was ist kostenlos, was gehört zum Kauf?", "Kostenlos: die Halle mit sechs Linien, 12 Gangbilder, 6 Phasenkarten und 3 Verwechslungspaare. Der Einmalkauf „Alles öffnen“ schaltet 150 Gangbilder, 66 Phasenkarten und 36 Paare frei, ohne Abo."),
  ("Wie stelle ich den Kauf wieder her?", "Auf dem Kaufbildschirm oder unter „Quellen und Einstellungen“ → „Käufe wiederherstellen“. Nutze dieselbe Apple-ID wie beim Kauf."),
  ("Wie bekomme ich mein Geld zurück?", f"Erstattungen bearbeitet Apple: {REFUND}."),
  ("Ist das eine Diagnose-App?", "Nein. Die App ist eine Lernübung mit gezeichneten, erfundenen Personen. Sie misst nichts, stellt keine Diagnose und ersetzt keine klinische Beurteilung."),
  ("Wie setze ich meinen Fortschritt zurück?", "Lösche die App und installiere sie neu; dann werden die Daten auf dem Gerät gelöscht.")], "Datenschutzerklärung"),
 "sv": ("Support", f"Frågor eller problem? Skriv till {M}. Vi svarar oftast inom 2 vardagar.", "Vanliga frågor", [
  ("Behöver jag internet?", "Nej. Allt innehåll finns i appen och fungerar offline."),
  ("Vad ingår gratis och vad ingår i köpet?", "Gratis: hallen med sex linjer, 12 gångbilder, 6 faskort och 3 förväxlingspar. Engångsköpet «Öppna allt» öppnar 150 gångbilder, 66 faskort och 36 par, utan prenumeration."),
  ("Hur återställer jag köpet?", "På köpskärmen eller under «Källor och inställningar» → «Återställ köp». Använd samma Apple-ID som du köpte med."),
  ("Hur får jag pengarna tillbaka?", f"Återbetalning hanteras av Apple: {REFUND}."),
  ("Är det en diagnosapp?", "Nej. Appen är en övning med tecknade, påhittade personer. Den mäter inget, ställer ingen diagnos och ersätter inte klinisk bedömning."),
  ("Hur nollställer jag mina framsteg?", "Ta bort appen och installera den igen; då raderas data på enheten.")], "Integritetspolicy"),
}
LANGS = ["de", "sv"]

def page(title, lang, nav, body):
    return (f"<!doctype html><html lang='{lang}'><head><meta charset='utf-8'><meta name='viewport' content='width=device-width,initial-scale=1'>"
            f"<title>{title}</title><style>{CSS}</style></head><body><nav>{nav}</nav>{body}</body></html>")

nav = "".join(f"<a href='#{l}'>{l.upper()}</a>" for l in LANGS)
secs = []
for l in LANGS:
    (h, upd), *rest = P[l]
    secs.append(f"<section id='{l}' lang='{l}'><h1>{h} – {NAME}</h1><p class='mu'>{upd}: {UPDATED}</p>"
                + "".join(f"<h2>{a}</h2><p>{b}</p>" for a, b in rest) + "</section>")
os.makedirs(f"{SLUG}/support", exist_ok=True)
os.makedirs(f"{SLUG}/app", exist_ok=True)
open(f"{SLUG}/index.html", "w").write(page(f"{NAME} – Datenschutz / Integritet", "de", nav, "<hr>".join(secs)))
secs = []
for l in LANGS:
    h, contact, faq, qs, priv = S[l]
    secs.append(f"<section id='{l}' lang='{l}'><h1>{h} – {NAME}</h1><p>{contact}</p><h2>{faq}</h2>"
                + "".join(f"<p><b>{q}</b><br>{a}</p>" for q, a in qs) + f"<p><a href='../'>{priv}</a></p></section>")
open(f"{SLUG}/support/index.html", "w").write(page(f"{NAME} – Support", "de", nav, "<hr>".join(secs)))
open(f"{SLUG}/app/index.html", "w").write(
    f"<!doctype html><html lang='de'><head><meta charset='utf-8'><title>{NAME} – Gangbild üben</title><link rel='canonical' href='https://apps.baytech.nl/{SLUG}/'>"
    "<meta name='robots' content='noindex'><meta http-equiv='refresh' content='0;url=../'></head><body><a href='../'>" + f"{NAME} – Gangbild üben</a></body></html>")
for f in (f"{SLUG}/index.html", f"{SLUG}/support/index.html"):
    s = open(f).read(); assert CONTACT in s and "Apple" in s and "CloudKit" not in s, f
print("ok", SLUG)
