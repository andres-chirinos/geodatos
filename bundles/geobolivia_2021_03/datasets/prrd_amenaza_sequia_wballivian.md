---
type: "Dataset"
title: "Mapa de Amenaza por Sequia - Municipio Waldo Ballivian"
description: "Cartografía de amenaza climática en el ámbito agropecuario - PROSUCO"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_prrd.amenaza_sequia_wballivian"
    title: "Ítem archivado en Archive.org (geobolivia_prrd.amenaza_sequia_wballivian)"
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
      es: "Mapa de Amenaza por Sequia - Municipio Waldo Ballivian"
    alt_label:
      - "prrd:amenaza_sequia_wballivian"
      - "geobolivia_prrd.amenaza_sequia_wballivian"
  distributions:
    - ref: "https://archive.org/download/geobolivia_prrd.amenaza_sequia_wballivian/prrd:amenaza_sequia_wballivian.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 50327
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Mapa de Amenaza por Sequia - Municipio Waldo Ballivian

Cartografía de amenaza climática en el ámbito agropecuario - PROSUCO

## Ficha técnica

- **Capa original:** `prrd:amenaza_sequia_wballivian`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_prrd.amenaza_sequia_wballivian`](https://archive.org/details/geobolivia_prrd.amenaza_sequia_wballivian)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_prrd.amenaza_sequia_wballivian) (`https://archive.org/details/geobolivia_prrd.amenaza_sequia_wballivian`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
