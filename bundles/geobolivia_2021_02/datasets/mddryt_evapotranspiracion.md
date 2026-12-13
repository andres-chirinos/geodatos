---
type: "Dataset"
title: "Evapotranspiracion (mm)"
description: "Publicado por el Sistema Unico Nacional de Información de la Tierra (SUNIT)"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/mddryt.Evapotranspiracion"
    title: "Ítem archivado en Archive.org (mddryt.Evapotranspiracion)"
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
      es: "Evapotranspiracion (mm)"
    alt_label:
      - "mddryt:Evapotranspiracion"
      - "mddryt.Evapotranspiracion"
  distributions:
    - ref: "https://archive.org/download/mddryt.Evapotranspiracion/mddryt:Evapotranspiracion.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 109028
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Evapotranspiracion (mm)

Publicado por el Sistema Unico Nacional de Información de la Tierra (SUNIT)

## Ficha técnica

- **Capa original:** `mddryt:Evapotranspiracion`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`mddryt.Evapotranspiracion`](https://archive.org/details/mddryt.Evapotranspiracion)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (mddryt.Evapotranspiracion) (`https://archive.org/details/mddryt.Evapotranspiracion`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
