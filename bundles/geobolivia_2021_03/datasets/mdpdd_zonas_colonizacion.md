---
type: "Dataset"
title: "Zonas de colonización de Bolivia, 2009"
description: "Muestra la distribución de la colonización de las zonas donde la población ocupa un espacio determinado: A, B, C, D, E, F central, F norte, F sud oriental, G, Rurrenabaque Eva Eva, Caranavi, Florida, Alto Beni. Elaborado por el Sistema Nacional de Información para el Desarrollo del Ministerio de Pl…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_mdpdd.Zonas_Colonizacion"
    title: "Ítem archivado en Archive.org (geobolivia_mdpdd.Zonas_Colonizacion)"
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
      es: "Zonas de colonización de Bolivia, 2009"
    alt_label:
      - "mdpdd:Zonas_Colonizacion"
      - "geobolivia_mdpdd.Zonas_Colonizacion"
  distributions:
    - ref: "https://archive.org/download/geobolivia_mdpdd.Zonas_Colonizacion/mdpdd:Zonas_Colonizacion.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 218754
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Zonas de colonización de Bolivia, 2009

Muestra la distribución de la colonización de las zonas donde la población ocupa un espacio determinado: A, B, C, D, E, F central, F norte, F sud oriental, G, Rurrenabaque Eva Eva, Caranavi, Florida, Alto Beni. Elaborado por el Sistema Nacional de Información para el Desarrollo del Ministerio de Planificación del Desarrollo en el año 2009.

## Ficha técnica

- **Capa original:** `mdpdd:Zonas_Colonizacion`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_mdpdd.Zonas_Colonizacion`](https://archive.org/details/geobolivia_mdpdd.Zonas_Colonizacion)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_mdpdd.Zonas_Colonizacion) (`https://archive.org/details/geobolivia_mdpdd.Zonas_Colonizacion`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
