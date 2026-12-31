# Privacy and support pages for Blauthermik (blauthermik-eu/), de/sv.
#   python3 blauthermik_eu.py
import os
from build import CSS  # importing build also rewrites index.html: do not commit index.html (BILGI-GECMISI §1.3)

CONTACT = "utqsall@gmail.com"
OWNER = "Mustafa Utku Bayık"
UPDATED = "2026-12-31"
SLUG = "blauthermik-eu"
NAME = "Blauthermik"
M = f"<a href='mailto:{CONTACT}'>{CONTACT}</a>"

P = {
 "de": [("Datenschutzerklärung", "Zuletzt aktualisiert"),
  ("Wer wir sind", f"Die App wird herausgegeben von {OWNER}. Kontakt: {M}."),
  ("Welche Daten die App verarbeitet", "Die App erfordert kein Konto bei uns. Dein Fortschritt, deine Einstellungen und deine Antworten werden auf deinem Gerät gespeichert. Ist iCloud aktiviert, gleicht die App deinen Stand zusätzlich über deinen privaten iCloud-Bereich (CloudKit) zwischen deinen Geräten ab; wir haben darauf keinen Zugriff. "
   "Alle Inhalte (Übungstage, Fragen und Lektionen) sind in der App enthalten und werden von keinem Server geladen; alle Diagramme berechnet die App auf deinem Gerät. Hast du die Geräte-Sicherung aktiviert, sind die App-Daten Teil deiner eigenen Sicherung. "
   "Wir betreiben keinen Server und erhalten nie Zugriff auf diese Daten. Die App nutzt weder Kamera, Mikrofon, Standort, Kontakte noch Mitteilungen."),
  ("Nutzungsstatistik (Google Analytics for Firebase)", "Um zu sehen, welche Teile der App genutzt werden, sendet die App anonyme Nutzungsereignisse an Google Analytics for Firebase "
   "(Google Ireland Ltd., Gordon House, Barrow Street, Dublin 4, Irland): welche Bildschirme du öffnest sowie Schritte wie den ersten gelesenen Übungstag, eine abgeschlossene Lektion, die Anzeige des Kaufbildschirms und der Kauf. "
   "Firebase erfasst außerdem technische Daten wie App-Version, iOS-Version, Gerätemodell, Land/Region (aus der IP-Adresse abgeleitet, die nicht gespeichert wird) und eine zufällige App-Instanz-ID. "
   "Deine Antworten und deine Striche im Diagramm werden nie gesendet. Die Daten werden nicht mit deiner Identität verknüpft, die App verwendet keine Werbe-ID (IDFA) und trackt dich nicht. "
   "Rechtsgrundlage: unser berechtigtes Interesse an der Verbesserung der App (Art. 6 Abs. 1 lit. f DSGVO). Google kann Daten in den USA verarbeiten (EU-US Data Privacy Framework). "
   "Ereignisdaten werden nach 14 Monaten gelöscht. Du kannst die Statistik in den Einstellungen ausschalten."),
  ("Kauf", "Der Einmalkauf „Blauthermik Plus“ wird vollständig von Apple über den App Store abgewickelt. Wir erhalten keine Zahlungsdaten."),
  ("Daten löschen", "Wenn du die App löschst, werden die App-Daten auf dem Gerät gelöscht; Daten im privaten iCloud-Bereich löschst du in den iOS-Einstellungen unter iCloud › Speicher verwalten. Sicherungen verwaltest du in den iOS-Einstellungen."),
  ("Deine Rechte", "Bei Fragen zur Erklärung oder zu deinen Daten (Art. 15–21 DSGVO) kontaktiere uns unter der oben genannten Adresse. Wir speichern keine Daten über dich auf eigenen Servern."),
  ("Änderungen", "Wir können diese Erklärung ändern. Das Datum oben zeigt die gültige Fassung.")],
 "sv": [("Integritetspolicy", "Senast uppdaterad"),
  ("Vem vi är", f"Appen ges ut av {OWNER}. Kontakt: {M}."),
  ("Vilka data appen hanterar", "Appen kräver inget konto hos oss. Dina framsteg, inställningar och svar sparas på din enhet. Är iCloud på synkar appen dina framsteg mellan dina enheter via ditt privata iCloud-utrymme (CloudKit); vi har ingen åtkomst till det. "
   "Allt innehåll (övningsdagar, frågor och lektioner) finns i appen och hämtas inte från någon server; alla diagram räknar appen på din enhet. Har du slagit på säkerhetskopiering av enheten ingår appens data i din egen säkerhetskopia. "
   "Vi har ingen server och får aldrig tillgång till dessa data. Appen använder inte kamera, mikrofon, plats, kontakter eller notiser."),
  ("Användningsstatistik (Google Analytics for Firebase)", "För att se vilka delar av appen som används skickar appen anonyma användningshändelser till Google Analytics for Firebase "
   "(Google Ireland Ltd., Gordon House, Barrow Street, Dublin 4, Irland): vilka skärmar du öppnar och steg som första lästa övningsdag, avklarad lektion, visning av köpskärmen och köp. "
   "Firebase registrerar även tekniska data som appversion, iOS-version, enhetsmodell, land/region (härlett ur IP-adressen, som inte sparas) och ett slumpmässigt app-instans-ID. "
   "Dina svar och dina streck i diagrammet skickas aldrig. Data kopplas inte till din identitet, appen använder inte reklam-ID (IDFA) och spårar dig inte. "
   "Rättslig grund: vårt berättigade intresse av att förbättra appen (GDPR art. 6.1 f). Google kan behandla data i USA (EU-US Data Privacy Framework). "
   "Händelsedata raderas efter 14 månader. Du kan stänga av statistiken i Inställningar."),
  ("Köp", "Engångsköpet hanteras helt av Apple via App Store. Vi får inte dina betalningsuppgifter."),
  ("Radera dina data", "När du tar bort appen raderas appens data på enheten; data i ditt privata iCloud-utrymme raderar du i iOS Inställningar under iCloud › Hantera lagring. Säkerhetskopior hanterar du i iOS Inställningar."),
  ("Dina rättigheter", "Har du frågor om policyn eller dina data (GDPR art. 15–21), kontakta oss på adressen ovan. Vi lagrar inga data om dig på egna servrar."),
  ("Ändringar", "Vi kan ändra denna policy. Datumet ovan visar gällande version.")],
}

