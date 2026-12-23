# Privacy and support pages for Målremsa (malremsa-nordic/), sv/nb/da/fi.
#   python3 malremsa_nordic.py
import os
from build import CSS  # importing build also rewrites index.html: do not commit index.html (BILGI-GECMISI §1.3)

CONTACT = "utqsall@gmail.com"
OWNER = "Mustafa Utku Bayık"
UPDATED = "2026-12-23"
SLUG = "malremsa-nordic"
NAME = "Målremsa"
M = f"<a href='mailto:{CONTACT}'>{CONTACT}</a>"

P = {
 "sv": [("Integritetspolicy", "Senast uppdaterad"),
  ("Vem vi är", f"Appen ges ut av {OWNER}. Kontakt: {M}."),
  ("Vilka data appen hanterar", "Appen kräver inget konto hos oss. Dina tävlingar – deltagarnas namn och nummer, klasser, passagetider, resultat och anteckningar – sparas på din enhet. "
   "Är du inloggad på iCloud sparas de även i ditt eget iCloud-konto (Apple CloudKit), så att de synkas mellan dina enheter. Vi har ingen server och får aldrig tillgång till dessa data. "
   "Deltagarnas namn, även barns, är din egen lista och lämnar aldrig din enhet och ditt iCloud via oss."),
  ("Kamera och bilder", "Kameran är valfri och av som standard. Är den på, tar appen en liten bild vid varje tryck så att du kan se vem som kom först. Bilderna sparas bara på enheten (utanför iCloud och säkerhetskopior), tas inte med i PDF-filer och kan raderas när som helst, till exempel med «Radera rutorna» efter tävlingen. "
   "Numret i bilden läses på telefonen och är bara ett förslag; ingenting skickas till oss."),
  ("PDF och delning", "Resultat och listor skapas på telefonen. Du bestämmer själv om och hur de delas. För barn upp till 10 år finns en lista utan ordning och utan tider; den med tider är bara avsedd för utskrift till anslagstavlan."),
  ("Användningsstatistik (Google Analytics for Firebase)", "För att se vilka delar av appen som används skickar appen anonyma användningshändelser till Google Analytics for Firebase "
   "(Google Ireland Ltd., Gordon House, Barrow Street, Dublin 4, Irland): vilka skärmar du öppnar, vilka knappar du trycker på och steg som första tävling, första passage, första PDF och köp. "
   "Firebase registrerar även tekniska data som appversion, iOS-version, enhetsmodell, land/region (härlett ur IP-adressen, som inte sparas) och ett slumpmässigt app-instans-ID. "
   "Namn, nummer, bilder, tider och fritext skickas aldrig. Data kopplas inte till din identitet, appen använder inte reklam-ID (IDFA) och spårar dig inte. "
   "Rättslig grund: vårt berättigade intresse av att förbättra appen (GDPR art. 6.1 f). Google kan behandla data i USA (EU-US Data Privacy Framework). "
   "Händelsedata raderas efter 14 månader. Du kan stänga av statistiken i Inställningar."),
  ("Köp", "Engångsköpet hanteras helt av Apple via App Store. Vi får inte dina betalningsuppgifter."),
  ("Radera dina data", "Radera en tävling i appen så försvinner den, även från iCloud. När du tar bort appen raderas data på enheten. Data i iCloud kan du radera under Inställningar → [ditt namn] → iCloud → Hantera lagring."),
  ("Dina rättigheter", "Har du frågor om policyn eller dina data (GDPR art. 15–21), kontakta oss på adressen ovan. Vi lagrar inga data om dig på egna servrar."),
  ("Ändringar", "Vi kan ändra denna policy. Datumet ovan visar gällande version.")],
 "nb": [("Personvernerklæring", "Sist oppdatert"),
  ("Hvem vi er", f"Appen er utgitt av {OWNER}. Kontakt: {M}."),
  ("Hvilke data appen behandler", "Appen krever ingen konto hos oss. Konkurransene dine – deltakernes navn og numre, klasser, passeringstider, resultater og notater – lagres på enheten din. "
   "Er du logget inn på iCloud, lagres de også i din egen iCloud-konto (Apple CloudKit), slik at de synkes mellom enhetene dine. Vi har ingen server og får aldri tilgang til disse dataene. "
   "Deltakernes navn, også barns, er din egen liste og forlater aldri enheten og iCloud-kontoen din via oss."),
  ("Kamera og bilder", "Kameraet er valgfritt og av som standard. Er det på, tar appen et lite bilde ved hvert trykk, slik at du kan se hvem som kom først. Bildene lagres bare på enheten (utenfor iCloud og sikkerhetskopi), tas ikke med i PDF-er og kan slettes når som helst, for eksempel med «Slett rutene» etter konkurransen. "
   "Nummeret i bildet leses på telefonen og er bare et forslag; ingenting sendes til oss."),
  ("PDF og deling", "Resultater og lister lages på telefonen. Du bestemmer selv om og hvordan de deles. For barn til og med 10 år finnes en liste uten rangering og uten tider; den med tider er bare ment for utskrift til oppslagstavlen."),
  ("Bruksstatistikk (Google Analytics for Firebase)", "For å se hvilke deler av appen som brukes, sender appen anonyme brukshendelser til Google Analytics for Firebase "
   "(Google Ireland Ltd., Gordon House, Barrow Street, Dublin 4, Irland): hvilke skjermer du åpner, hvilke knapper du trykker på og trinn som første konkurranse, første passering, første PDF og kjøp. "
   "Firebase registrerer også tekniske data som appversjon, iOS-versjon, enhetsmodell, land/region (utledet av IP-adressen, som ikke lagres) og en tilfeldig app-instans-ID. "
   "Navn, numre, bilder, tider og fritekst sendes aldri. Dataene knyttes ikke til identiteten din, appen bruker ikke reklame-ID (IDFA) og sporer deg ikke. "
   "Rettslig grunnlag: vår berettigede interesse i å forbedre appen (GDPR art. 6 nr. 1 bokstav f). Google kan behandle data i USA (EU-US Data Privacy Framework). "
   "Hendelsesdata slettes etter 14 måneder. Du kan slå statistikken av i Innstillinger."),
  ("Kjøp", "Engangskjøpet håndteres helt av Apple via App Store. Vi får ikke betalingsopplysningene dine."),
  ("Slette data", "Slett en konkurranse i appen, så forsvinner den, også fra iCloud. Når du sletter appen, slettes dataene på enheten. Data i iCloud kan du slette under Innstillinger → [navnet ditt] → iCloud → Administrer lagring."),
  ("Dine rettigheter", "Har du spørsmål om erklæringen eller dataene dine (GDPR art. 15–21), kontakt oss på adressen over. Vi lagrer ingen data om deg på egne servere."),
  ("Endringer", "Vi kan endre denne erklæringen. Datoen over viser gjeldende versjon.")],
 "da": [("Privatlivspolitik", "Sidst opdateret"),
  ("Hvem vi er", f"Appen udgives af {OWNER}. Kontakt: {M}."),
  ("Hvilke data appen behandler", "Appen kræver ingen konto hos os. Dine løb – deltagernes navne og numre, klasser, passagetider, resultater og noter – gemmes på din enhed. "
   "Er du logget ind på iCloud, gemmes de også i din egen iCloud-konto (Apple CloudKit), så de synkroniseres mellem dine enheder. Vi har ingen server og får aldrig adgang til disse data. "
   "Deltagernes navne, også børns, er din egen liste og forlader aldrig din enhed og din iCloud via os."),
  ("Kamera og billeder", "Kameraet er valgfrit og slået fra som standard. Er det slået til, tager appen et lille billede ved hvert tryk, så du kan se, hvem der kom først. Billederne gemmes kun på enheden (uden for iCloud og sikkerhedskopi), kommer ikke med i PDF-filer og kan slettes når som helst, fx med »Slet felterne« efter løbet. "
   "Nummeret i billedet læses på telefonen og er kun et forslag; intet sendes til os."),
  ("PDF og deling", "Resultater og lister laves på telefonen. Du bestemmer selv, om og hvordan de deles. For børn til og med 10 år findes en liste uden rækkefølge og uden tider; den med tider er kun til udskrift til opslagstavlen."),
  ("Brugsstatistik (Google Analytics for Firebase)", "For at se, hvilke dele af appen der bruges, sender appen anonyme brugshændelser til Google Analytics for Firebase "
   "(Google Ireland Ltd., Gordon House, Barrow Street, Dublin 4, Irland): hvilke skærme du åbner, hvilke knapper du trykker på og trin som første løb, første passage, første PDF og køb. "
   "Firebase registrerer også tekniske data som appversion, iOS-version, enhedsmodel, land/region (udledt af IP-adressen, som ikke gemmes) og et tilfældigt app-instans-id. "
   "Navne, numre, billeder, tider og fri tekst sendes aldrig. Dataene kobles ikke til din identitet, appen bruger ikke reklame-id'et (IDFA) og sporer dig ikke. "
   "Retsgrundlag: vores legitime interesse i at forbedre appen (GDPR art. 6, stk. 1, litra f). Google kan behandle data i USA (EU-US Data Privacy Framework). "
   "Hændelsesdata slettes efter 14 måneder. Du kan slå statistikken fra i Indstillinger."),
  ("Køb", "Engangskøbet håndteres helt af Apple via App Store. Vi modtager ikke dine betalingsoplysninger."),
  ("Slet dine data", "Slet et løb i appen, så forsvinder det, også fra iCloud. Når du sletter appen, slettes dataene på enheden. Data i iCloud kan du slette under Indstillinger → [dit navn] → iCloud → Administrer lagring."),
  ("Dine rettigheder", "Har du spørgsmål om politikken eller dine data (GDPR art. 15–21), så kontakt os på adressen ovenfor. Vi gemmer ingen data om dig på egne servere."),
  ("Ændringer", "Vi kan ændre denne politik. Datoen ovenfor viser den gældende version.")],
 "fi": [("Tietosuojaseloste", "Päivitetty"),
  ("Rekisterinpitäjä", f"Sovelluksen julkaisija on {OWNER}. Yhteystiedot: {M}."),
  ("Mitä tietoja sovellus käsittelee", "Sovellus ei vaadi tiliä meillä. Kilpailusi – osallistujien nimet ja numerot, sarjat, ohitusajat, tulokset ja muistiinpanot – tallennetaan laitteellesi. "
   "Jos olet kirjautunut iCloudiin, ne tallennetaan myös omaan iCloud-tiliisi (Apple CloudKit), jotta ne synkronoituvat laitteidesi välillä. Meillä ei ole palvelinta, emmekä koskaan näe näitä tietoja. "
   "Osallistujien nimet, myös lasten, ovat sinun omaa listaasi, eivätkä ne lähde laitteeltasi tai iCloudistasi meidän kauttamme."),
  ("Kamera ja kuvat", "Kamera on valinnainen ja oletuksena pois päältä. Kun se on päällä, sovellus ottaa pienen kuvan jokaisella napautuksella, jotta näet, kuka tuli ensin. Kuvat tallennetaan vain laitteelle (iCloudin ja varmuuskopion ulkopuolelle), niitä ei liitetä PDF-tiedostoihin ja ne voi poistaa milloin tahansa, esimerkiksi kilpailun jälkeen ”Poista ruudut” -toiminnolla. "
   "Kuvan numero luetaan puhelimessa ja on vain ehdotus; mitään ei lähetetä meille."),
  ("PDF ja jakaminen", "Tulokset ja listat luodaan puhelimessa. Päätät itse, jaatko ne ja miten. Enintään 10-vuotiaille on lista ilman järjestystä ja ilman aikoja; aikoja sisältävä lista on tarkoitettu vain ilmoitustaululle tulostettavaksi."),
  ("Käyttötilastot (Google Analytics for Firebase)", "Nähdäksemme, mitä sovelluksen osia käytetään, sovellus lähettää nimettömiä käyttötapahtumia Google Analytics for Firebaseen "
   "(Google Ireland Ltd., Gordon House, Barrow Street, Dublin 4, Irlanti): mitä näkymiä avaat, mitä painikkeita napautat sekä vaiheet kuten ensimmäinen kilpailu, ensimmäinen ohitus, ensimmäinen PDF ja osto. "
   "Firebase kirjaa myös teknisiä tietoja, kuten sovellus- ja iOS-version, laitemallin, maan/alueen (päätelty IP-osoitteesta, jota ei tallenneta) ja satunnaisen sovellusinstanssin tunnuksen. "
   "Nimiä, numeroita, kuvia, aikoja tai vapaata tekstiä ei koskaan lähetetä. Tietoja ei yhdistetä henkilöllisyyteesi, sovellus ei käytä mainostunnistetta (IDFA) eikä seuraa sinua. "
   "Oikeusperuste: oikeutettu etumme kehittää sovellusta (GDPR 6 artiklan 1 kohdan f alakohta). Google voi käsitellä tietoja Yhdysvalloissa (EU–US Data Privacy Framework). "
   "Tapahtumatiedot poistetaan 14 kuukauden kuluttua. Voit kytkeä tilastot pois Asetuksista."),
  ("Ostot", "Kertaosto käsitellään kokonaan Applen App Storessa. Emme saa maksutietojasi."),
  ("Tietojen poistaminen", "Poista kilpailu sovelluksessa, niin se häviää myös iCloudista. Kun poistat sovelluksen, laitteen tiedot poistetaan. iCloud-tiedot voit poistaa kohdassa Asetukset → [nimesi] → iCloud → Hallitse tallennustilaa."),
  ("Oikeutesi", "Jos sinulla on kysyttävää selosteesta tai tiedoistasi (GDPR 15–21 artikla), ota yhteyttä yllä olevaan osoitteeseen. Emme tallenna sinusta tietoja omille palvelimillemme."),
  ("Muutokset", "Voimme päivittää tätä selostetta. Yllä oleva päivämäärä kertoo voimassa olevan version.")],
}

