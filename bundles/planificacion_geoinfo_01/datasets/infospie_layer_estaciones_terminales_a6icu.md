---
type: "Dataset"
title: "layer_estaciones_terminales_a6icu"
description: "Capa vectorial infospie:layer_estaciones_terminales_a6icu de Sistema GeoInfo del Ministerio de Planificación archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_estaciones_terminales_a6icu"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_estaciones_terminales_a6icu)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_estaciones_terminales_a6icu/metadata.json"
    title: "Metadatos de infospie:layer_estaciones_terminales_a6icu en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_estaciones_terminales_a6icu/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_estaciones_terminales_a6icu"
    alt_label:
      - "infospie:layer_estaciones_terminales_a6icu"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_estaciones_terminales_a6icu"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_estaciones_terminales_a6icu/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4826
      sha256: "90fd0ccae269d7bbc2e668dde1e2537530ca439eca7eb8824262de742de31f23"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_estaciones_terminales_a6icu/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 9462
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_estaciones_terminales_a6icu/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 20722
      sha256: "02641e73bc0eefc05586d79018221f4bf0ea9dcac8335c0140e88f3487ad1dca"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_estaciones_terminales_a6icu/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_estaciones_terminales_a6icu/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_estaciones_terminales_a6icu/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.755084, -22.734296, -57.715417, -10.850002]
---

# layer_estaciones_terminales_a6icu

Capa vectorial infospie:layer_estaciones_terminales_a6icu de Sistema GeoInfo del Ministerio de Planificación archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infospie:layer_estaciones_terminales_a6icu`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_estaciones_terminales_a6icu`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_estaciones_terminales_a6icu)[^archive]
- **Fecha de archivado:** `2026-05-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 32
- **Extensión WGS84:** `[-68.755084, -22.734296, -57.715417, -10.850002]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_estaciones_terminales_a6icu/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_estaciones_terminales_a6icu) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_estaciones_terminales_a6icu`).
[^metadata]: Metadatos de infospie:layer_estaciones_terminales_a6icu en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_estaciones_terminales_a6icu/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_estaciones_terminales_a6icu/datapackage.json`).
