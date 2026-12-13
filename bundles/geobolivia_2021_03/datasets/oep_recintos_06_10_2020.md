---
type: "Dataset"
title: "Localización de Recintos Electorales - Elecciones Generales 2020, Bolivia"
description: "muestra las localizaciones de los recintos electorales para las elecciones generales 2020 que se desarrollaran este domingo 18 de octubre del presente año. Información proporcionada por la Unidad de Geografía y Logística Electoral del Tribunal Supremo Electoral que es parte del Órgano Electoral Plu…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_oep.Recintos_06_10_2020"
    title: "Ítem archivado en Archive.org (geobolivia_oep.Recintos_06_10_2020)"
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
      es: "Localización de Recintos Electorales - Elecciones Generales 2020, Bolivia"
    alt_label:
      - "oep:Recintos_06_10_2020"
      - "geobolivia_oep.Recintos_06_10_2020"
  distributions:
    - ref: "https://archive.org/download/geobolivia_oep.Recintos_06_10_2020/oep:Recintos_06_10_2020.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2392052
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Localización de Recintos Electorales - Elecciones Generales 2020, Bolivia

muestra las localizaciones de los recintos electorales para las elecciones generales 2020 que se desarrollaran este domingo 18 de octubre del presente año. Información proporcionada por la Unidad de Geografía y Logística Electoral del Tribunal Supremo Electoral que es parte del Órgano Electoral Plurinacional de Bolivia en fecha 13 de octubre del 2020.

## Ficha técnica

- **Capa original:** `oep:Recintos_06_10_2020`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_oep.Recintos_06_10_2020`](https://archive.org/details/geobolivia_oep.Recintos_06_10_2020)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_oep.Recintos_06_10_2020) (`https://archive.org/details/geobolivia_oep.Recintos_06_10_2020`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
