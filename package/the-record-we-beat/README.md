# Status source and strongest known value

## Status source

- **Primary URL**: `https://www2.mathematik.tu-darmstadt.de/%7Edisser/pdfs/DisserFeldmannKlimmMihalak15.pdf`
- **UTC fetch time**: `2026-12-29T09:35:37Z` (panel novelty fetch, HTTP 200); scout fetch `2026-12-29T09:23:35Z` (HTTP 200); packaging re-read `2026-12-29T09:42:59Z`
- **HTTP status**: `200`
- **Selected headers** (packaging re-read): `Last-Modified: Mon, 22 Feb 2021 11:36:04 GMT`, `ETag: "5543d-5bbeb34f91100"`, `Content-Length: 349245`, `Content-Type: application/pdf`
- **SHA-256 of page body**: `f234f8fa4f9a82a7babf0c583ea54f006a4172a36cdd26c38b962634b448a92f` (identical at all three fetches)
- **Extracted cell**: Disser, Feldmann, Klimm and Mihalák (2015), Section 4 and Fig. 2(b), three players: "We can slightly improve this bound by presenting a game with three players whose price of stability is 1769/1126 ≈ 1.571." The upper bound quoted in the same section is 286/175 (Bilò and Bove).
- **Cell value**: `1769/1126`

## Strongest known value found

- **URL**: `https://github.com/ssenge/LAIF/tree/main/laif/shapley-network-design-three-players` (posted 2026-11-21)
- **Fetched file**: `https://raw.githubusercontent.com/ssenge/LAIF/main/laif/shapley-network-design-three-players/README.md`
- **UTC fetch time**: `2026-12-29T09:43:01Z` (packaging re-read; the scout saved an identical copy earlier on 2026-12-29)
- **HTTP status**: `200`
- **Selected headers**: `content-type: text/plain; charset=utf-8`, `etag: "d2b8786a76437217434292a99577b9646d38fb23922cca34275db4fb68722946"`, `content-length: 4078`
- **SHA-256 of body**: `f0c0629fc40f741b78bd4ef3cb4f08f8390042169718635e310293af6234896e`
- **Extracted cell**: three players, supremum `1451/922` of a family; explicit integer instance `7253141/4610000`.
- **Comparison**: this stronger public value was the preregistered bar.

Neither the paper nor the LAIF README is copied into this package.
