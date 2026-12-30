# Privacy and support pages for Avdrift (avdrift-se/), sv.
#   python3 avdrift_se.py
import os
from build import CSS  # importing build also rewrites index.html: do not commit index.html (BILGI-GECMISI §1.3)

CONTACT = "utqsall@gmail.com"
OWNER = "Mustafa Utku Bayık"
UPDATED = "2026-12-30"
SLUG = "avdrift-se"
NAME = "Avdrift"
M = f"<a href='mailto:{CONTACT}'>{CONTACT}</a>"
REFUND = "<a href='https://reportaproblem.apple.com'>reportaproblem.apple.com</a>"

P = [("Integritetspolicy", "Senast uppdaterad"),
 ("Vem vi är", f"Appen ges ut av {OWNER}. Kontakt: {M}."),
 ("Vilka data appen hanterar", "Appen kräver inget konto hos oss. Alla flygningar, frågor och lektioner finns i appen och hämtas inte från någon server. "
  "Dina framsteg, dina svar och inställningar sparas på din enhet. Appen använder inte plats, kamera, mikrofon, kontakter, hälsodata eller foton."),
 ("iCloud", "Om du är inloggad på iCloud kan dina framsteg synkas mellan dina egna enheter via Apples CloudKit, i din privata iCloud-databas. "
  "Datan ligger i ditt eget iCloud-konto; vi har ingen server och får aldrig tillgång till den. Är iCloud avstängt sparas framstegen bara på enheten."),
 ("Användningsstatistik (Google Analytics for Firebase)", "För att se vilka delar av appen som används skickar appen anonyma användningshändelser till Google Analytics for Firebase "
  "(Google Ireland Ltd., Gordon House, Barrow Street, Dublin 4, Irland): vilka skärmar du öppnar och steg som första flygningen, visning av köpskärmen och köp. "
  "Firebase registrerar även tekniska data som appversion, iOS-version, enhetsmodell, land/region (härlett ur IP-adressen, som inte sparas) och ett slumpmässigt app-instans-ID. "
  "Dina linjer, svar och resultat skickas aldrig. Data kopplas inte till din identitet, appen använder inte reklam-ID (IDFA) och spårar dig inte. "
  "Rättslig grund: vårt berättigade intresse av att förbättra appen (GDPR art. 6.1 f). Google kan behandla data i USA (EU-US Data Privacy Framework). "
  "Händelsedata raderas efter 14 månader. Du kan stänga av statistiken i Inställningar."),
 ("Köp", "Engångsköpet hanteras helt av Apple via App Store. Vi får inte dina betalningsuppgifter."),
 ("Radera dina data", "När du tar bort appen raderas appens data på enheten. Data i iCloud och säkerhetskopior hanterar du i iOS Inställningar."),
 ("Viktigt om användning", "Avdrift är en övning i vindtriangeln och navigeringsteori. Appen är ingen flygplanering, inget navigeringsstöd för verkliga flygningar och ersätter inte utbildning hos en godkänd flygskola."),
 ("Dina rättigheter", "Har du frågor om policyn eller dina data (GDPR art. 15–21), kontakta oss på adressen ovan. Vi lagrar inga data om dig på egna servrar."),
 ("Ändringar", "Vi kan ändra denna policy. Datumet ovan visar gällande version.")]

S = ("Support", f"Frågor eller problem? Skriv till {M}. Vi svarar oftast inom 2 vardagar.", "Vanliga frågor", [
 ("Behöver jag internet?", "Nej. Allt innehåll finns i appen och fungerar offline."),
 ("Vad ingår gratis och vad ingår i köpet?", "Gratisdelen innehåller ett urval flygningar, frågor och lektioner. Engångsköpet öppnar allt innehåll, utan prenumeration."),
 ("Hur återställer jag köpet?", "Inställningar i appen → «Återställ köp». Använd samma Apple-ID som du köpte med."),
 ("Hur får jag pengarna tillbaka?", f"Återbetalning hanteras av Apple: {REFUND}."),
 ("Kan jag använda appen i flygplanet?", "Nej. Avdrift är en övning i teori, inget navigeringsstöd för verkliga flygningar."),
 ("Hur nollställer jag mina framsteg?", "Ta bort appen och installera den igen; då raderas data på enheten. Data i iCloud raderas under iOS Inställningar → iCloud → Hantera lagring.")], "Integritetspolicy")

def page(title, body):
    return (f"<!doctype html><html lang='sv'><head><meta charset='utf-8'><meta name='viewport' content='width=device-width,initial-scale=1'>"
            f"<title>{title}</title><style>{CSS}</style></head><body>{body}</body></html>")

(h, upd), *rest = P
os.makedirs(f"{SLUG}/support", exist_ok=True)
os.makedirs(f"{SLUG}/app", exist_ok=True)
open(f"{SLUG}/index.html", "w").write(page(f"{NAME} – Privacy", f"<section id='sv' lang='sv'><h1>{h} – {NAME}</h1><p class='mu'>{upd}: {UPDATED}</p>"
    + "".join(f"<h2>{a}</h2><p>{b}</p>" for a, b in rest) + "</section>"))
h, contact, faq, qs, priv = S
open(f"{SLUG}/support/index.html", "w").write(page(f"{NAME} – Support", f"<section id='sv' lang='sv'><h1>{h} – {NAME}</h1><p>{contact}</p><h2>{faq}</h2>"
    + "".join(f"<p><b>{q}</b><br>{a}</p>" for q, a in qs) + f"<p><a href='../'>{priv}</a></p></section>"))
open(f"{SLUG}/app/index.html", "w").write(
    f"<!doctype html><html lang='sv'><head><meta charset='utf-8'><title>{NAME} – flygnavigation</title><link rel='canonical' href='https://apps.baytech.nl/{SLUG}/'>"
    "<meta name='robots' content='noindex'><meta http-equiv='refresh' content='0;url=../'></head><body><a href='../'>" + f"{NAME} – flygnavigation</a></body></html>")
for f in (f"{SLUG}/index.html", f"{SLUG}/support/index.html"):
    s = open(f).read(); assert CONTACT in s and "Apple" in s, f
print("ok", SLUG)
