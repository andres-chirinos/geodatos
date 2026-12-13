---
type: "Dataset"
title: "Postes de transformación eléctrica"
description: "Infraestructuras destinadas a aumentar o bajar la tensión eléctrica para su traslado y su distribución."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_ird.Postes_de_transfo"
    title: "Ítem archivado en Archive.org (geobolivia_ird.Postes_de_transfo)"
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
      es: "Postes de transformación eléctrica"
    alt_label:
      - "ird:Postes_de_transfo"
      - "geobolivia_ird.Postes_de_transfo"
  distributions:
    - ref: "https://archive.org/download/geobolivia_ird.Postes_de_transfo/ird:Postes_de_transfo.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 8831
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Postes de transformación eléctrica

Infraestructuras destinadas a aumentar o bajar la tensión eléctrica para su traslado y su distribución.

## Ficha técnica

- **Capa original:** `ird:Postes_de_transfo`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_ird.Postes_de_transfo`](https://archive.org/details/geobolivia_ird.Postes_de_transfo)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_ird.Postes_de_transfo) (`https://archive.org/details/geobolivia_ird.Postes_de_transfo`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
