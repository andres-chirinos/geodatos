---
type: "Dataset"
title: "Red Hidrométrica del Estado Plurinacional de Bolivia, 2016"
description: "Localización de la red hidrométrica que son estaciones que miden la profundidad y velocidad del agua, información actualizada por el Instituto Geografico Militar Servicio Nacional de Hidrografía Naval."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_igm.RED_HIDROMETRICA"
    title: "Ítem archivado en Archive.org (geobolivia_igm.RED_HIDROMETRICA)"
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
      es: "Red Hidrométrica del Estado Plurinacional de Bolivia, 2016"
    alt_label:
      - "igm:RED_HIDROMETRICA"
      - "geobolivia_igm.RED_HIDROMETRICA"
  distributions:
    - ref: "https://archive.org/download/geobolivia_igm.RED_HIDROMETRICA/igm:RED_HIDROMETRICA.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 28674
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Red Hidrométrica del Estado Plurinacional de Bolivia, 2016

Localización de la red hidrométrica que son estaciones que miden la profundidad y velocidad del agua, información actualizada por el Instituto Geografico Militar Servicio Nacional de Hidrografía Naval.

## Ficha técnica

- **Capa original:** `igm:RED_HIDROMETRICA`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_igm.RED_HIDROMETRICA`](https://archive.org/details/geobolivia_igm.RED_HIDROMETRICA)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_igm.RED_HIDROMETRICA) (`https://archive.org/details/geobolivia_igm.RED_HIDROMETRICA`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