REFUND = "<a href='https://reportaproblem.apple.com'>reportaproblem.apple.com</a>"
S = {
 "sv": ("Support", f"Frågor eller problem? Skriv till {M}. Vi svarar oftast inom 2 vardagar.", "Vanliga frågor", [
  ("Tappar appen tider om jag får ett samtal eller låser skärmen?", "Nej. Varje tryck sparas direkt med tidpunkten, oberoende av skärmen. Efter en omstart visas vad som sparats."),
  ("Måste jag skriva in numret vid målgång?", "Nej. Tryck när löparen passerar och sätt numret efteråt, i lugn och ro."),
  ("Är tiderna officiella?", "Nej. Målremsa är manuell tidtagning med telefon och ersätter inte målfoto eller förbundets utrustning."),
  ("Hur återställer jag köpet?", "Inställningar i appen → «Återställ köp». Använd samma Apple-ID som du köpte med."),
  ("Hur får jag pengarna tillbaka?", f"Återbetalning hanteras av Apple: {REFUND}.")], "Integritetspolicy"),
 "nb": ("Support", f"Spørsmål eller problemer? Skriv til {M}. Vi svarer som regel innen 2 virkedager.", "Vanlige spørsmål", [
  ("Mister appen tider hvis jeg får en telefon eller skjermen låses?", "Nei. Hvert trykk lagres med en gang med tidspunktet, uavhengig av skjermen. Etter en omstart vises det som er lagret."),
  ("Må jeg skrive inn nummeret i mål?", "Nei. Trykk når løperen passerer og sett nummeret etterpå, i ro og mak."),
  ("Er tidene offisielle?", "Nei. Målremsa er manuell tidtaking med telefon og erstatter ikke målfoto eller forbundets utstyr."),
  ("Hvordan gjenoppretter jeg kjøpet?", "Innstillinger i appen → «Gjenopprett kjøp». Bruk samme Apple-ID som du kjøpte med."),
  ("Hvordan får jeg pengene tilbake?", f"Refusjon håndteres av Apple: {REFUND}.")], "Personvernerklæring"),
 "da": ("Support", f"Spørgsmål eller problemer? Skriv til {M}. Vi svarer som regel inden for 2 hverdage.", "Ofte stillede spørgsmål", [
  ("Mister appen tider, hvis jeg får et opkald, eller skærmen låser?", "Nej. Hvert tryk gemmes med det samme med tidspunktet, uafhængigt af skærmen. Efter en genstart vises det, der er gemt."),
  ("Skal jeg skrive nummeret ind i mål?", "Nej. Tryk, når løberen passerer, og sæt nummeret bagefter i ro og mag."),
  ("Er tiderne officielle?", "Nej. Målremsa er manuel tidtagning med telefon og erstatter ikke målfoto eller forbundets udstyr."),
  ("Hvordan gendanner jeg mit køb?", "Indstillinger i appen → »Gendan køb«. Brug det samme Apple-id, som du købte med."),
  ("Hvordan får jeg pengene tilbage?", f"Refusion håndteres af Apple: {REFUND}.")], "Privatlivspolitik"),
 "fi": ("Tuki", f"Kysyttävää tai ongelmia? Kirjoita osoitteeseen {M}. Vastaamme yleensä kahden arkipäivän kuluessa.", "Usein kysyttyä", [
  ("Katoavatko ajat, jos saan puhelun tai näyttö lukittuu?", "Eivät. Jokainen napautus tallentuu heti aikaleiman kanssa näytöstä riippumatta. Uudelleenkäynnistyksen jälkeen näet, mitä on tallennettu."),
  ("Pitääkö numero kirjoittaa maalissa?", "Ei. Napauta, kun kulkija ohittaa, ja aseta numero jälkeenpäin rauhassa."),
  ("Ovatko ajat virallisia?", "Eivät. Målremsa on manuaalista ajanottoa puhelimella eikä korvaa maalikuvaa tai liiton laitteita."),
  ("Miten palautan oston?", "Sovelluksen Asetukset → ”Palauta ostot”. Käytä samaa Apple ID:tä, jolla ostit."),
  ("Miten saan rahat takaisin?", f"Hyvityksiä käsittelee Apple: {REFUND}.")], "Tietosuojaseloste"),
}
LANGS = ["sv", "nb", "da", "fi"]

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
open(f"{SLUG}/index.html", "w").write(page(f"{NAME} – Privacy", "sv", nav, "<hr>".join(secs)))
secs = []
for l in LANGS:
    h, contact, faq, qs, priv = S[l]
    secs.append(f"<section id='{l}' lang='{l}'><h1>{h} – {NAME}</h1><p>{contact}</p><h2>{faq}</h2>"
                + "".join(f"<p><b>{q}</b><br>{a}</p>" for q, a in qs) + f"<p><a href='../'>{priv}</a></p></section>")
open(f"{SLUG}/support/index.html", "w").write(page(f"{NAME} – Support", "sv", nav, "<hr>".join(secs)))
for f in (f"{SLUG}/index.html", f"{SLUG}/support/index.html"):
    s = open(f).read(); assert CONTACT in s and "Apple" in s and "iCloud" in s or "support" in f, f
print("ok", SLUG)
