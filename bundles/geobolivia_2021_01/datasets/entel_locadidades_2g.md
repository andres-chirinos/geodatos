---
type: "Dataset"
title: "Localidades principales con servicios 2G"
description: "Localidades objetivo principales, con servicios de telefonia movil 2G (GSM)"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_entel.locadidades_2g"
    title: "Ítem archivado en Archive.org (geobolivia_entel.locadidades_2g)"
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
      es: "Localidades principales con servicios 2G"
    alt_label:
      - "entel:locadidades_2g"
      - "geobolivia_entel.locadidades_2g"
  distributions:
    - ref: "https://archive.org/download/geobolivia_entel.locadidades_2g/entel:locadidades_2g.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 242586
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Localidades principales con servicios 2G

Localidades objetivo principales, con servicios de telefonia movil 2G (GSM)

## Ficha técnica

- **Capa original:** `entel:locadidades_2g`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_entel.locadidades_2g`](https://archive.org/details/geobolivia_entel.locadidades_2g)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_entel.locadidades_2g) (`https://archive.org/details/geobolivia_entel.locadidades_2g`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
