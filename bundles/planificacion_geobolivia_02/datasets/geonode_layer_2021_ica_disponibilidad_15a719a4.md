---
type: "Dataset"
title: "Layer 2021 ica disponibilidad"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_layer_2021_ica_disponibilidad_15a719a4"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_layer_2021_ica_disponibilidad_15a719a4)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_layer_2021_ica_disponibilidad_15a719a4/metadata.json"
    title: "Metadatos de geonode:layer_2021_ica_disponibilidad_15a719a4 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_layer_2021_ica_disponibilidad_15a719a4/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Layer 2021 ica disponibilidad"
    alt_label:
      - "geonode:layer_2021_ica_disponibilidad_15a719a4"
      - "geodatosbolivia_planificacion_geobolivia_geonode_layer_2021_ica_disponibilidad_15a719a4"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_layer_2021_ica_disponibilidad_15a719a4/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6565413
      sha256: "20107fa02ce8c4e2f3e56b0bae52c9cfb43fe246299fd11aa2d5d78368f9cd57"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_layer_2021_ica_disponibilidad_15a719a4/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 40806390
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_layer_2021_ica_disponibilidad_15a719a4/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1838134
      sha256: "f5c01ce5fdcf40955dc8c71c9e775c11fbe736e3b19e512d7cf83cfbeeff0612"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_layer_2021_ica_disponibilidad_15a719a4/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_layer_2021_ica_disponibilidad_15a719a4/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_layer_2021_ica_disponibilidad_15a719a4/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.645246, -22.906568, -57.454434, -9.669633]
---

# Layer 2021 ica disponibilidad

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:layer_2021_ica_disponibilidad_15a719a4`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_layer_2021_ica_disponibilidad_15a719a4`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_layer_2021_ica_disponibilidad_15a719a4)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 678
- **Extensión WGS84:** `[-69.645246, -22.906568, -57.454434, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_layer_2021_ica_disponibilidad_15a719a4/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_layer_2021_ica_disponibilidad_15a719a4) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_layer_2021_ica_disponibilidad_15a719a4`).
[^metadata]: Metadatos de geonode:layer_2021_ica_disponibilidad_15a719a4 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_layer_2021_ica_disponibilidad_15a719a4/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_layer_2021_ica_disponibilidad_15a719a4/datapackage.json`).
