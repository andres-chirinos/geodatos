---
type: "Dataset"
title: "Mapa Zonas Edicicadas Puntos Suramerica, 2015"
description: "Puntos que representan la ubicación y extensión geográfica de áreas que contienen concentración de construcciones y que posee alguna función administrativa o de gobierno."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_cosiplan.zona_edificada_punto"
    title: "Ítem archivado en Archive.org (geobolivia_cosiplan.zona_edificada_punto)"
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
      es: "Mapa Zonas Edicicadas Puntos Suramerica, 2015"
    alt_label:
      - "cosiplan:zona_edificada_punto"
      - "geobolivia_cosiplan.zona_edificada_punto"
  distributions:
    - ref: "https://archive.org/download/geobolivia_cosiplan.zona_edificada_punto/cosiplan:zona_edificada_punto.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 4164131
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Mapa Zonas Edicicadas Puntos Suramerica, 2015

Puntos que representan la ubicación y extensión geográfica de áreas que contienen concentración de construcciones y que posee alguna función administrativa o de gobierno.

## Ficha técnica

- **Capa original:** `cosiplan:zona_edificada_punto`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_cosiplan.zona_edificada_punto`](https://archive.org/details/geobolivia_cosiplan.zona_edificada_punto)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_cosiplan.zona_edificada_punto) (`https://archive.org/details/geobolivia_cosiplan.zona_edificada_punto`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
