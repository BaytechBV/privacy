# Privacy and support pages for Ormslinga (runsten-nordic/), sv/da/nb.
#   python3 runsten_nordic.py
import os
from build import CSS  # importing build also rewrites index.html: do not commit index.html (BILGI-GECMISI §1.3)

CONTACT = "utqsall@gmail.com"
OWNER = "Mustafa Utku Bayık"
UPDATED = "2026-12-29"
SLUG = "runsten-nordic"
NAME = "Ormslinga"
M = f"<a href='mailto:{CONTACT}'>{CONTACT}</a>"

P = {
 "sv": [("Integritetspolicy", "Senast uppdaterad"),
  ("Vem vi är", f"Appen ges ut av {OWNER}. Kontakt: {M}."),
  ("Vilka data appen hanterar", "Appen kräver inget konto hos oss. Dina lästa stenar, ljudval, övningsresultat och inställningar sparas på din enhet. "
   "Allt innehåll (stenar, ord och förklaringar) finns i appen och fungerar utan internet. Appen använder inte mikrofon, kamera, plats, kontakter eller hälsodata och synkar inget till någon molntjänst. "
   "Har du slagit på säkerhetskopiering av enheten ingår appens data i din egen iOS-säkerhetskopia, som Apple hanterar. Vi har ingen server och får aldrig tillgång till dessa data."),
  ("Användningsstatistik (Google Analytics for Firebase)", "För att se vilka delar av appen som används skickar appen anonyma användningshändelser till Google Analytics for Firebase "
   "(Google Ireland Ltd., Gordon House, Barrow Street, Dublin 4, Irland): vilka skärmar du öppnar och steg som läst sten, avklarad övning, visning av köpskärmen och köp. "
   "Firebase registrerar även tekniska data som appversion, iOS-version, enhetsmodell, land/region (härlett ur IP-adressen, som inte sparas) och ett slumpmässigt app-instans-ID. "
   "Dina val och svar skickas aldrig. Data kopplas inte till din identitet, appen använder inte reklam-ID (IDFA) och spårar dig inte. "
   "Rättslig grund: vårt berättigade intresse av att förbättra appen (GDPR art. 6.1 f). Google kan behandla data i USA (EU-US Data Privacy Framework). "
   "Händelsedata raderas efter 14 månader. Du kan stänga av statistiken i Källor och inställningar."),
  ("Aviseringar", "Appen skickar inga aviseringar och ber inte om någon behörighet."),
  ("Köp", "Engångsköpet hanteras helt av Apple via App Store. Vi får inte dina betalningsuppgifter."),
  ("Radera dina data", "När du tar bort appen raderas appens data på enheten. Säkerhetskopior hanterar du i iOS Inställningar."),
  ("Dina rättigheter", "Har du frågor om policyn eller dina data (GDPR art. 15–21), kontakta oss på adressen ovan. Vi lagrar inga data om dig på egna servrar."),
  ("Ändringar", "Vi kan ändra denna policy. Datumet ovan visar gällande version.")],
 "da": [("Privatlivspolitik", "Sidst opdateret"),
  ("Hvem vi er", f"Appen udgives af {OWNER}. Kontakt: {M}."),
  ("Hvilke data appen behandler", "Appen kræver ingen konto hos os. Dine læste sten, lydvalg, øvelsesresultater og indstillinger gemmes på din enhed. "
   "Alt indhold (sten, ord og forklaringer) ligger i appen og virker uden internet. Appen bruger ikke mikrofon, kamera, placering, kontakter eller sundhedsdata og synkroniserer intet til nogen skytjeneste. "
   "Har du slået sikkerhedskopiering af enheden til, indgår appens data i din egen iOS-sikkerhedskopi, som Apple håndterer. Vi har ingen server og får aldrig adgang til disse data."),
  ("Brugsstatistik (Google Analytics for Firebase)", "For at se, hvilke dele af appen der bruges, sender appen anonyme brugshændelser til Google Analytics for Firebase "
   "(Google Ireland Ltd., Gordon House, Barrow Street, Dublin 4, Irland): hvilke skærme du åbner, og trin som læst sten, gennemført øvelse, visning af købsskærmen og køb. "
   "Firebase registrerer også tekniske data som appversion, iOS-version, enhedsmodel, land/område (udledt af IP-adressen, som ikke gemmes) og et tilfældigt app-instans-id. "
   "Dine valg og svar sendes aldrig. Data kobles ikke til din identitet, appen bruger ikke reklame-id (IDFA) og sporer dig ikke. "
   "Retsgrundlag: vores legitime interesse i at forbedre appen (GDPR art. 6, stk. 1, litra f). Google kan behandle data i USA (EU-US Data Privacy Framework). "
   "Hændelsesdata slettes efter 14 måneder. Du kan slå statistikken fra under Kilder og indstillinger."),
  ("Notifikationer", "Appen sender ingen notifikationer og beder ikke om nogen tilladelse."),
  ("Køb", "Engangskøbet håndteres helt af Apple via App Store. Vi får ikke dine betalingsoplysninger."),
  ("Slet dine data", "Når du sletter appen, slettes appens data på enheden. Sikkerhedskopier administrerer du i iOS Indstillinger."),
  ("Dine rettigheder", "Har du spørgsmål om politikken eller dine data (GDPR art. 15–21), så kontakt os på adressen ovenfor. Vi gemmer ingen data om dig på egne servere."),
  ("Ændringer", "Vi kan ændre denne politik. Datoen ovenfor viser den gældende version.")],
 "nb": [("Personvernerklæring", "Sist oppdatert"),
  ("Hvem vi er", f"Appen er utgitt av {OWNER}. Kontakt: {M}."),
  ("Hvilke data appen behandler", "Appen krever ingen konto hos oss. Steinene du har lest, lydvalg, øvingsresultater og innstillinger lagres på enheten din. "
   "Alt innhold (steiner, ord og forklaringer) ligger i appen og fungerer uten internett. Appen bruker ikke mikrofon, kamera, posisjon, kontakter eller helsedata og synkroniserer ingenting til noen skytjeneste. "
   "Har du slått på sikkerhetskopiering av enheten, inngår appens data i din egen iOS-sikkerhetskopi, som Apple håndterer. Vi har ingen server og får aldri tilgang til disse dataene."),
  ("Bruksstatistikk (Google Analytics for Firebase)", "For å se hvilke deler av appen som brukes, sender appen anonyme brukshendelser til Google Analytics for Firebase "
   "(Google Ireland Ltd., Gordon House, Barrow Street, Dublin 4, Irland): hvilke skjermer du åpner, og trinn som lest stein, fullført øving, visning av kjøpsskjermen og kjøp. "
   "Firebase registrerer også tekniske data som appversjon, iOS-versjon, enhetsmodell, land/region (utledet fra IP-adressen, som ikke lagres) og en tilfeldig app-instans-ID. "
   "Valgene og svarene dine sendes aldri. Data kobles ikke til identiteten din, appen bruker ikke reklame-ID (IDFA) og sporer deg ikke. "
   "Rettslig grunnlag: vår berettigede interesse i å forbedre appen (GDPR art. 6 nr. 1 bokstav f). Google kan behandle data i USA (EU-US Data Privacy Framework). "
   "Hendelsesdata slettes etter 14 måneder. Du kan slå av statistikken under Kilder og innstillinger."),
  ("Varsler", "Appen sender ingen varsler og ber ikke om noen tillatelse."),
  ("Kjøp", "Engangskjøpet håndteres helt av Apple via App Store. Vi får ikke betalingsopplysningene dine."),
  ("Slette dataene dine", "Når du sletter appen, slettes appens data på enheten. Sikkerhetskopier administrerer du i iOS-innstillinger."),
  ("Dine rettigheter", "Har du spørsmål om erklæringen eller dataene dine (GDPR art. 15–21), kontakt oss på adressen ovenfor. Vi lagrer ingen data om deg på egne servere."),
  ("Endringer", "Vi kan endre denne erklæringen. Datoen ovenfor viser gjeldende versjon.")],
}

