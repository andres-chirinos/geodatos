---
type: "Dataset"
title: "Poliducto Villa Montes - Entre Rios"
description: "Mapa del poliducto de Villa Montes a Entre Ríos en Bolivia"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_mdhye.Poliductos"
    title: "Ítem archivado en Archive.org (geobolivia_mdhye.Poliductos)"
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
      es: "Poliducto Villa Montes - Entre Rios"
    alt_label:
      - "mdhye:Poliductos"
      - "geobolivia_mdhye.Poliductos"
  distributions:
    - ref: "https://archive.org/download/geobolivia_mdhye.Poliductos/mdhye:Poliductos.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2087
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Poliducto Villa Montes - Entre Rios

Mapa del poliducto de Villa Montes a Entre Ríos en Bolivia

## Ficha técnica

- **Capa original:** `mdhye:Poliductos`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_mdhye.Poliductos`](https://archive.org/details/geobolivia_mdhye.Poliductos)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_mdhye.Poliductos) (`https://archive.org/details/geobolivia_mdhye.Poliductos`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
