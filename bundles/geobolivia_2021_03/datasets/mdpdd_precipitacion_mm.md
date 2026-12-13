---
type: "Dataset"
title: "Precipitacion en mm"
description: "Unidad de Administracion Territorial - Mapa Fisiografico del año 2002"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_mdpdd.Precipitacion_mm"
    title: "Ítem archivado en Archive.org (geobolivia_mdpdd.Precipitacion_mm)"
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
      es: "Precipitacion en mm"
    alt_label:
      - "mdpdd:Precipitacion_mm"
      - "geobolivia_mdpdd.Precipitacion_mm"
  distributions:
    - ref: "https://archive.org/download/geobolivia_mdpdd.Precipitacion_mm/mdpdd:Precipitacion_mm.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 427181
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Precipitacion en mm

Unidad de Administracion Territorial - Mapa Fisiografico del año 2002

## Ficha técnica

- **Capa original:** `mdpdd:Precipitacion_mm`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_mdpdd.Precipitacion_mm`](https://archive.org/details/geobolivia_mdpdd.Precipitacion_mm)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_mdpdd.Precipitacion_mm) (`https://archive.org/details/geobolivia_mdpdd.Precipitacion_mm`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
