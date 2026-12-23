# Changelog

What's new on [Abovely](https://abovely.com), newest first. This page lists the large and small features added to the platform since the first commit on 11 Oct 2026, grouped by month and by day. For the figures behind the work, see the [build log](README.md).

Abovely is in a closed private beta, so some features below are visible to signed-in accounts only until the public opening.

## Dec 2026 · 16 updates

### 23 Dec · Open-source 3D dollhouse & photorealism benchmark (B20-17)

**Research & Benchmarks**
- Ran a hands-on comparative benchmark of six open-source repositories on Bnei Dan 20 — Apartment B20-17: `pascalorg/editor`, `laanlabs/openPlan3D`, and `23f2005639/planTo3D` for 2D/PDF-to-3D dollhouses; `RodrigoSKohl/InteriorDesign-for-ComfyUI`, `paulh4x/AIxArchviz_SDXLxFLUX`, and `dante01yoon/ComfySims` for 3D-to-photorealism and 360° interiors.
- Full benchmark report, timings, blockers and pipeline recommendation published in [`benchmarks/2026-12-23-3d-photorealism-b20-17.md`](benchmarks/2026-12-23-3d-photorealism-b20-17.md).

### 22 Dec · New drone viewpoints, flagship rules and interface polish

**New**
- Six more 360° drone viewpoints, linking Yarkon Park and the Old North to Habima, Rothschild and Carlebach.
- A Dizengoff button on the Drone View, next to Neve Tsedek and Sde Dov.
- New map layers: Israel Railways train lines and stations, bike lanes, and price per m².
- Upcoming buildings drawn in 3D at their real height.

