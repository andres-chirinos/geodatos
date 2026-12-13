---
type: "Dataset"
title: "layer_aeropuertos_i0zzk"
description: "Capa vectorial infospie:layer_aeropuertos_i0zzk de Sistema GeoInfo del Ministerio de Planificación archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_aeropuertos_i0zzk"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_aeropuertos_i0zzk)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_aeropuertos_i0zzk/metadata.json"
    title: "Metadatos de infospie:layer_aeropuertos_i0zzk en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_aeropuertos_i0zzk/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_aeropuertos_i0zzk"
    alt_label:
      - "infospie:layer_aeropuertos_i0zzk"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_aeropuertos_i0zzk"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_aeropuertos_i0zzk/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5921
      sha256: "50bd819a3ce310ae73b838743005f244df03ab5fdff39067e216fc5b5be6a5ef"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_aeropuertos_i0zzk/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 11754
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_aeropuertos_i0zzk/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 21518
      sha256: "d57dcca62f9fb6a627d3ebfb2e5ca56d9394a9079ac47b7b77cd765504e945cf"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_aeropuertos_i0zzk/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_aeropuertos_i0zzk/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_aeropuertos_i0zzk/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.088, -22.770942, -57.820453, -10.822363]
---

# layer_aeropuertos_i0zzk

Capa vectorial infospie:layer_aeropuertos_i0zzk de Sistema GeoInfo del Ministerio de Planificación archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infospie:layer_aeropuertos_i0zzk`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_aeropuertos_i0zzk`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_aeropuertos_i0zzk)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 42
- **Extensión WGS84:** `[-69.088, -22.770942, -57.820453, -10.822363]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_aeropuertos_i0zzk/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_aeropuertos_i0zzk) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_aeropuertos_i0zzk`).
[^metadata]: Metadatos de infospie:layer_aeropuertos_i0zzk en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_aeropuertos_i0zzk/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_aeropuertos_i0zzk/datapackage.json`).
