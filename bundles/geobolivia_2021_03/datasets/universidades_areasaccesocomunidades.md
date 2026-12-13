---
type: "Dataset"
title: "Areas de acceso por comunidades censadas 2001"
description: "Elaborado por la Universidad de Ginebra y la UMSA en base a los puntos de comunidades publicados por el INE, y modelos de accesiblidad segun Boillat 2012"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/universidades.AreasAccesoComunidades"
    title: "Ítem archivado en Archive.org (universidades.AreasAccesoComunidades)"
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
      es: "Areas de acceso por comunidades censadas 2001"
    alt_label:
      - "universidades:AreasAccesoComunidades"
      - "universidades.AreasAccesoComunidades"
  distributions:
    - ref: "https://archive.org/download/universidades.AreasAccesoComunidades/universidades:AreasAccesoComunidades.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 47176293
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Areas de acceso por comunidades censadas 2001

Elaborado por la Universidad de Ginebra y la UMSA en base a los puntos de comunidades publicados por el INE, y modelos de accesiblidad segun Boillat 2012

## Ficha técnica

- **Capa original:** `universidades:AreasAccesoComunidades`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`universidades.AreasAccesoComunidades`](https://archive.org/details/universidades.AreasAccesoComunidades)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (universidades.AreasAccesoComunidades) (`https://archive.org/details/universidades.AreasAccesoComunidades`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
