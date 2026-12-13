---
type: "Dataset"
title: "Red Vial Fundamental, 2016"
description: "Localiza la red vial fundamental de caminos a nivel nacional actualizado a junio 2016."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_abc.RedVialFundamental_2016"
    title: "Ítem archivado en Archive.org (geobolivia_abc.RedVialFundamental_2016)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv"
    title: "Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv)"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2021-04-28T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Red Vial Fundamental, 2016"
    alt_label:
      - "abc:RedVialFundamental_2016"
      - "geobolivia_abc.RedVialFundamental_2016"
  distributions:
    - ref: "https://archive.org/download/geobolivia_abc.RedVialFundamental_2016/abc:RedVialFundamental_2016.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 10572971
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Red Vial Fundamental, 2016

Localiza la red vial fundamental de caminos a nivel nacional actualizado a junio 2016.

## Ficha técnica

- **Capa original:** `abc:RedVialFundamental_2016`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_abc.RedVialFundamental_2016`](https://archive.org/details/geobolivia_abc.RedVialFundamental_2016)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_abc.RedVialFundamental_2016) (`https://archive.org/details/geobolivia_abc.RedVialFundamental_2016`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