REFUND = "<a href='https://reportaproblem.apple.com'>reportaproblem.apple.com</a>"
S = {
 "de": ("Support", f"Fragen oder Probleme? Schreib an {M}. Wir antworten in der Regel innerhalb von 2 Werktagen.", "Häufige Fragen", [
  ("Brauche ich Internet?", "Nein. Alle Inhalte sind in der App und funktionieren offline."),
  ("Was ist kostenlos, was gehört zum Kauf?", "Der kostenlose Teil enthält 15 von 300 Übungstagen, 25 von 300 Fragen und 2 von 24 Lektionen. Der Einmalkauf „Blauthermik Plus“ (4,99 €) schaltet alle 300 Tage, 300 Fragen und 24 Lektionen frei, ohne Abo; Familienfreigabe ist möglich."),
  ("Wie stelle ich den Kauf wieder her?", "Einstellungen in der App → „Käufe wiederherstellen“. Nutze dieselbe Apple-ID wie beim Kauf."),
  ("Wie bekomme ich mein Geld zurück?", f"Erstattungen bearbeitet Apple: {REFUND}."),
  ("Wie setze ich meinen Fortschritt zurück?", "Lösche die App und installiere sie neu; dann werden die Daten auf dem Gerät gelöscht. Den iCloud-Stand verwaltest du in den iOS-Einstellungen unter iCloud › Speicher verwalten.")], "Datenschutzerklärung"),
 "sv": ("Support", f"Frågor eller problem? Skriv till {M}. Vi svarar oftast inom 2 vardagar.", "Vanliga frågor", [
  ("Behöver jag internet?", "Nej. Allt innehåll finns i appen och fungerar offline."),
  ("Vad ingår gratis och vad ingår i köpet?", "Gratisdelen innehåller 15 av 300 övningsdagar, 25 av 300 frågor och 2 av 24 lektioner. Engångsköpet «Blauthermik Plus» öppnar alla 300 dagar, 300 frågor och 24 lektioner, utan prenumeration; familjedelning stöds."),
  ("Hur återställer jag köpet?", "Inställningar i appen → «Återställ köp». Använd samma Apple-ID som du köpte med."),
  ("Hur får jag pengarna tillbaka?", f"Återbetalning hanteras av Apple: {REFUND}."),
  ("Hur nollställer jag mina framsteg?", "Ta bort appen och installera den igen; då raderas data på enheten. iCloud-data hanterar du i iOS Inställningar under iCloud › Hantera lagring.")], "Integritetspolicy"),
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
open(f"{SLUG}/index.html", "w").write(page(f"{NAME} – Privacy", "de", nav, "<hr>".join(secs)))
secs = []
for l in LANGS:
    h, contact, faq, qs, priv = S[l]
    secs.append(f"<section id='{l}' lang='{l}'><h1>{h} – {NAME}</h1><p>{contact}</p><h2>{faq}</h2>"
                + "".join(f"<p><b>{q}</b><br>{a}</p>" for q, a in qs) + f"<p><a href='../'>{priv}</a></p></section>")
open(f"{SLUG}/support/index.html", "w").write(page(f"{NAME} – Support", "de", nav, "<hr>".join(secs)))
open(f"{SLUG}/app/index.html", "w").write(
    f"<!doctype html><html lang='de'><head><meta charset='utf-8'><title>{NAME} – Thermik lesen</title><link rel='canonical' href='https://apps.baytech.nl/{SLUG}/'>"
    "<meta name='robots' content='noindex'><meta http-equiv='refresh' content='0;url=../'></head><body><a href='../'>" + f"{NAME} – Thermik lesen</a></body></html>")
for f in (f"{SLUG}/index.html", f"{SLUG}/support/index.html"):
    s = open(f).read(); assert CONTACT in s and "Apple" in s and "Sollspur" not in s, f
print("ok", SLUG)
