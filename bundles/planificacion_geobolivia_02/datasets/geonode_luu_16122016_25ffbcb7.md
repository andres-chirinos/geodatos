---
type: "Dataset"
title: "LUU 16/12/2016"
description: "Capa geográfica publicada en el catálogo local de GeoBolivia."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "planificacion_geobolivia"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_luu_16122016_25ffbcb7"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_luu_16122016_25ffbcb7)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_luu_16122016_25ffbcb7/metadata.json"
    title: "Metadatos de geonode:luu_16122016_25ffbcb7 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_luu_16122016_25ffbcb7/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "LUU 16/12/2016"
    alt_label:
      - "geonode:luu_16122016_25ffbcb7"
      - "geodatosbolivia_planificacion_geobolivia_geonode_luu_16122016_25ffbcb7"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_luu_16122016_25ffbcb7/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 522966
      sha256: "ee36969fffd49b3e4b88bf21f6dbf6d27ea9ab018fe6d1f394f66832e3dd08aa"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_luu_16122016_25ffbcb7/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1345483
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_luu_16122016_25ffbcb7/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 87289
      sha256: "27e00fd976b201c12cb9f283783ad5ed0c9c829ae609155accd99d9e1080d2d7"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/planificacion_geobolivia.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_luu_16122016_25ffbcb7/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_luu_16122016_25ffbcb7/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_luu_16122016_25ffbcb7/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.125964, -18.178177, -67.068262, -18.065428]
---

# LUU 16/12/2016

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:luu_16122016_25ffbcb7`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_luu_16122016_25ffbcb7`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_luu_16122016_25ffbcb7)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-67.125964, -18.178177, -67.068262, -18.065428]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_luu_16122016_25ffbcb7/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_luu_16122016_25ffbcb7) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_luu_16122016_25ffbcb7`).
[^metadata]: Metadatos de geonode:luu_16122016_25ffbcb7 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_luu_16122016_25ffbcb7/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_luu_16122016_25ffbcb7/datapackage.json`).
