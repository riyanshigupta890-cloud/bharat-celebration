# The Bharat Celebrations — static site

## Edit before launch
Open `build.py` -> change DOMAIN, PHONE, WHATSAPP, EMAIL, ADDRESS -> run `python3 build.py`

## Gallery
Put photos in `images/gallery/` named `gallery-02.jpg` ... `gallery-15.jpg` (compress to ~200 KB each, 1200px wide).

## Local preview
npx serve site

## Deploy (Cloudflare Pages, client's account)
1. Cloudflare dashboard -> Workers & Pages -> Create -> Pages -> Upload assets (or connect GitHub repo)
2. Upload the `site` folder contents, build command: none, output dir: `/`
3. Pages project -> Custom domains -> add `thebharatcelebrations.com` and `www.`
4. GoDaddy -> Domain -> Nameservers -> Change -> set the two Cloudflare nameservers shown after adding the domain to Cloudflare
5. Cloudflare -> Rules -> Redirect Rules: `www` -> apex (301)
6. Google Search Console -> add domain -> submit `https://thebharatcelebrations.com/sitemap.xml`
