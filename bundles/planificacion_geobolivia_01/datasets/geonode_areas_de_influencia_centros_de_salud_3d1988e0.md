---
type: "Dataset"
title: "Áreas de influencia centros de salud"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_areas_de_influencia_centros_de_salud_3d1988e0"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_areas_de_influencia_centros_de_salud_3d1988e0)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_areas_de_influencia_centros_de_salud_3d1988e0/metadata.json"
    title: "Metadatos de geonode:areas_de_influencia_centros_de_salud_3d1988e0 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_areas_de_influencia_centros_de_salud_3d1988e0/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Áreas de influencia centros de salud"
    alt_label:
      - "geonode:areas_de_influencia_centros_de_salud_3d1988e0"
      - "geodatosbolivia_planificacion_geobolivia_geonode_areas_de_influencia_centros_de_salud_3d1988e0"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_areas_de_influencia_centros_de_salud_3d1988e0/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3613018
      sha256: "71ca15c6af9fb9e05811660167d4fb975332ee657d2320d1b47b3c318c94ed8e"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_areas_de_influencia_centros_de_salud_3d1988e0/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 11430512
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_areas_de_influencia_centros_de_salud_3d1988e0/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 428195
      sha256: "e0322f3fc466fb8303c6916237fc88278934b901c1efd252c14d26d286585551"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_areas_de_influencia_centros_de_salud_3d1988e0/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_areas_de_influencia_centros_de_salud_3d1988e0/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_areas_de_influencia_centros_de_salud_3d1988e0/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.582623, -22.869508, -57.69331, -9.686401]
---

# Áreas de influencia centros de salud

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:areas_de_influencia_centros_de_salud_3d1988e0`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_areas_de_influencia_centros_de_salud_3d1988e0`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_areas_de_influencia_centros_de_salud_3d1988e0)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 3205
- **Extensión WGS84:** `[-69.582623, -22.869508, -57.69331, -9.686401]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_areas_de_influencia_centros_de_salud_3d1988e0/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_areas_de_influencia_centros_de_salud_3d1988e0) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_areas_de_influencia_centros_de_salud_3d1988e0`).
[^metadata]: Metadatos de geonode:areas_de_influencia_centros_de_salud_3d1988e0 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_areas_de_influencia_centros_de_salud_3d1988e0/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_areas_de_influencia_centros_de_salud_3d1988e0/datapackage.json`).
