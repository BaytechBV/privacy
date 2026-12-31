# Privacy and support pages for Släpljus (slapljus-nordic/), sv/nb.
#   python3 slapljus_nordic.py
import os
from build import CSS  # importing build also rewrites index.html: do not commit index.html (BILGI-GECMISI §1.3)

CONTACT = "utqsall@gmail.com"
OWNER = "Mustafa Utku Bayık"
UPDATED = "2026-12-31"
SLUG = "slapljus-nordic"
NAME = "Släpljus / Streiflys"
M = f"<a href='mailto:{CONTACT}'>{CONTACT}</a>"

P = {
 "sv": [("Integritetspolicy", "Senast uppdaterad"),
  ("Vem vi är", f"Appen ges ut av {OWNER}. Kontakt: {M}."),
  ("Vilka data appen hanterar", "Appen kräver inget konto hos oss. Dina gissningar, svar, framsteg och inställningar sparas på din enhet. "
   "Alla marker, kapitel, ord och källor finns i appen och hämtas inte från någon server. Marken i appen är påhittad: appen visar inga verkliga platser och använder inga koordinater. Widgeten med dagens mark läser en nyckel som appen delar med den på enheten, inget annat. "
   "Om iCloud är på synkas dina framsteg till din privata iCloud-databas (Apples CloudKit) hos Apple, så att de följer med till dina andra enheter. Vi har ingen åtkomst till den. "
   "Vi har ingen egen server. Appen använder inte kamera, mikrofon, plats, hälsodata eller kontakter."),
  ("Användningsstatistik (Google Analytics for Firebase)", "För att se vilka delar av appen som används skickar appen anonyma användningshändelser till Google Analytics for Firebase "
   "(Google Ireland Ltd., Gordon House, Barrow Street, Dublin 4, Irland): vilka skärmar du öppnar och steg som första gissningen, avklarat kapitel, visning av köpskärmen och köp. "
   "Firebase registrerar även tekniska data som appversion, iOS-version, enhetsmodell, land/region (härlett ur IP-adressen, som inte sparas) och ett slumpmässigt app-instans-ID. "
   "Dina enskilda svar skickas aldrig. Data kopplas inte till din identitet, appen använder inte reklam-ID (IDFA) och spårar dig inte. "
   "Rättslig grund: vårt berättigade intresse av att förbättra appen (GDPR art. 6.1 f). Google kan behandla data i USA (EU-US Data Privacy Framework). "
   "Händelsedata raderas efter 14 månader. Du kan stänga av statistiken i Inställningar."),
  ("Länkar", "Länkarna till Fornsök, Kulturminnesøk och källor öppnas i Safari och lämnar appen. Knappen «Hittat ett fel?» öppnar ett e-postutkast i din egen e-postapp; inget skickas utan att du trycker på skicka."),
  ("Köp", "Engångsköpet hanteras helt av Apple via App Store. Vi får inte dina betalningsuppgifter."),
  ("Radera dina data", "När du tar bort appen raderas appens data på enheten. Data i din iCloud hanterar du i iOS Inställningar › [ditt namn] › iCloud › Hantera lagring."),
  ("Dina rättigheter", "Har du frågor om policyn eller dina data (GDPR art. 15–21), kontakta oss på adressen ovan. Vi lagrar inga data om dig på egna servrar."),
  ("Ändringar", "Vi kan ändra denna policy. Datumet ovan visar gällande version.")],
 "nb": [("Personvernerklæring", "Sist oppdatert"),
  ("Hvem vi er", f"Appen utgis av {OWNER}. Kontakt: {M}."),
  ("Hvilke data appen behandler", "Appen krever ingen konto hos oss. Gjetningene, svarene, framgangen og innstillingene dine lagres på enheten din. "
   "Alle mark, kapitler, ord og kilder ligger i appen og hentes ikke fra noen server. Marken i appen er diktet opp: appen viser ingen virkelige steder og bruker ingen koordinater. Widgeten med dagens mark leser en nøkkel som appen deler med den på enheten, ingenting annet. "
   "Er iCloud slått på, synkroniseres framgangen din til din private iCloud-database (Apples CloudKit) hos Apple, slik at den følger med til de andre enhetene dine. Vi har ikke tilgang til den. "
   "Vi har ingen egen server. Appen bruker ikke kamera, mikrofon, posisjon, helsedata eller kontakter."),
  ("Bruksstatistikk (Google Analytics for Firebase)", "For å se hvilke deler av appen som brukes, sender appen anonyme bruks­hendelser til Google Analytics for Firebase "
   "(Google Ireland Ltd., Gordon House, Barrow Street, Dublin 4, Irland): hvilke skjermer du åpner, og trinn som første gjetning, fullført kapittel, visning av kjøpsskjermen og kjøp. "
   "Firebase registrerer også tekniske data som appversjon, iOS-versjon, enhetsmodell, land/region (utledet av IP-adressen, som ikke lagres) og en tilfeldig app-instans-ID. "
   "De enkelte svarene dine sendes aldri. Data kobles ikke til identiteten din, appen bruker ikke reklame-ID (IDFA) og sporer deg ikke. "
   "Behandlingsgrunnlag: vår berettigede interesse i å forbedre appen (GDPR art. 6 nr. 1 bokstav f). Google kan behandle data i USA (EU-US Data Privacy Framework). "
   "Hendelsesdata slettes etter 14 måneder. Du kan slå av statistikken i Innstillinger."),
  ("Lenker", "Lenkene til Kulturminnesøk, Fornsök og kildene åpnes i Safari og forlater appen. Knappen «Funnet en feil?» åpner et e-postutkast i din egen e-postapp; ingenting sendes før du trykker send."),
  ("Kjøp", "Engangskjøpet håndteres helt av Apple via App Store. Vi mottar ikke betalingsopplysningene dine."),
  ("Slett dataene dine", "Når du sletter appen, slettes appens data på enheten. Data i iCloud administrerer du i iOS Innstillinger › [ditt navn] › iCloud › Administrer lagring."),
  ("Dine rettigheter", "Har du spørsmål om erklæringen eller dataene dine (GDPR art. 15–21), kontakt oss på adressen over. Vi lagrer ingen data om deg på egne servere."),
  ("Endringer", "Vi kan endre denne erklæringen. Datoen over viser gjeldende versjon.")],
}

