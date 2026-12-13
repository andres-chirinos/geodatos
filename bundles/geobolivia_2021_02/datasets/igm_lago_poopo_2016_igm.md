---
type: "Dataset"
title: "Área actual del lago Poopó Estado Plurinacional de Bolivia, 2016"
description: "Localización de la situación actual del lago Poopó, información actualizada por el Instituto Geográfico Militar (IGM)."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_igm.LAGO_POOPO_2016_IGM"
    title: "Ítem archivado en Archive.org (geobolivia_igm.LAGO_POOPO_2016_IGM)"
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
      es: "Área actual del lago Poopó Estado Plurinacional de Bolivia, 2016"
    alt_label:
      - "igm:LAGO_POOPO_2016_IGM"
      - "geobolivia_igm.LAGO_POOPO_2016_IGM"
  distributions:
    - ref: "https://archive.org/download/geobolivia_igm.LAGO_POOPO_2016_IGM/igm:LAGO_POOPO_2016_IGM.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 6259
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Área actual del lago Poopó Estado Plurinacional de Bolivia, 2016

Localización de la situación actual del lago Poopó, información actualizada por el Instituto Geográfico Militar (IGM).

## Ficha técnica

- **Capa original:** `igm:LAGO_POOPO_2016_IGM`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_igm.LAGO_POOPO_2016_IGM`](https://archive.org/details/geobolivia_igm.LAGO_POOPO_2016_IGM)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_igm.LAGO_POOPO_2016_IGM) (`https://archive.org/details/geobolivia_igm.LAGO_POOPO_2016_IGM`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
