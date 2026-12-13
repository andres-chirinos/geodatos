---
type: "Dataset"
title: "Amenaza de Granizo por Días"
description: "El mapa presenta el nivel de amenaza de granizo clasificadas en la consecutividad de días con granizo en el territorio nacional."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_amenaza_de_granizo_por_dias_6nn5j"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_amenaza_de_granizo_por_dias_6nn5j)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_amenaza_de_granizo_por_dias_6nn5j/metadata.json"
    title: "Metadatos de infospie:layer_amenaza_de_granizo_por_dias_6nn5j en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_amenaza_de_granizo_por_dias_6nn5j/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Amenaza de Granizo por Días"
    alt_label:
      - "infospie:layer_amenaza_de_granizo_por_dias_6nn5j"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_amenaza_de_granizo_por_dias_6nn5j"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_amenaza_de_granizo_por_dias_6nn5j/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 8632614
      sha256: "36d775b0ddbae5c903f472622e5d102494bcca9cffd999a4978050b7dc6fbc51"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_amenaza_de_granizo_por_dias_6nn5j/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 29955809
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_amenaza_de_granizo_por_dias_6nn5j/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 2519784
      sha256: "9d058aa01b498fff64b3f2e82c5c4af76d795b3caae8faf135cc22a3c11d1b29"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_amenaza_de_granizo_por_dias_6nn5j/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_amenaza_de_granizo_por_dias_6nn5j/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_amenaza_de_granizo_por_dias_6nn5j/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.659739, -22.900361, -57.454434, -9.669633]
---

# Amenaza de Granizo por Días

El mapa presenta el nivel de amenaza de granizo clasificadas en la consecutividad de días con granizo en el territorio nacional.

## Ficha técnica

- **Capa original:** `infospie:layer_amenaza_de_granizo_por_dias_6nn5j`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_amenaza_de_granizo_por_dias_6nn5j`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_amenaza_de_granizo_por_dias_6nn5j)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 2445
- **Extensión WGS84:** `[-69.659739, -22.900361, -57.454434, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_amenaza_de_granizo_por_dias_6nn5j/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_amenaza_de_granizo_por_dias_6nn5j) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_amenaza_de_granizo_por_dias_6nn5j`).
[^metadata]: Metadatos de infospie:layer_amenaza_de_granizo_por_dias_6nn5j en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_amenaza_de_granizo_por_dias_6nn5j/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_amenaza_de_granizo_por_dias_6nn5j/datapackage.json`).