REFUND = "<a href='https://reportaproblem.apple.com'>reportaproblem.apple.com</a>"
S = {
 "sv": ("Support", f"Frågor eller problem? Skriv till {M}. Vi svarar oftast inom 2 vardagar.", "Vanliga frågor", [
  ("Behöver jag internet?", "Nej. Alla marker finns i appen och fungerar offline. iCloud-synk kräver nätverk när den körs."),
  ("Vad ingår gratis och vad ingår i köpet?", "Från start är 20 marker, 1 kapitel och 12 ord öppna. Släpljus Plus är ett engångsköp som öppnar alla 320 marker, 12 kapitel och 140 ord, utan prenumeration. Det fungerar med Familjedelning."),
  ("Hur återställer jag köpet?", "Inställningar i appen eller köpskärmen → «Återställ köp». Använd samma Apple-ID som du köpte med."),
  ("Hur får jag pengarna tillbaka?", f"Återbetalning hanteras av Apple: {REFUND}."),
  ("Jag har hittat något på riktigt. Vad gör jag?", "Rör inget och gräv inte. Appen länkar till registren för kulturmiljö i Sverige och Norge, där du kan anmäla fyndet."),
  ("Hur nollställer jag mina framsteg?", "Ta bort appen och installera den igen; då raderas data på enheten. Data i iCloud hanterar du i iOS Inställningar.")], "Integritetspolicy"),
 "nb": ("Support", f"Spørsmål eller problemer? Skriv til {M}. Vi svarer vanligvis innen 2 virkedager.", "Vanlige spørsmål", [
  ("Trenger jeg internett?", "Nei. Alle mark ligger i appen og virker uten nett. iCloud-synkronisering krever nett når den kjører."),
  ("Hva er gratis, og hva er med i kjøpet?", "Fra start er 20 mark, 1 kapittel og 12 ord åpne. Streiflys Plus er et engangskjøp som åpner alle 320 mark, 12 kapitler og 140 ord, uten abonnement. Det fungerer med Familiedeling."),
  ("Hvordan gjenoppretter jeg kjøpet?", "Innstillinger i appen eller kjøpsskjermen → «Gjenopprett kjøp». Bruk samme Apple-ID som ved kjøpet."),
  ("Hvordan får jeg pengene tilbake?", f"Refusjon håndteres av Apple: {REFUND}."),
  ("Jeg har funnet noe på ekte. Hva gjør jeg?", "Rør ingenting og grav ikke. Appen lenker til registrene for kulturminner i Norge og Sverige, der du kan melde funnet."),
  ("Hvordan nullstiller jeg framgangen?", "Slett appen og installer den på nytt; da slettes dataene på enheten. Data i iCloud administrerer du i iOS Innstillinger.")], "Personvernerklæring"),
}
LANGS = ["sv", "nb"]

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
    f"<!doctype html><html lang='sv'><head><meta charset='utf-8'><title>{NAME} – läs fornlämningar</title><link rel='canonical' href='https://apps.baytech.nl/{SLUG}/'>"
    "<meta name='robots' content='noindex'><meta http-equiv='refresh' content='0;url=../'></head><body><a href='../'>" + f"{NAME} – läs fornlämningar</a></body></html>")
for f in (f"{SLUG}/index.html", f"{SLUG}/support/index.html"):
    s = open(f).read(); assert CONTACT in s and "Apple" in s, f
print("ok", SLUG)
