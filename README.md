# SeaTransect website

The website, privacy policy and terms of service for SeaTransect, an offline GPS logger and waypoint guide for Android.

Served by GitHub Pages from the `main` branch. Edit `index.html` (or `terms.html` for the terms of service) and push to update the site.

## Changing the site

- **Photos.** After replacing a `.jpg`, run `python tools/images.py` (needs Pillow). It makes the smaller WebP copies in `img/` that browsers load.
- **Text.** When a page changes, update its `lastmod` date in `sitemap.xml`. When features change, check the structured data near the top of `index.html` too.
- **Link preview.** `share.jpg` (1200 x 630) is the picture shown when someone shares a link. It is a picture of `tools/share.html`, taken at that size.
- **Colors.** They go with the app's icon: cream paper and navy (the other way around in dark mode), teal sea, and gold for lines. Links are blue, as what can be tapped in the app. `whale.svg` is the icon's whale on a wide sea, and changes its mast and edge in dark mode. As `whale.svg#track`, on the home page, it has a track with waypoints behind it.
- **Font.** Figtree is kept in `fonts/` under its open license, so visiting the site asks no other company for anything.
- **Moving to a custom domain.** Replace `https://rosstheboss-831.github.io/seatransect/` in `index.html`, `terms.html` and `sitemap.xml`, set the `base` in `404.html` to `/`, and add a `robots.txt` that names the sitemap. Until then a `robots.txt` here would do nothing: search engines read it only from the top of a domain.
- **Position links.** `p.html` is where the links from the app's copy button lead, as `p` to keep them short. `pin.html` passes on those from version 1.37.0. The code after `#` holds position, time, speed and course, and from 1.60.0 on also the vessel's name if its owner has set one. Links already sent keep pointing to both, so do not move or rename them. On a custom domain, change the address in the app's `PinLink.kt` and `AndroidManifest.xml` too.
- **Waypoint and route links.** `s.html` is where the links lead with which the app (from 1.39.0 on) shares a waypoint or a route, as `s`. All of it is in the code after `#`, which `ShareLink.kt` in the app explains. The same holds here: do not move or rename it, and change the address in the app on a custom domain.