REFUND = "<a href='https://reportaproblem.apple.com'>reportaproblem.apple.com</a>"
S = {
 "sv": ("Support", f"Frågor eller problem? Skriv till {M}. Vi svarar oftast inom 2 vardagar.", "Vanliga frågor", [
  ("Behöver jag internet?", "Nej. Allt innehåll finns i appen och fungerar offline."),
  ("Vad ingår gratis och vad ingår i köpet?", "Du kan prova 4 stenar, 23 övningar och 23 ordkort. Engångsköpet öppnar allt innehåll, utan prenumeration."),
  ("Hur återställer jag köpet?", "Källor och inställningar i appen → «Återställ köp». Använd samma Apple-ID som du köpte med."),
  ("Hur får jag pengarna tillbaka?", f"Återbetalning hanteras av Apple: {REFUND}."),
  ("Får jag röra vid runstenen?", "Nej. Runstenar är skyddade fornlämningar: titta, men rör inte ristningen och måla eller gnugga inte."),
  ("Hur nollställer jag mina framsteg?", "Ta bort appen och installera den igen; då raderas data på enheten.")], "Integritetspolicy"),
 "da": ("Support", f"Spørgsmål eller problemer? Skriv til {M}. Vi svarer som regel inden for 2 hverdage.", "Ofte stillede spørgsmål", [
  ("Skal jeg have internet?", "Nej. Alt indhold ligger i appen og virker offline."),
  ("Hvad er gratis, og hvad er med i købet?", "Du kan prøve 4 sten, 23 øvelser og 23 ordkort. Engangskøbet åbner alt indhold, uden abonnement."),
  ("Hvordan gendanner jeg mit køb?", "Kilder og indstillinger i appen → »Gendan køb«. Brug det samme Apple-id, som du købte med."),
  ("Hvordan får jeg pengene tilbage?", f"Refusion håndteres af Apple: {REFUND}."),
  ("Må jeg røre ved runestenen?", "Nej. Runesten er beskyttede fortidsminder: kig, men rør ikke ved ristningen, og mal eller gnid ikke."),
  ("Hvordan nulstiller jeg mine fremskridt?", "Slet appen og installer den igen; så slettes data på enheden.")], "Privatlivspolitik"),
 "nb": ("Support", f"Spørsmål eller problemer? Skriv til {M}. Vi svarer som regel innen 2 virkedager.", "Vanlige spørsmål", [
  ("Trenger jeg internett?", "Nei. Alt innhold ligger i appen og fungerer offline."),
  ("Hva er gratis, og hva er med i kjøpet?", "Du kan prøve 4 steiner, 23 øvinger og 23 ordkort. Engangskjøpet åpner alt innhold, uten abonnement."),
  ("Hvordan gjenoppretter jeg kjøpet?", "Kilder og innstillinger i appen → «Gjenopprett kjøp». Bruk samme Apple-ID som du kjøpte med."),
  ("Hvordan får jeg pengene tilbake?", f"Refusjon håndteres av Apple: {REFUND}."),
  ("Kan jeg ta på runesteinen?", "Nei. Runesteiner er verna kulturminner: se, men ikke rør innskriften, og ikke mal eller gni."),
  ("Hvordan nullstiller jeg fremgangen min?", "Slett appen og installer den på nytt; da slettes dataene på enheten.")], "Personvernerklæring"),
}
LANGS = ["sv", "da", "nb"]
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
APPID = "6853831146"
STORE = f"https://apps.apple.com/app/id{APPID}?pt=322891&ct=web&mt=8"
BASE = f"https://apps.baytech.nl/{SLUG}/"
L = {
 "sv": ("sv", "Läs 59 runstenar själv", "Följ slingan med fingret, välj ljudet under varje runa och läs hela meningen på svenska. Stenar från Sverige, Danmark och Norge.",
        ["Följ slingan: runorna landar på rad.", "Välj ljudet under runan och se ordet bli till.", "Ord du har läst lyser redan på nästa sten.", "Allt finns i appen och fungerar utan internet."], "Hämta i App Store", "Integritetspolicy", "Support"),
 "da": ("da", "Læs 59 runesten selv", "Følg slyngen med fingeren, vælg lyden under hver rune og læs hele sætningen på dansk. Sten fra Danmark, Sverige og Norge.",
        ["Følg slyngen: runerne lander på række.", "Vælg lyden under runen, og se ordet blive til.", "Ord, du har læst, lyser allerede på næste sten.", "Alt ligger i appen og virker uden internet."], "Hent i App Store", "Privatlivspolitik", "Support"),
 "no": ("nb", "Les 59 runesteiner selv", "Følg slyngen med fingeren, velg lyden under hver rune og les hele setningen på norsk. Steiner fra Norge, Sverige og Danmark.",
        ["Følg slyngen: runene lander på rad.", "Velg lyden under runen og se ordet bli til.", "Ord du har lest, lyser allerede på neste stein.", "Alt ligger i appen og fungerer uten internett."], "Last ned i App Store", "Personvernerklæring", "Support"),
}
STYLE = (":root{--bg:#171412;--fg:#f2eee8;--mu:#bdb4aa;--ac:#a6ffd2}body{margin:0;background:var(--bg);color:var(--fg);font:17px/1.6 -apple-system,system-ui,sans-serif}"
         "main{max-width:880px;margin:0 auto;padding:24px 16px}nav a{margin-right:14px}a{color:var(--ac)}h1{font-size:2em;line-height:1.2;margin:.6em 0 .3em}"
         ".btn{display:inline-block;background:var(--ac);color:#1a1614;font-weight:700;padding:12px 22px;border-radius:12px;text-decoration:none}"
         ".sh{display:flex;gap:12px;overflow-x:auto;margin:24px 0}.sh img{width:240px;height:auto;border-radius:14px}section{margin-bottom:48px}footer{color:var(--mu);font-size:.9em}")
