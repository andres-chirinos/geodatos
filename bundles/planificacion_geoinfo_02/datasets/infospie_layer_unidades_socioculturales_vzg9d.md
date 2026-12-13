---
type: "Dataset"
title: "Unidades Socioculturales"
description: "El mapa presenta las unidades socioculturales que hacen referencia a los grupos con similares características sociales o culturales, como ser: indígenas, originarios, campesinos, interculturales, agroindustriales, empresarios forestales, entre otros"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_unidades_socioculturales_vzg9d"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_unidades_socioculturales_vzg9d)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_unidades_socioculturales_vzg9d/metadata.json"
    title: "Metadatos de infospie:layer_unidades_socioculturales_vzg9d en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_unidades_socioculturales_vzg9d/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Unidades Socioculturales"
    alt_label:
      - "infospie:layer_unidades_socioculturales_vzg9d"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_unidades_socioculturales_vzg9d"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_unidades_socioculturales_vzg9d/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 65876234
      sha256: "b72b3a01579933463a36f004a4b46e057f690e547af3da59406fc562d34943ca"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_unidades_socioculturales_vzg9d/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 203198904
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_unidades_socioculturales_vzg9d/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 23547881
      sha256: "3777e1b546c9443613aae1bfe666e9197de9e79179509709ad2e5c331cac241e"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_unidades_socioculturales_vzg9d/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_unidades_socioculturales_vzg9d/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_unidades_socioculturales_vzg9d/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.574727, -22.905578, -57.534386, -9.703032]
---

# Unidades Socioculturales

El mapa presenta las unidades socioculturales que hacen referencia a los grupos con similares características sociales o culturales, como ser: indígenas, originarios, campesinos, interculturales, agroindustriales, empresarios forestales, entre otros

## Ficha técnica

- **Capa original:** `infospie:layer_unidades_socioculturales_vzg9d`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_unidades_socioculturales_vzg9d`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_unidades_socioculturales_vzg9d)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1724
- **Extensión WGS84:** `[-69.574727, -22.905578, -57.534386, -9.703032]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_unidades_socioculturales_vzg9d/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_unidades_socioculturales_vzg9d) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_unidades_socioculturales_vzg9d`).
[^metadata]: Metadatos de infospie:layer_unidades_socioculturales_vzg9d en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_unidades_socioculturales_vzg9d/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_unidades_socioculturales_vzg9d/datapackage.json`).
