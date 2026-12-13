---
type: "Dataset"
title: "Promedio de años de estudio"
description: "El mapa presenta el promedio de años de estudio por grupos de edades en distintas regiones a nivel nacional."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_promedio_de_anos_de_estudio_hu4rt"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_promedio_de_anos_de_estudio_hu4rt)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_promedio_de_anos_de_estudio_hu4rt/metadata.json"
    title: "Metadatos de infospie:layer_promedio_de_anos_de_estudio_hu4rt en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_promedio_de_anos_de_estudio_hu4rt/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Promedio de años de estudio"
    alt_label:
      - "infospie:layer_promedio_de_anos_de_estudio_hu4rt"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_promedio_de_anos_de_estudio_hu4rt"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_promedio_de_anos_de_estudio_hu4rt/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 10226141
      sha256: "cadd66c329e266ccd59dff81e487f2d623d8f4494fd6480b405937e05f101a6b"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_promedio_de_anos_de_estudio_hu4rt/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 35625794
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_promedio_de_anos_de_estudio_hu4rt/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 4280763
      sha256: "fc403933c31b7965753cc983b9aaa60a59344af18db2212ccce1d724847c3a9a"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_promedio_de_anos_de_estudio_hu4rt/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_promedio_de_anos_de_estudio_hu4rt/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_promedio_de_anos_de_estudio_hu4rt/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.556639, -22.8526, -57.563686, -9.833629]
---

# Promedio de años de estudio

El mapa presenta el promedio de años de estudio por grupos de edades en distintas regiones a nivel nacional.

## Ficha técnica

- **Capa original:** `infospie:layer_promedio_de_anos_de_estudio_hu4rt`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_promedio_de_anos_de_estudio_hu4rt`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_promedio_de_anos_de_estudio_hu4rt)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1579
- **Extensión WGS84:** `[-69.556639, -22.8526, -57.563686, -9.833629]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_promedio_de_anos_de_estudio_hu4rt/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_promedio_de_anos_de_estudio_hu4rt) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_promedio_de_anos_de_estudio_hu4rt`).
[^metadata]: Metadatos de infospie:layer_promedio_de_anos_de_estudio_hu4rt en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_promedio_de_anos_de_estudio_hu4rt/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_promedio_de_anos_de_estudio_hu4rt/datapackage.json`).
