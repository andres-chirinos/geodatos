---
type: "Dataset"
title: "Red de Estaciones Continuas 2014 - IGM"
description: "Localización de las estaciones continuas del Instituto Geográfico Militar (doble frecuencia)"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_igm.estaciones_activas2014"
    title: "Ítem archivado en Archive.org (geobolivia_igm.estaciones_activas2014)"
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
      es: "Red de Estaciones Continuas 2014 - IGM"
    alt_label:
      - "igm:estaciones_activas2014"
      - "geobolivia_igm.estaciones_activas2014"
  distributions:
    - ref: "https://archive.org/download/geobolivia_igm.estaciones_activas2014/igm:estaciones_activas2014.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 18926
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Red de Estaciones Continuas 2014 - IGM

Localización de las estaciones continuas del Instituto Geográfico Militar (doble frecuencia)

## Ficha técnica

- **Capa original:** `igm:estaciones_activas2014`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_igm.estaciones_activas2014`](https://archive.org/details/geobolivia_igm.estaciones_activas2014)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_igm.estaciones_activas2014) (`https://archive.org/details/geobolivia_igm.estaciones_activas2014`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