**Improved**
- Every building with drone views is now a Flagship Building, including new projects such as Noga 1, which carries both the Flagship Building and New Development labels.
- Flagship Buildings, New Developments, Developers and Neighborhoods pages share the unified header and the cream editorial style of the apartments page.
- The map shows one neighbourhood-name source in one editorial font: a few major neighbourhoods by default, all 71 official Tel Aviv neighbourhoods when the Neighborhoods layer is on, each at the centre of its polygon.
- Cleaner map legends: colour swatches without a white outline, tram and metro titles without a swatch, and one colour per line.
- The map search finds any address or street in Tel Aviv, even where nothing is listed on Abovely.
- Prices and monthly charges shown with the shekel sign (₪), with charges on one line.
- The public [build log](https://github.com/mikaelreboot/abovely-build) is linked in the footer of every page.
- Faster loading across the site.

**Fixed**
- Going back from a Drone Dive or a Full profile returns to where the visitor came from: the map or the drone view.
- At most one badge per building on the map: "Drone" or "3D".
- Drone View labels: leader lines pass behind the labels, other panoramas are marked by a blinking dot sized by distance, and two views at the same floor state their orientation.
- Map labels and the Piano House label on phones, and drone views that did not open on mobile.
- Touch behaviour on phones, keyboard focus and reduced motion.

### 21 Dec · One header, a light map, and pages for architects

**New**
- A single shared header on every page, including the Drone View and the map: Drone View, Map, Flagship Buildings, Projects, Apartments, Developers, Neighborhoods and Connect your AI.
- A Projects link in the navigation for new developments.
- Editorial pages for architects, developers and designers, in the tone of an architectural monograph; their names are clickable everywhere.
- A new, fuller footer with the flagship towers, site links and legal notices.
- Bnei Dan 20-22 integrated in 3D on its page and on the map: each apartment opens its plan, photos and price.

**Improved**
- The map uses a light editorial style: cream background, no shop icons, and 3D buildings tinted by height.
- The map layers panel was redesigned, and the production layers were restored.
- Tram lines shown in their own colours (Red, Green and Purple); bus stops and bus lines appear only around a clicked address.
- The aerial photo history was restored on the map.
- A redesigned building card: category and title, Drone Dive and Full profile buttons, neighbourhood and address, delivery, height and floors, architect, developer and designer, and amenities.
- The apartments page gets refined filters for price, area, rooms and neighbourhood, listing only neighbourhoods that have apartments.
- The "Connect your AI" window was simplified around one clear paragraph.
- A more discreet home slogan and smaller labels and buttons on phones.

### 20 Dec · The demo experience becomes the site

**New**
- The Drone View experience becomes the home page: a 360° drone view over south Tel Aviv with the towers, and a link to the map.
- Public pages in the demo style: Flagship Buildings, New Developments, Apartments, Developers and Neighborhoods.
- Pages for the buildings and projects of the platform, with their galleries, plans and price lists.

**Improved**
- One consistent look across the site, in English, French and Hebrew, on desktop, iPhone, iPhone Duo and iPad.

### 17 Dec · Demo import and stricter access limits

**New**
- The demo experience is served on the platform for signed-in accounts, with its original fonts and floor plans.

**Improved**
- Signed-in catalogue reads are limited, and failed sign-ins are capped site-wide.
- Transport security is strengthened on abovely.com.

### 16 Dec · Upcoming buildings and map layers for AI agents

**New**
- A buyer's AI agent can query the municipal map layers stored by the site.
- Weekly copies of the live municipal layers are kept, so the map and the agents read stable data.

**Improved**
- Planning, permits and construction sites are grouped in a single Upcoming buildings layer, with a Construction tab.
- Road works and Dangerous buildings load faster.
- The building panel on the map is translated into English, French and Hebrew.

**Fixed**
- The map now opens empty: no layers, no bus-stop names and no drone-surveyed areas until the visitor turns them on.

### 15 Dec · Accessibility and a shared vocabulary

**Improved**
- Larger touch targets (44 px, 48 px for the main action on phones) and stronger text contrast.
- One vocabulary across the map and pages: "Drone View", a drone icon, apartments in emerald, and a base-map selector that works right-to-left.
- A more legible map bar.

**Fixed**
- The feedback tab no longer covers the map.

### 14 Dec · Drone arrival view and photo credits

**New**
- A drone arrival view that marks the floor bands of six towers on a panorama, with a floor list and a fixed default field of view.

**Improved**
- Public drone files carry Abovely credits instead of personal names.

### 13 Dec · A new flyover in the north of the city

**New**
- A new flyover route in the north of the city: 9 HD 360° drone viewpoints from Sde Dov to Ramat Aviv HaHadasha, each with its own link.

**Improved**
- A demo link that opens the map flat, without remembered filters.

### 10 Dec · Connect your AI

**New**
- An "Ask your AI" bar on the Connect your AI page, for signed-in accounts.

**Fixed**
- Listing prices are checked on entry: concatenated, negative or implausible prices are refused, including when a change is undone.

### 7 Dec · High-definition home page

**Improved**
- The home and sign-in pages use a 120-megapixel panorama of the White City, with dedicated sizes for iPad, retina MacBook, large retina screens and tall phones.
- The admin agents page is easier to read, and approving lots is safer.

**Fixed**
- The subtitle on tall phones stays legible over the hero image.

### 6 Dec · Bus lines and smarter map search

**New**
- A bus lines layer showing the lines that serve an address.
- Property type and sea view on the apartment record, and in the map search.

**Improved**
- Fixed hero visuals: the skyline on the home page and the sea on the sign-in page.
- The layers panel header shows a count and has larger controls.

### 5 Dec · City data on the map

**New**
- New map layers: Tel Aviv master plan 5000, town building plans (TABA), the 2022 census by statistical area, public shelters, and full bus-line routes.
- A map search that reads sentences as filters.

**Improved**
- On phones, the search pill moves into the header row.

### 3 Dec · Search any address, and view a project on the map

**New**
- The map search finds every street and house number in Tel Aviv (about 52,000 addresses) and flies there with a marker.
- A "View on the map" button on project pages opens the map centred on the project.
- All 34 Red Line light-rail stations on the map.
- A 3D view description for Bnei Dan 20-22.

**Improved**
- Advertisers can write captions in three languages and assign plans and photos to apartments.
- Automatic translation of project texts, which never overwrites a text written by a person.

### 2 Dec · A new project page and advertiser space

**New**
- The project page is organised in four sections with one shared navigation, a compact public record, a developer block and a fixed contact bar on phones.
- The advertiser space is organised in four sections with one sticky navigation.
- Advertisers can edit their project page directly on the page.
- The Abovely Assistant can preview, apply and undo edits.
- Team members for advertisers.
- The Elifelet 26 360° building view and its map pin.
- A camera readout (altitude, heading, tilt) on the map.

**Improved**
- Trilingual fields are grouped in one block per field, in the admin and advertiser areas.
- Plans and photos can be linked to apartments.

**Fixed**
- The Initial view button flies again, and 3D buildings are on by default.

### 1 Dec · Schools, the Abovely Assistant and advertiser profiles

**New**
- A school zones layer for the 2026–27 school year, with stream filters and links to school websites.
- A bus stops layer from the Ministry of Transport.
- The Abovely Assistant, one assistant button for the advertiser area.
- A public profile page for advertisers: social links, embedded video and contact, with history and undo.
- French and Hebrew captions for media.

**Improved**
- Schools and kindergartens use this year's data.
- Building pages no longer show drone frames as photos, and 360° drone videos play on a sphere.

## Nov 2026 · 11 updates

### 30 Nov · Map view redesign and Upcoming buildings

**New**
- An Upcoming buildings layer on the map.
- A new map view layout: search pill, start column, 3D camera line, legend, and feedback in the menu.

**Improved**
- The advertiser project editor merges apartments, prices and availability, shows what is editable, and keeps unsaved edits.
- Stronger focus rings in the advertiser area.
- The map library was upgraded.

**Fixed**
- Overlaps, right-to-left and touch issues on the map, including short landscape phones.
- The base-map info bubble opens full size again.

### 29 Nov · Interactive 3D buildings and more tower views

**New**
- An interactive 3D building view (Pinsker 6), on the project page and on the map: buildings selected separately, dive-in, and lot plans.
- 360° building views for Frishman Tower and Rothschild 10.

**Improved**
- The floor picker appears on every building drone view.
- The editing assistant for advertisers.

### 28 Nov · Developer pages and project facts

**New**
- Public developer pages.
- A key-facts strip and an Apartments tab on project pages; plan sheets move out of the gallery.

### 27 Nov · New home page and Sde Dov

**New**
- Home page v2: flagship buildings, new projects, selected apartments, and Why Abovely.
- A Video tab on project pages.
- A map layer for the Sde Dov lots and tenders, with a 3D floors option.

### 26 Nov · Map labels and drone view controls

**New**
- A Labels toggle on the map, with apartment clusters and name chips that do not overlap.
- Play and pause for 360° views.

**Improved**
- The Drone View controls are explained, and the Flagship legend is shorter.

**Fixed**
- White bands on the iOS home-screen app, and the map layout at mid widths.

### 23 Nov · 360° drone views of individual towers

**New**
- 360° drone views of individual towers, at native resolution.
- A Drone view button and pins for other buildings inside a building 360° view.
- A Façade tab on the Pinsker 6 project page.

**Improved**
- Project pins coloured by age: orange for new buildings, slate for landmarks.

**Fixed**
- Map pins no longer shift on hover.

### 22 Nov · Gallery, full-screen map and aerial history

**New**
- A photo gallery on project pages, with a full-screen viewer and a Tel Aviv map showing where the project is.
- A full-screen map from the home page, with a filters overlay and three drone view levels.
- An aerial year slider with municipal aerial photos from 1997 to 2026.
- A free purchase tax calculator in English, French and Hebrew.

**Improved**
- The home page shows a random drone still, a type-ahead search and a map button under the search box.
- Areas are shown and collected as a single net area.
- The map loads faster on first visit.

### 20 Nov · Prices page and pages readable by AI

**New**
- A Tel Aviv property prices page.
- Listing, project and neighbourhood pages include their facts in the page itself, so search engines and AI agents can read them.
- Sitemaps and an llms.txt file prepared for launch.

**Improved**
- Sold and withdrawn listings keep a page without contact details for 90 days, then leave the site.

### 17 Nov · Enquiries reach the advertiser

**New**
- Enquiry forms notify the advertiser concerned, check that the listing is visible, and alert the team.
- The first weekly reviews of the agents' shared written knowledge base.

**Improved**
- Rate limits on public forms.

### 11 Nov · White City Tower flyover

**New**
- The White City Tower flyover, with beacons stacked vertically.

**Improved**
- Pages reload automatically after a new version is published, and the Add to Home Screen icon is set.

### 10 Nov · Neighbourhood flyover

**New**
- A neighbourhood flyover: navigation along a route of 360° drone panoramas, with flight arrows, keyboard controls and a mini-map.
- Beacons in the panorama that mark the next shots.

**Improved**
- Smoother transitions in 4K, and mobile fixes: adaptive quality and a calmer screen.

## Oct 2026 · 9 updates

### 22 Oct · Listing video and media upload

**New**
- Listing videos are shown on the apartment page.
- Media upload for agents, in parts, for large files.

**Improved**
- Structured listing data for search engines and AI agents.

### 20 Oct · A questions page

**New**
- A questions page for selected accounts and admins.

### 19 Oct · Feedback, listings by email and Piano House

**New**
- A feedback tab for signed-in visitors.
- Listings received by email, kept with their files and history.
- The Piano House project page, with its 360° drone views.
- Standard sign-in for AI agents connecting to Abovely.

**Improved**
- Emails use the Abovely brand.

### 18 Oct · Search, legal pages and server-rendered pages

**New**
- Search by address, and map filters written in the page address.
- Legal pages in English, French and Hebrew: privacy, cookies and terms.
- A "View as" mode for the super admin.
- Advertisers land on a dashboard showing what is online, to validate and to complete.

**Improved**
- Listing, project, neighbourhood and city pages are rendered on the server, with structured data for AI agents.
- Price history on project pages.

### 16 Oct · The Abovely brand

**New**
- The Abovely brand on every page, and the home page with an aerial hero.
- Readable addresses: /tel-aviv/neighbourhood/project/apartment, and developer pages.
- French and Hebrew in the address of every page.

**Improved**
- One footer on every visitor page.

### 15 Oct · Advertisers, drone missions and AI agents

**New**
- The advertiser area and advertiser onboarding.
- The drone pilot area: missions, pilot terms and direct upload of originals.
- Access for buyers' AI agents: an API, an MCP server and llms.txt.
- New projects online: Pinsker 6, LEO · Ben Yehuda 45, Mapu 20 and HaRav Kook 14.
- Contact the developer by WhatsApp.

**Improved**
- Approved English and French names for the 216 schools.
- Faster loading: cached static files and self-hosted fonts.

### 14 Oct · First 360° drone panoramas

**New**
- The first 360° drone panoramas, from a test flight over the Old North, from 10 to 70 m, with a height selector.

**Improved**
- Drone captures keep their originals, and the camera position, altitude and heading are read on upload.

### 12 Oct · Three languages and the map

**New**
- The site in English, French and Hebrew (right-to-left).
- The interactive map with homes-for-sale filters, a 3D buildings switch and a full property page.
- Map layers grouped by theme: light rail, metro, noise, soil, tree canopy, zoning and urban renewal.
- Neighbourhood pages for the 71 neighbourhoods of Tel Aviv.

**Improved**
- A phone layout with a bottom sheet, and a draggable divider between the map and the side panel.

### 11 Oct · First version

**New**
- The first working version of the platform: listings, project pages, admin uploads, live municipal data and land tenders.
