---
type: "Dataset"
title: "Localidades principales con servicios 4g"
description: "Localidades objetivo principales con servicio de internet (4G)"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_entel.Localidades_4g"
    title: "Ítem archivado en Archive.org (geobolivia_entel.Localidades_4g)"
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
      es: "Localidades principales con servicios 4g"
    alt_label:
      - "entel:Localidades_4g"
      - "geobolivia_entel.Localidades_4g"
  distributions:
    - ref: "https://archive.org/download/geobolivia_entel.Localidades_4g/entel:Localidades_4g.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 36725
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Localidades principales con servicios 4g

Localidades objetivo principales con servicio de internet (4G)

## Ficha técnica

- **Capa original:** `entel:Localidades_4g`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_entel.Localidades_4g`](https://archive.org/details/geobolivia_entel.Localidades_4g)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_entel.Localidades_4g) (`https://archive.org/details/geobolivia_entel.Localidades_4g`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
