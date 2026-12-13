---
type: "Dataset"
title: "Puentes"
description: "El mapa presenta puentes de la red vial fundamental 2023."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "planificacion_geoinfo"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_puentessss_g6t7l"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_puentessss_g6t7l)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_puentessss_g6t7l/metadata.json"
    title: "Metadatos de infospie:layer_puentessss_g6t7l en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_puentessss_g6t7l/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Puentes"
    alt_label:
      - "infospie:layer_puentessss_g6t7l"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_puentessss_g6t7l"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_puentessss_g6t7l/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 67943
      sha256: "20e8a6824fa0d9f54347dcc14c149aa5bd540f397e3ac74c6bac6accaa5b9649"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_puentessss_g6t7l/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 281388
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_puentessss_g6t7l/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 37754
      sha256: "379c6a3109ec183030784bf7db80ead913e0c08307bab59f4264f4fbd09103ee"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/planificacion_geoinfo.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_puentessss_g6t7l/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_puentessss_g6t7l/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_puentessss_g6t7l/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.321308, -22.717877, -58.431045, -10.962055]
---

# Puentes

El mapa presenta puentes de la red vial fundamental 2023.

## Ficha técnica

- **Capa original:** `infospie:layer_puentessss_g6t7l`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_puentessss_g6t7l`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_puentessss_g6t7l)[^archive]
- **Fecha de archivado:** `2026-05-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 816
- **Extensión WGS84:** `[-69.321308, -22.717877, -58.431045, -10.962055]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_puentessss_g6t7l/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_puentessss_g6t7l) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_puentessss_g6t7l`).
[^metadata]: Metadatos de infospie:layer_puentessss_g6t7l en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_puentessss_g6t7l/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_puentessss_g6t7l/datapackage.json`).
