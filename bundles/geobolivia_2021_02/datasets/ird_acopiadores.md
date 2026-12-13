---
type: "Dataset"
title: "Acopiadores"
description: "Capa vectorial ird:Acopiadores de GeoBolivia — Archivo histórico 2021 archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/ird.Acopiadores"
    title: "Ítem archivado en Archive.org (ird.Acopiadores)"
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
      es: "Acopiadores"
    alt_label:
      - "ird:Acopiadores"
      - "ird.Acopiadores"
  distributions:
    - ref: "https://archive.org/download/ird.Acopiadores/ird:Acopiadores.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 49948
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Acopiadores

Capa vectorial ird:Acopiadores de GeoBolivia — Archivo histórico 2021 archivada en Archive.org.

## Ficha técnica

- **Capa original:** `ird:Acopiadores`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`ird.Acopiadores`](https://archive.org/details/ird.Acopiadores)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (ird.Acopiadores) (`https://archive.org/details/ird.Acopiadores`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
