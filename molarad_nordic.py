# Privacy and support pages for Molarad (molarad-nordic/), sv/da/nb.
#   python3 luftstam_nordic.py
import os
from build import CSS  # importing build also rewrites index.html: do not commit index.html (BILGI-GECMISI §1.3)

CONTACT = "utqsall@gmail.com"
OWNER = "Mustafa Utku Bayık"
UPDATED = "2026-12-28"
SLUG = "molarad-nordic"
NAME = "Molarad"
M = f"<a href='mailto:{CONTACT}'>{CONTACT}</a>"

P = {
 "sv": [("Integritetspolicy", "Senast uppdaterad"),
  ("Vem vi är", f"Appen ges ut av {OWNER}. Kontakt: {M}."),
  ("Vilka data appen hanterar", "Appen kräver inget konto hos oss. Dina övningsresultat, sparade diktat och inställningar sparas på din enhet. "
   "Allt innehåll (diktat, fickmätningar och förkortningar) finns i appen och hämtas inte från någon server. Appen synkar inte data till någon molntjänst. Har du slagit på säkerhetskopiering av enheten ingår appens data i din egen säkerhetskopia. "
   "Vi har ingen server och får aldrig tillgång till dessa data."),
  ("Användningsstatistik (Google Analytics for Firebase)", "För att se vilka delar av appen som används skickar appen anonyma användningshändelser till Google Analytics for Firebase "
   "(Google Ireland Ltd., Gordon House, Barrow Street, Dublin 4, Irland): vilka skärmar du öppnar och steg som första diktatet, visning av köpskärmen och köp. "
   "Firebase registrerar även tekniska data som appversion, iOS-version, enhetsmodell, land/region (härlett ur IP-adressen, som inte sparas) och ett slumpmässigt app-instans-ID. "
   "Dina inskrivna fynd skickas aldrig; appen använder inte mikrofon eller kamera och innehåller inga patientuppgifter. Data kopplas inte till din identitet, appen använder inte reklam-ID (IDFA) och spårar dig inte. "
   "Rättslig grund: vårt berättigade intresse av att förbättra appen (GDPR art. 6.1 f). Google kan behandla data i USA (EU-US Data Privacy Framework). "
   "Händelsedata raderas efter 14 månader. Du kan stänga av statistiken i Inställningar."),
  ("Köp", "Engångsköpet hanteras helt av Apple via App Store. Vi får inte dina betalningsuppgifter."),
  ("Radera dina data", "När du tar bort appen raderas appens data på enheten. Säkerhetskopior hanterar du i iOS Inställningar."),
  ("Dina rättigheter", "Har du frågor om policyn eller dina data (GDPR art. 15–21), kontakta oss på adressen ovan. Vi lagrar inga data om dig på egna servrar."),
  ("Ändringar", "Vi kan ändra denna policy. Datumet ovan visar gällande version.")],
 "da": [("Privatlivspolitik", "Sidst opdateret"),
  ("Hvem vi er", f"Appen udgives af {OWNER}. Kontakt: {M}."),
  ("Hvilke data appen behandler", "Appen kræver ingen konto hos os. Dine øvelsesresultater, gemte diktater og indstillinger gemmes på din enhed. "
   "Alt indhold (diktater, lommemål og forkortelser) ligger i appen og hentes ikke fra nogen server. Appen synkroniserer ikke data til nogen skytjeneste. Har du slået sikkerhedskopiering af enheden til, indgår appens data i din egen sikkerhedskopi. "
   "Vi har ingen server og får aldrig adgang til disse data."),
  ("Brugsstatistik (Google Analytics for Firebase)", "For at se, hvilke dele af appen der bruges, sender appen anonyme brugshændelser til Google Analytics for Firebase "
   "(Google Ireland Ltd., Gordon House, Barrow Street, Dublin 4, Irland): hvilke skærme du åbner, og trin som første diktat, visning af købsskærmen og køb. "
   "Firebase registrerer også tekniske data som appversion, iOS-version, enhedsmodel, land/område (udledt af IP-adressen, som ikke gemmes) og et tilfældigt app-instans-id. "
   "Dine indtastede fund sendes aldrig; appen bruger ikke mikrofon eller kamera og indeholder ingen patientdata. Data kobles ikke til din identitet, appen bruger ikke reklame-id (IDFA) og sporer dig ikke. "
   "Retsgrundlag: vores legitime interesse i at forbedre appen (GDPR art. 6, stk. 1, litra f). Google kan behandle data i USA (EU-US Data Privacy Framework). "
   "Hændelsesdata slettes efter 14 måneder. Du kan slå statistikken fra i Indstillinger."),
  ("Køb", "Engangskøbet håndteres helt af Apple via App Store. Vi får ikke dine betalingsoplysninger."),
  ("Slet dine data", "Når du sletter appen, slettes appens data på enheden. Sikkerhedskopier administrerer du i iOS Indstillinger."),
  ("Dine rettigheder", "Har du spørgsmål om politikken eller dine data (GDPR art. 15–21), så kontakt os på adressen ovenfor. Vi gemmer ingen data om dig på egne servere."),
  ("Ændringer", "Vi kan ændre denne politik. Datoen ovenfor viser den gældende version.")],
 "nb": [("Personvernerklæring", "Sist oppdatert"),
  ("Hvem vi er", f"Appen er utgitt av {OWNER}. Kontakt: {M}."),
  ("Hvilke data appen behandler", "Appen krever ingen konto hos oss. Øvingsresultatene dine, lagrede diktater og innstillinger lagres på enheten din. "
   "Alt innhold (diktater, lommemål og forkortelser) ligger i appen og hentes ikke fra noen server. Appen synkroniserer ikke data til noen skytjeneste. Har du slått på sikkerhetskopiering av enheten, inngår appens data i din egen sikkerhetskopi. "
   "Vi har ingen server og får aldri tilgang til disse dataene."),
  ("Bruksstatistikk (Google Analytics for Firebase)", "For å se hvilke deler av appen som brukes, sender appen anonyme brukshendelser til Google Analytics for Firebase "
   "(Google Ireland Ltd., Gordon House, Barrow Street, Dublin 4, Irland): hvilke skjermer du åpner, og trinn som første diktat, visning av kjøpsskjermen og kjøp. "
   "Firebase registrerer også tekniske data som appversjon, iOS-versjon, enhetsmodell, land/region (utledet fra IP-adressen, som ikke lagres) og en tilfeldig app-instans-ID. "
   "Funnene du skriver inn sendes aldri; appen bruker ikke mikrofon eller kamera og inneholder ingen pasientdata. Data kobles ikke til identiteten din, appen bruker ikke reklame-ID (IDFA) og sporer deg ikke. "
   "Rettslig grunnlag: vår berettigede interesse i å forbedre appen (GDPR art. 6 nr. 1 bokstav f). Google kan behandle data i USA (EU-US Data Privacy Framework). "
   "Hendelsesdata slettes etter 14 måneder. Du kan slå av statistikken i Innstillinger."),
  ("Kjøp", "Engangskjøpet håndteres helt av Apple via App Store. Vi får ikke betalingsopplysningene dine."),
  ("Slette dataene dine", "Når du sletter appen, slettes appens data på enheten. Sikkerhetskopier administrerer du i iOS-innstillinger."),
  ("Dine rettigheter", "Har du spørsmål om erklæringen eller dataene dine (GDPR art. 15–21), kontakt oss på adressen ovenfor. Vi lagrer ingen data om deg på egne servere."),
  ("Endringer", "Vi kan endre denne erklæringen. Datoen ovenfor viser gjeldende versjon.")],
 "de": [("Datenschutzerklärung", "Zuletzt aktualisiert"),
  ("Wer wir sind", f"Die App wird herausgegeben von {OWNER}. Kontakt: {M}."),
  ("Welche Daten die App verarbeitet", "Die App erfordert kein Konto bei uns. Deine Übungsergebnisse, gespeicherten Diktate und Einstellungen werden auf deinem Gerät gespeichert. "
   "Alle Inhalte (Diktate, Taschentiefen und Abkürzungen) sind in der App enthalten und werden von keinem Server geladen. Die App synchronisiert keine Daten mit einem Cloud-Dienst. Hast du die Geräte-Sicherung aktiviert, sind die App-Daten Teil deiner eigenen Sicherung. "
   "Wir betreiben keinen Server und erhalten nie Zugriff auf diese Daten."),
  ("Nutzungsstatistik (Google Analytics for Firebase)", "Um zu sehen, welche Teile der App genutzt werden, sendet die App anonyme Nutzungsereignisse an Google Analytics for Firebase "
   "(Google Ireland Ltd., Gordon House, Barrow Street, Dublin 4, Irland): welche Bildschirme du öffnest sowie Schritte wie das erste Diktat, die Anzeige des Kaufbildschirms und der Kauf. "
   "Firebase erfasst außerdem technische Daten wie App-Version, iOS-Version, Gerätemodell, Land/Region (aus der IP-Adresse abgeleitet, die nicht gespeichert wird) und eine zufällige App-Instanz-ID. "
   "Deine eingetragenen Befunde werden nie gesendet; die App nutzt weder Mikrofon noch Kamera und enthält keine Patientendaten. Die Daten werden nicht mit deiner Identität verknüpft, die App verwendet keine Werbe-ID (IDFA) und trackt dich nicht. "
   "Rechtsgrundlage: unser berechtigtes Interesse an der Verbesserung der App (Art. 6 Abs. 1 lit. f DSGVO). Google kann Daten in den USA verarbeiten (EU-US Data Privacy Framework). "
   "Ereignisdaten werden nach 14 Monaten gelöscht. Du kannst die Statistik in den Einstellungen ausschalten."),
  ("Kauf", "Der Einmalkauf wird vollständig von Apple über den App Store abgewickelt. Wir erhalten keine Zahlungsdaten."),
  ("Daten löschen", "Wenn du die App löschst, werden die App-Daten auf dem Gerät gelöscht. Sicherungen verwaltest du in den iOS-Einstellungen."),
  ("Deine Rechte", "Bei Fragen zur Erklärung oder zu deinen Daten (Art. 15–21 DSGVO) kontaktiere uns unter der oben genannten Adresse. Wir speichern keine Daten über dich auf eigenen Servern."),
  ("Änderungen", "Wir können diese Erklärung ändern. Das Datum oben zeigt die gültige Fassung.")],
}

