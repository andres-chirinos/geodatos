---
type: "Dataset"
title: "Region metropolitana santacruz"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_region_metropolitana_santacruz_d02e87ff"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_region_metropolitana_santacruz_d02e87ff)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_region_metropolitana_santacruz_d02e87ff/metadata.json"
    title: "Metadatos de geonode:region_metropolitana_santacruz_d02e87ff en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_region_metropolitana_santacruz_d02e87ff/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Region metropolitana santacruz"
    alt_label:
      - "geonode:region_metropolitana_santacruz_d02e87ff"
      - "geodatosbolivia_planificacion_geobolivia_geonode_region_metropolitana_santacruz_d02e87ff"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_region_metropolitana_santacruz_d02e87ff/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 66168
      sha256: "4e803caeec40688ac7c9e25c895595af88bc962562ea325892625597db274a7e"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_region_metropolitana_santacruz_d02e87ff/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 201086
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_region_metropolitana_santacruz_d02e87ff/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 50477
      sha256: "096b0a1c2621932ecfa3636ce62144985099288c88a718a5cba809bb886b701d"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_region_metropolitana_santacruz_d02e87ff/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_region_metropolitana_santacruz_d02e87ff/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_region_metropolitana_santacruz_d02e87ff/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-63.64644, -18.279985, -62.737935, -17.035765]
---

# Region metropolitana santacruz

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:region_metropolitana_santacruz_d02e87ff`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_region_metropolitana_santacruz_d02e87ff`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_region_metropolitana_santacruz_d02e87ff)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 6
- **Extensión WGS84:** `[-63.64644, -18.279985, -62.737935, -17.035765]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_region_metropolitana_santacruz_d02e87ff/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_region_metropolitana_santacruz_d02e87ff) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_region_metropolitana_santacruz_d02e87ff`).
[^metadata]: Metadatos de geonode:region_metropolitana_santacruz_d02e87ff en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_region_metropolitana_santacruz_d02e87ff/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_region_metropolitana_santacruz_d02e87ff/datapackage.json`).
