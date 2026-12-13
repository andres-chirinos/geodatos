---
type: "Dataset"
title: "Espejo de Agua del Lago Poopó 16-12-2016"
description: "Representación geoespacial del espejo de agua del lago Poopó, ubicado en el departamento de Oruro, Bolivia, que permite identificar y delimitar la extensión superficial del cuerpo de agua en una fecha determinada. La información facilita el análisis de su distribución espacial, el seguimiento de la…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "presidencia_geobolivia"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_lp_16122016"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_lp_16122016)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lp_16122016/metadata.json"
    title: "Metadatos de geonode:lp_16122016 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lp_16122016/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-08T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Espejo de Agua del Lago Poopó 16-12-2016"
    alt_label:
      - "geonode:lp_16122016"
      - "geodatosbolivia_presidencia_geobolivia_geonode_lp_16122016"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_lp_16122016/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2743
      sha256: "f65db2ffe72ca5f1b398e038929ac0713c2bcecc9eb0a93242aa49a3696920f3"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_lp_16122016/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 692
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/presidencia_geobolivia.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lp_16122016/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lp_16122016/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lp_16122016/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.16845, -18.630241, -67.167915, -18.629744]
---

# Espejo de Agua del Lago Poopó 16-12-2016

Representación geoespacial del espejo de agua del lago Poopó, ubicado en el departamento de Oruro, Bolivia, que permite identificar y delimitar la extensión superficial del cuerpo de agua en una fecha determinada. La información facilita el análisis de su distribución espacial, el seguimiento de las variaciones de su superficie y el estudio de la dinámica hídrica del lago mediante comparaciones multitemporales.

## Ficha técnica

- **Capa original:** `geonode:lp_16122016`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_lp_16122016`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_lp_16122016)[^archive]
- **Fecha de archivado:** `2026-11-08`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-67.16845, -18.630241, -67.167915, -18.629744]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lp_16122016/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_lp_16122016) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_lp_16122016`).
[^metadata]: Metadatos de geonode:lp_16122016 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lp_16122016/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lp_16122016/datapackage.json`).
