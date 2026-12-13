---
type: "Dataset"
title: "Luces Nocturnas Bolivia 2016"
description: "Luces nocturnas del año 2016, datos elaborados a partir de Imágenes compuestas de radiancia promedio mensual que utilizan datos nocturnos de la Banda de día / noche (DNB) de Radiometer Vising Infrared Imaging Suite (VIIRS). Producto generado por el Grupo de Observación de la Tierra, Centro Nacional…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_mdenerg.Bolivia_Noche_2016"
    title: "Ítem archivado en Archive.org (geobolivia_mdenerg.Bolivia_Noche_2016)"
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
      es: "Luces Nocturnas Bolivia 2016"
    alt_label:
      - "mdenerg:Bolivia_Noche_2016"
      - "geobolivia_mdenerg.Bolivia_Noche_2016"
  distributions:
    - ref: "https://archive.org/download/geobolivia_mdenerg.Bolivia_Noche_2016/mdenerg:Bolivia_Noche_2016.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 513533
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Luces Nocturnas Bolivia 2016

Luces nocturnas del año 2016, datos elaborados a partir de Imágenes compuestas de radiancia promedio mensual que utilizan datos nocturnos de la Banda de día / noche (DNB) de Radiometer Vising Infrared Imaging Suite (VIIRS). Producto generado por el Grupo de Observación de la Tierra, Centro Nacional de Datos Geofísicos de NOAA.  Información obtenida del Viceministerio de Electricidad y Energías Alternativas.

## Ficha técnica

- **Capa original:** `mdenerg:Bolivia_Noche_2016`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_mdenerg.Bolivia_Noche_2016`](https://archive.org/details/geobolivia_mdenerg.Bolivia_Noche_2016)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_mdenerg.Bolivia_Noche_2016) (`https://archive.org/details/geobolivia_mdenerg.Bolivia_Noche_2016`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
