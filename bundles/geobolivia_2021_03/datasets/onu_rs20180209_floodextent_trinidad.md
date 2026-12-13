---
type: "Dataset"
title: "Agua detectada a través de satélite en el Departamento del Beni 2018"
description: "Identifica el agua estancada detectada por satélite sobre el departamento de El Beni en Bolivia, a partir del 12 de febrero de 2018, luego de fuertes lluvias que causaron graves inundaciones en la zona."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/onu.RS20180209_FloodExtent_Trinidad"
    title: "Ítem archivado en Archive.org (onu.RS20180209_FloodExtent_Trinidad)"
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
      es: "Agua detectada a través de satélite en el Departamento del Beni 2018"
    alt_label:
      - "onu:RS20180209_FloodExtent_Trinidad"
      - "onu.RS20180209_FloodExtent_Trinidad"
  distributions:
    - ref: "https://archive.org/download/onu.RS20180209_FloodExtent_Trinidad/onu:RS20180209_FloodExtent_Trinidad.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 42364138
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Agua detectada a través de satélite en el Departamento del Beni 2018

Identifica el agua estancada detectada por satélite sobre el departamento de El Beni en Bolivia, a partir del 12 de febrero de 2018, luego de fuertes lluvias que causaron graves inundaciones en la zona.

## Ficha técnica

- **Capa original:** `onu:RS20180209_FloodExtent_Trinidad`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`onu.RS20180209_FloodExtent_Trinidad`](https://archive.org/details/onu.RS20180209_FloodExtent_Trinidad)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (onu.RS20180209_FloodExtent_Trinidad) (`https://archive.org/details/onu.RS20180209_FloodExtent_Trinidad`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