REFUND = "<a href='https://reportaproblem.apple.com'>reportaproblem.apple.com</a>"
S = {
 "sv": ("Support", f"Frågor eller problem? Skriv till {M}. Vi svarar oftast inom 2 vardagar.", "Vanliga frågor", [
  ("Behöver jag internet?", "Nej. Allt innehåll finns i appen och fungerar offline."),
  ("Vad ingår gratis och vad ingår i köpet?", "Gratisdelen innehåller ett urval diktat, fickmätningar och förkortningar. Engångsköpet öppnar allt innehåll, utan prenumeration."),
  ("Hur återställer jag köpet?", "Inställningar i appen → «Återställ köp». Använd samma Apple-ID som du köpte med."),
  ("Hur får jag pengarna tillbaka?", f"Återbetalning hanteras av Apple: {REFUND}."),
  ("Hur nollställer jag mina framsteg?", "Ta bort appen och installera den igen; då raderas data på enheten.")], "Integritetspolicy"),
 "da": ("Support", f"Spørgsmål eller problemer? Skriv til {M}. Vi svarer som regel inden for 2 hverdage.", "Ofte stillede spørgsmål", [
  ("Skal jeg have internet?", "Nej. Alt indhold ligger i appen og virker offline."),
  ("Hvad er gratis, og hvad er med i købet?", "Gratisdelen indeholder et udvalg af diktater, lommemål og forkortelser. Engangskøbet åbner alt indhold, uden abonnement."),
  ("Hvordan gendanner jeg mit køb?", "Indstillinger i appen → »Gendan køb«. Brug det samme Apple-id, som du købte med."),
  ("Hvordan får jeg pengene tilbage?", f"Refusion håndteres af Apple: {REFUND}."),
  ("Hvordan nulstiller jeg mine fremskridt?", "Slet appen og installer den igen; så slettes data på enheden.")], "Privatlivspolitik"),
 "nb": ("Support", f"Spørsmål eller problemer? Skriv til {M}. Vi svarer som regel innen 2 virkedager.", "Vanlige spørsmål", [
  ("Trenger jeg internett?", "Nei. Alt innhold ligger i appen og fungerer offline."),
  ("Hva er gratis, og hva er med i kjøpet?", "Gratisdelen har et utvalg diktater, lommemål og forkortelser. Engangskjøpet åpner alt innhold, uten abonnement."),
  ("Hvordan gjenoppretter jeg kjøpet?", "Innstillinger i appen → «Gjenopprett kjøp». Bruk samme Apple-ID som du kjøpte med."),
  ("Hvordan får jeg pengene tilbake?", f"Refusjon håndteres av Apple: {REFUND}."),
  ("Hvordan nullstiller jeg fremgangen min?", "Slett appen og installer den på nytt; da slettes dataene på enheten.")], "Personvernerklæring"),
 "de": ("Support", f"Fragen oder Probleme? Schreib an {M}. Wir antworten in der Regel innerhalb von 2 Werktagen.", "Häufige Fragen", [
  ("Brauche ich Internet?", "Nein. Alle Inhalte sind in der App und funktionieren offline."),
  ("Was ist kostenlos, was gehört zum Kauf?", "Der kostenlose Teil enthält eine Auswahl an Diktaten, Taschentiefen und Abkürzungen. Der Einmalkauf schaltet alle Inhalte frei, ohne Abo."),
  ("Wie stelle ich den Kauf wieder her?", "Einstellungen in der App → „Käufe wiederherstellen“. Nutze dieselbe Apple-ID wie beim Kauf."),
  ("Wie bekomme ich mein Geld zurück?", f"Erstattungen bearbeitet Apple: {REFUND}."),
  ("Wie setze ich meinen Fortschritt zurück?", "Lösche die App und installiere sie neu; dann werden die Daten auf dem Gerät gelöscht.")], "Datenschutzerklärung"),
}
LANGS = ["sv", "da", "nb", "de"]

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
open(f"{SLUG}/index.html", "w").write(page(f"{NAME} – Privacy", "sv", nav, "<hr>".join(secs)))
secs = []
for l in LANGS:
    h, contact, faq, qs, priv = S[l]
    secs.append(f"<section id='{l}' lang='{l}'><h1>{h} – {NAME}</h1><p>{contact}</p><h2>{faq}</h2>"
                + "".join(f"<p><b>{q}</b><br>{a}</p>" for q, a in qs) + f"<p><a href='../'>{priv}</a></p></section>")
open(f"{SLUG}/support/index.html", "w").write(page(f"{NAME} – Support", "sv", nav, "<hr>".join(secs)))
open(f"{SLUG}/app/index.html", "w").write(
    f"<!doctype html><html lang='sv'><head><meta charset='utf-8'><title>{NAME} – öva tandstatus</title><link rel='canonical' href='https://apps.baytech.nl/{SLUG}/'>"
    "<meta name='robots' content='noindex'><meta http-equiv='refresh' content='0;url=../'></head><body><a href='../'>" + f"{NAME} – öva tandstatus</a></body></html>")
for f in (f"{SLUG}/index.html", f"{SLUG}/support/index.html"):
    s = open(f).read(); assert CONTACT in s and "Apple" in s and "CloudKit" not in s, f
print("ok", SLUG)
