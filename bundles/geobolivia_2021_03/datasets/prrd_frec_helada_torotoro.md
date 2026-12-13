---
type: "Dataset"
title: "Mapa de Frecuencia de Helada (dias) - Municipio Toro Toro"
description: "Cartografía de frecuencia de helada en el ámbito agropecuario - PROSUCO"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_prrd.Frec_helada_ToroToro"
    title: "Ítem archivado en Archive.org (geobolivia_prrd.Frec_helada_ToroToro)"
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
      es: "Mapa de Frecuencia de Helada (dias) - Municipio Toro Toro"
    alt_label:
      - "prrd:Frec_helada_ToroToro"
      - "geobolivia_prrd.Frec_helada_ToroToro"
  distributions:
    - ref: "https://archive.org/download/geobolivia_prrd.Frec_helada_ToroToro/prrd:Frec_helada_ToroToro.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 95454
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Mapa de Frecuencia de Helada (dias) - Municipio Toro Toro

Cartografía de frecuencia de helada en el ámbito agropecuario - PROSUCO

## Ficha técnica

- **Capa original:** `prrd:Frec_helada_ToroToro`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_prrd.Frec_helada_ToroToro`](https://archive.org/details/geobolivia_prrd.Frec_helada_ToroToro)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_prrd.Frec_helada_ToroToro) (`https://archive.org/details/geobolivia_prrd.Frec_helada_ToroToro`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
