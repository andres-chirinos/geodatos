---
type: "Dataset"
title: "Mapa Geomorfológico del Área Urbana del Municipio de La Paz"
description: "Muestra información espacial y las características de la distribución de las unidades geomorfológicas en el área urbana en el Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) año 2013."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_GobMunicipal.geomorfologia_urbanawgs84"
    title: "Ítem archivado en Archive.org (geobolivia_GobMunicipal.geomorfologia_urbanawgs84)"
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
      es: "Mapa Geomorfológico del Área Urbana del Municipio de La Paz"
    alt_label:
      - "GobMunicipal:geomorfologia_urbanawgs84"
      - "geobolivia_GobMunicipal.geomorfologia_urbanawgs84"
  distributions:
    - ref: "https://archive.org/download/geobolivia_GobMunicipal.geomorfologia_urbanawgs84/GobMunicipal:geomorfologia_urbanawgs84.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 68266324
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Mapa Geomorfológico del Área Urbana del Municipio de La Paz

Muestra información espacial y las características de la distribución de las unidades geomorfológicas en el área urbana en el Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD)  año 2013.

## Ficha técnica

- **Capa original:** `GobMunicipal:geomorfologia_urbanawgs84`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_GobMunicipal.geomorfologia_urbanawgs84`](https://archive.org/details/geobolivia_GobMunicipal.geomorfologia_urbanawgs84)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_GobMunicipal.geomorfologia_urbanawgs84) (`https://archive.org/details/geobolivia_GobMunicipal.geomorfologia_urbanawgs84`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
