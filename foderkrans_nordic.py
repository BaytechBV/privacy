# Privacy and support pages for Foderkrans (foderkrans-nordic/), sv/da.
#   python3 foderkrans_nordic.py
import os
from build import CSS  # importing build also rewrites index.html: do not commit index.html (BILGI-GECMISI §1.3)

CONTACT = "utqsall@gmail.com"
OWNER = "Mustafa Utku Bayık"
UPDATED = "2026-12-31"
SLUG = "foderkrans-nordic"
NAME = "Foderkrans"
M = f"<a href='mailto:{CONTACT}'>{CONTACT}</a>"

P = {
 "sv": [("Integritetspolicy", "Senast uppdaterad"),
  ("Vem vi är", f"Appen ges ut av {OWNER}. Kontakt: {M}."),
  ("Vilka data appen hanterar", "Appen kräver inget konto hos oss. Dina svar, dina förväxlingar, dina framsteg och inställningar sparas på din enhet. "
   "Alla ramar, kapitel och ord finns i appen och hämtas inte från någon server. Widgeten med dagens ram läser en ramnyckel som appen delar med den på enheten, inget annat. "
   "Om iCloud är på synkas dina framsteg och förväxlingar till din privata iCloud-databas (Apples CloudKit) hos Apple, så att de följer med till dina andra enheter. Vi har ingen åtkomst till den. "
   "Vi har ingen egen server. Appen använder inte kamera, mikrofon, plats eller kontakter."),
  ("Användningsstatistik (Google Analytics for Firebase)", "För att se vilka delar av appen som används skickar appen anonyma användningshändelser till Google Analytics for Firebase "
   "(Google Ireland Ltd., Gordon House, Barrow Street, Dublin 4, Irland): vilka skärmar du öppnar och steg som första svaret, avklarat kapitel, visning av köpskärmen och köp. "
   "Firebase registrerar även tekniska data som appversion, iOS-version, enhetsmodell, land/region (härlett ur IP-adressen, som inte sparas) och ett slumpmässigt app-instans-ID. "
   "Dina enskilda svar skickas aldrig. Data kopplas inte till din identitet, appen använder inte reklam-ID (IDFA) och spårar dig inte. "
   "Rättslig grund: vårt berättigade intresse av att förbättra appen (GDPR art. 6.1 f). Google kan behandla data i USA (EU-US Data Privacy Framework). "
   "Händelsedata raderas efter 14 månader. Du kan stänga av statistiken i Inställningar."),
  ("Köp", "Engångsköpet hanteras helt av Apple via App Store. Vi får inte dina betalningsuppgifter."),
  ("Radera dina data", "När du tar bort appen raderas appens data på enheten. Data i din iCloud hanterar du i iOS Inställningar › [ditt namn] › iCloud › Hantera lagring."),
  ("Dina rättigheter", "Har du frågor om policyn eller dina data (GDPR art. 15–21), kontakta oss på adressen ovan. Vi lagrar inga data om dig på egna servrar."),
  ("Ändringar", "Vi kan ändra denna policy. Datumet ovan visar gällande version.")],
 "da": [("Privatlivspolitik", "Sidst opdateret"),
  ("Hvem vi er", f"Appen udgives af {OWNER}. Kontakt: {M}."),
  ("Hvilke data appen behandler", "Appen kræver ingen konto hos os. Dine svar, dine forvekslinger, dine fremskridt og indstillinger gemmes på din enhed. "
   "Alle tavler, kapitler og ord ligger i appen og hentes ikke fra nogen server. Widgetten med dagens tavle læser en tavlenøgle, som appen deler med den på enheden, intet andet. "
   "Er iCloud slået til, synkroniseres dine fremskridt og forvekslinger til din private iCloud-database (Apples CloudKit) hos Apple, så de følger med til dine andre enheder. Vi har ikke adgang til den. "
   "Vi har ingen egen server. Appen bruger ikke kamera, mikrofon, placering eller kontakter."),
  ("Brugsstatistik (Google Analytics for Firebase)", "For at se hvilke dele af appen der bruges, sender appen anonyme brugshændelser til Google Analytics for Firebase "
   "(Google Ireland Ltd., Gordon House, Barrow Street, Dublin 4, Irland): hvilke skærme du åbner, og trin som første svar, gennemført kapitel, visning af købsskærmen og køb. "
   "Firebase registrerer også tekniske data som appversion, iOS-version, enhedsmodel, land/region (udledt af IP-adressen, som ikke gemmes) og et tilfældigt app-instans-ID. "
   "Dine enkelte svar sendes aldrig. Data kobles ikke til din identitet, appen bruger ikke reklame-ID (IDFA) og sporer dig ikke. "
   "Retsgrundlag: vores legitime interesse i at forbedre appen (GDPR art. 6, stk. 1, litra f). Google kan behandle data i USA (EU-US Data Privacy Framework). "
   "Hændelsesdata slettes efter 14 måneder. Du kan slå statistikken fra i Indstillinger."),
  ("Køb", "Engangskøbet håndteres helt af Apple via App Store. Vi modtager ikke dine betalingsoplysninger."),
  ("Slet dine data", "Når du sletter appen, slettes appens data på enheden. Data i din iCloud administrerer du i iOS Indstillinger › [dit navn] › iCloud › Administrer lager."),
  ("Dine rettigheder", "Har du spørgsmål om politikken eller dine data (GDPR art. 15–21), kontakt os på adressen ovenfor. Vi gemmer ingen data om dig på egne servere."),
  ("Ændringer", "Vi kan ændre denne politik. Datoen ovenfor viser den gældende version.")],
}

