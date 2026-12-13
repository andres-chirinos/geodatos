---
type: "Dataset"
title: "Generación eléctrica"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_generacion_electrica_e681eba3e5490b1c6_4a4ef29dcfb7"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_generacion_electrica_e681eba3e5490b1c6_4a4ef29dcfb7)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_generacion_electrica_e681eba3e5490b1c62db37c5da6d5_11655539/metadata.json"
    title: "Metadatos de geonode:generacion_electrica_e681eba3e5490b1c62db37c5da6d5_11655539 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_generacion_electrica_e681eba3e5490b1c62db37c5da6d5_11655539/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Generación eléctrica"
    alt_label:
      - "geonode:generacion_electrica_e681eba3e5490b1c62db37c5da6d5_11655539"
      - "geodatosbolivia_planificacion_geobolivia_geonode_generacion_electrica_e681eba3e5490b1c6_4a4ef29dcfb7"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_generacion_electrica_e681eba3e5490b1c6_4a4ef29dcfb7/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 7291
      sha256: "dbb756a52bff79d6b3732595cba8d7a222bc4f2478340e427b43367392214e09"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_generacion_electrica_e681eba3e5490b1c6_4a4ef29dcfb7/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 26639
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_generacion_electrica_e681eba3e5490b1c6_4a4ef29dcfb7/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 23599
      sha256: "7d83931206d6169949cc9e6b8c03350d6f6ea901a426f773fae96e52b3ee0d2d"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_generacion_electrica_e681eba3e5490b1c62db37c5da6d5_11655539/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_generacion_electrica_e681eba3e5490b1c62db37c5da6d5_11655539/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_generacion_electrica_e681eba3e5490b1c62db37c5da6d5_11655539/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.762551, -22.735455, -58.043194, -10.540529]
---

# Generación eléctrica

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:generacion_electrica_e681eba3e5490b1c62db37c5da6d5_11655539`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_generacion_electrica_e681eba3e5490b1c6_4a4ef29dcfb7`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_generacion_electrica_e681eba3e5490b1c6_4a4ef29dcfb7)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 68
- **Extensión WGS84:** `[-68.762551, -22.735455, -58.043194, -10.540529]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_generacion_electrica_e681eba3e5490b1c62db37c5da6d5_11655539/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_generacion_electrica_e681eba3e5490b1c6_4a4ef29dcfb7) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_generacion_electrica_e681eba3e5490b1c6_4a4ef29dcfb7`).
[^metadata]: Metadatos de geonode:generacion_electrica_e681eba3e5490b1c62db37c5da6d5_11655539 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_generacion_electrica_e681eba3e5490b1c62db37c5da6d5_11655539/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_generacion_electrica_e681eba3e5490b1c62db37c5da6d5_11655539/datapackage.json`).
