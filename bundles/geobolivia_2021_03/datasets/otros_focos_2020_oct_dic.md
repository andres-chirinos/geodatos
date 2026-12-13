---
type: "Dataset"
title: "Monitoreo de Focos de Calor en Bolivia de Octubre a Diciembre 2020 por el INPE"
description: "muestra la identificación y monitoreo de focos de calor en territorio nacional, información proporcionada por varios satélites y procesada por el División de Procesamiento de Imágenes del INPE de fecha 01 de octubre al 21 de diciembre del 2020. Los satélites son: AQUA, TERRA, NOAA, GOES, METOP, NPP…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_otros.Focos_2020_Oct_Dic"
    title: "Ítem archivado en Archive.org (geobolivia_otros.Focos_2020_Oct_Dic)"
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
      es: "Monitoreo de Focos de Calor en Bolivia de Octubre a Diciembre 2020 por el INPE"
    alt_label:
      - "otros:Focos_2020_Oct_Dic"
      - "geobolivia_otros.Focos_2020_Oct_Dic"
  distributions:
    - ref: "https://archive.org/download/geobolivia_otros.Focos_2020_Oct_Dic/otros:Focos_2020_Oct_Dic.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 234078889
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Monitoreo de Focos de Calor en Bolivia de Octubre a Diciembre 2020 por el INPE

muestra la identificación y monitoreo de focos de calor en territorio nacional, información proporcionada por varios satélites y procesada por el División de Procesamiento de Imágenes del INPE de fecha 01 de octubre al 21 de diciembre del 2020. Los satélites son: AQUA, TERRA, NOAA, GOES, METOP, NPP-375, los datos registrados durante este tiempo llegan a 579.085 focos de calor.

## Ficha técnica

- **Capa original:** `otros:Focos_2020_Oct_Dic`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_otros.Focos_2020_Oct_Dic`](https://archive.org/details/geobolivia_otros.Focos_2020_Oct_Dic)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_otros.Focos_2020_Oct_Dic) (`https://archive.org/details/geobolivia_otros.Focos_2020_Oct_Dic`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