REFUND = "<a href='https://reportaproblem.apple.com'>reportaproblem.apple.com</a>"
S = {
 "sv": ("Support", f"Frågor eller problem? Skriv till {M}. Vi svarar oftast inom 2 vardagar.", "Vanliga frågor", [
  ("Behöver jag internet?", "Nej. Alla ramar finns i appen och fungerar offline. iCloud-synk kräver nätverk när den körs."),
  ("Vad ingår gratis och vad ingår i köpet?", "Från start är 12 ramar, 1 kapitel och 15 ord öppna. Foderkrans Plus är ett engångsköp som öppnar alla 240 ramar, 12 kapitel och 180 ord, utan prenumeration."),
  ("Hur återställer jag köpet?", "Inställningar i appen → «Återställ köp». Använd samma Apple-ID som du köpte med."),
  ("Hur får jag pengarna tillbaka?", f"Återbetalning hanteras av Apple: {REFUND}."),
  ("Hur nollställer jag mina framsteg?", "Ta bort appen och installera den igen; då raderas data på enheten. Data i iCloud hanterar du i iOS Inställningar.")], "Integritetspolicy"),
 "da": ("Support", f"Spørgsmål eller problemer? Skriv til {M}. Vi svarer som regel inden for 2 hverdage.", "Ofte stillede spørgsmål", [
  ("Skal jeg bruge internet?", "Nej. Alle tavler ligger i appen og virker offline. iCloud-synkronisering kræver netværk, når den kører."),
  ("Hvad er gratis, og hvad er med i købet?", "Fra start er 12 tavler, 1 kapitel og 15 ord åbne. Foderkrans Plus er et engangskøb, der åbner alle 240 tavler, 12 kapitler og 180 ord, uden abonnement."),
  ("Hvordan gendanner jeg købet?", "Indstillinger i appen → «Gendan køb». Brug samme Apple-ID som ved købet."),
  ("Hvordan får jeg pengene tilbage?", f"Refusion håndteres af Apple: {REFUND}."),
  ("Hvordan nulstiller jeg mine fremskridt?", "Slet appen og installer den igen; så slettes dataene på enheden. Data i iCloud administrerer du i iOS Indstillinger.")], "Privatlivspolitik"),
}
LANGS = ["sv", "da"]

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
    f"<!doctype html><html lang='sv'><head><meta charset='utf-8'><title>{NAME} – läs yngelramen</title><link rel='canonical' href='https://apps.baytech.nl/{SLUG}/'>"
    "<meta name='robots' content='noindex'><meta http-equiv='refresh' content='0;url=../'></head><body><a href='../'>" + f"{NAME} – läs yngelramen</a></body></html>")
for f in (f"{SLUG}/index.html", f"{SLUG}/support/index.html"):
    s = open(f).read(); assert CONTACT in s and "Apple" in s, f
print("ok", SLUG)
