---
type: "Dataset"
title: "Monitoreo de Focos de Calor en Bolivia Satélite AQUA, INPE (2020)"
description: "Información geoespacial de la identificación y monitoreo de focos de calor en territorio nacional, información proporcionada por el satélite AQUA y procesada por el División de Procesamiento de Imágenes del INPE de fecha 01 de enero al 05 de octubre del 2020, los datos registrados durante este tiem…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_aqua_inpe_2020_ene_oct_c7c70bd7"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_aqua_inpe_2020_ene_oct_c7c70bd7)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_aqua_inpe_2020_ene_oct_c7c70bd7/metadata.json"
    title: "Metadatos de geonode:aqua_inpe_2020_ene_oct_c7c70bd7 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_aqua_inpe_2020_ene_oct_c7c70bd7/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Monitoreo de Focos de Calor en Bolivia Satélite AQUA, INPE (2020)"
    alt_label:
      - "geonode:aqua_inpe_2020_ene_oct_c7c70bd7"
      - "geodatosbolivia_planificacion_geobolivia_geonode_aqua_inpe_2020_ene_oct_c7c70bd7"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_aqua_inpe_2020_ene_oct_c7c70bd7/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 846024
      sha256: "9e80951f0103f3317d7e3702b9c3530cf29df8a0a7ed65284ba0167b8d34ce84"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_aqua_inpe_2020_ene_oct_c7c70bd7/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 11641081
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_aqua_inpe_2020_ene_oct_c7c70bd7/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 998289
      sha256: "8146796028ca9e72656e2b86e5fbd2ce7954642271878e08916cb44eb713a03b"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_aqua_inpe_2020_ene_oct_c7c70bd7/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_aqua_inpe_2020_ene_oct_c7c70bd7/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_aqua_inpe_2020_ene_oct_c7c70bd7/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.551, -22.782, -57.46, -9.741]
---

# Monitoreo de Focos de Calor en Bolivia Satélite AQUA, INPE (2020)

Información geoespacial de la identificación y monitoreo de focos de calor en territorio nacional, información proporcionada por el satélite AQUA y procesada por el División de Procesamiento de Imágenes del INPE de fecha 01 de enero al 05 de octubre del 2020, los datos registrados durante este tiempo llegan a 28.063 focos de calor. Información obtenida de la pagina web del Instituto Nacional de Investigaciones Espaciales del Brasil (INPE).

## Ficha técnica

- **Capa original:** `geonode:aqua_inpe_2020_ene_oct_c7c70bd7`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_aqua_inpe_2020_ene_oct_c7c70bd7`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_aqua_inpe_2020_ene_oct_c7c70bd7)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 28063
- **Extensión WGS84:** `[-69.551, -22.782, -57.46, -9.741]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_aqua_inpe_2020_ene_oct_c7c70bd7/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_aqua_inpe_2020_ene_oct_c7c70bd7) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_aqua_inpe_2020_ene_oct_c7c70bd7`).
[^metadata]: Metadatos de geonode:aqua_inpe_2020_ene_oct_c7c70bd7 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_aqua_inpe_2020_ene_oct_c7c70bd7/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_aqua_inpe_2020_ene_oct_c7c70bd7/datapackage.json`).