secs = []
for key, (lang, h1, lead, points, cta, priv, sup) in L.items():
    imgs = "".join(f"<img src='{key}-{n}.jpg' width='480' height='1043' alt='{NAME}: {h1}' loading='lazy'>" for n in ("01", "02", "03"))
    secs.append(f"<section id='{lang}' lang='{lang}'>" + (f"<h1>{NAME} – {h1}</h1>" if key == "sv" else f"<h2>{NAME} – {h1}</h2>")
                + f"<p>{lead}</p><p><a class='btn' href='{STORE}'>{cta}</a></p><div class='sh'>{imgs}</div><ul>" + "".join(f"<li>{p}</li>" for p in points)
                + f"</ul><p><a href='../#{lang}'>{priv}</a> · <a href='../support/#{lang}'>{sup}</a></p></section>")
title = f"{NAME} – läs runstenar själv"
desc = L["sv"][2]
open(f"{SLUG}/app/index.html", "w").write(
    f"<!doctype html><html lang='sv'><head><meta charset='utf-8'><meta name='viewport' content='width=device-width,initial-scale=1'><title>{title}</title>"
    f"<meta name='description' content='{desc}'><meta name='apple-itunes-app' content='app-id={APPID}'><link rel='canonical' href='{BASE}app/'>"
    f"<meta property='og:type' content='website'><meta property='og:title' content='{title}'><meta property='og:description' content='{desc}'>"
    f"<meta property='og:url' content='{BASE}app/'><meta property='og:image' content='{BASE}app/sv-01.jpg'><style>{STYLE}</style></head><body><main>"
    "<nav><a href='#sv'>SV</a><a href='#da'>DA</a><a href='#nb'>NB</a></nav>" + "".join(secs) + f"<footer>{OWNER}</footer></main></body></html>")
for f in (f"{SLUG}/index.html", f"{SLUG}/support/index.html"):
    s = open(f).read(); assert CONTACT in s and "Apple" in s and "CloudKit" not in s, f
print("ok", SLUG)
