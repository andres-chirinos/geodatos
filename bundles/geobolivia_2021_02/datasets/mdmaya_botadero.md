---
type: "Dataset"
title: "Residuos Solidos 2012"
description: "Mapa de botaderos a cielo abierto sobre áreas con amenaza de inundación en Bolivia, 2012"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_mdmaya.botadero"
    title: "Ítem archivado en Archive.org (geobolivia_mdmaya.botadero)"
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
      es: "Residuos Solidos 2012"
    alt_label:
      - "mdmaya:botadero"
      - "geobolivia_mdmaya.botadero"
  distributions:
    - ref: "https://archive.org/download/geobolivia_mdmaya.botadero/mdmaya:botadero.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 107138
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Residuos Solidos 2012

Mapa de botaderos a cielo abierto sobre áreas con amenaza de inundación en Bolivia, 2012

## Ficha técnica

- **Capa original:** `mdmaya:botadero`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_mdmaya.botadero`](https://archive.org/details/geobolivia_mdmaya.botadero)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_mdmaya.botadero) (`https://archive.org/details/geobolivia_mdmaya.botadero`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
