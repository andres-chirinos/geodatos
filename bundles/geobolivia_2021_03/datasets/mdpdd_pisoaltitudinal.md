---
type: "Dataset"
title: "Piso Altitudinal"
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
    resource: "https://archive.org/details/geobolivia_mdpdd.PisoAltitudinal"
    title: "Ítem archivado en Archive.org (geobolivia_mdpdd.PisoAltitudinal)"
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
      es: "Piso Altitudinal"
    alt_label:
      - "mdpdd:PisoAltitudinal"
      - "geobolivia_mdpdd.PisoAltitudinal"
  distributions:
    - ref: "https://archive.org/download/geobolivia_mdpdd.PisoAltitudinal/mdpdd:PisoAltitudinal.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1413835
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Piso Altitudinal

Unidad de Administracion Territorial - Mapa Fisiografico del año 2002

## Ficha técnica

- **Capa original:** `mdpdd:PisoAltitudinal`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_mdpdd.PisoAltitudinal`](https://archive.org/details/geobolivia_mdpdd.PisoAltitudinal)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_mdpdd.PisoAltitudinal) (`https://archive.org/details/geobolivia_mdpdd.PisoAltitudinal`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
