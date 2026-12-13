---
type: "Dataset"
title: "Índice de Progreso Social (IPS) - Indicador de Salud y Bienestar"
description: "El mapa muestra el componente Salud y Bienestar del Índice de Progreso Social (IPS) a nivel municipal en Bolivia, perteneciente a la dimensión Fundamentos del Bienestar. Este componente evalúa las condiciones de salud física y mental de la población mediante indicadores relacionados con la esperanz…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_indice_de_progreso_social_ips_indi_eac1e8fcbb3d"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_indice_de_progreso_social_ips_indi_eac1e8fcbb3d)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_indice_de_progreso_social_ips_indicador_de_salud_ibbqh/metadata.json"
    title: "Metadatos de infospie:layer_indice_de_progreso_social_ips__indicador_de_salud_ibbqh en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_indice_de_progreso_social_ips_indicador_de_salud_ibbqh/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Índice de Progreso Social (IPS) - Indicador de Salud y Bienestar"
    alt_label:
      - "infospie:layer_indice_de_progreso_social_ips__indicador_de_salud_ibbqh"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_indice_de_progreso_social_ips_indi_eac1e8fcbb3d"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_indice_de_progreso_social_ips_indi_eac1e8fcbb3d/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 8252382
      sha256: "a789cde504bfdb4d39c15054bd917542be178ba0b56782cd00667a095a6da69a"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_indice_de_progreso_social_ips_indi_eac1e8fcbb3d/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 27726553
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_indice_de_progreso_social_ips_indi_eac1e8fcbb3d/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1963328
      sha256: "a8293b6002a6ab3c8d86b38115941df912c35c9b8782950b0db2d2578201acd1"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_indice_de_progreso_social_ips_indicador_de_salud_ibbqh/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_indice_de_progreso_social_ips_indicador_de_salud_ibbqh/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_indice_de_progreso_social_ips_indicador_de_salud_ibbqh/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644931, -22.898048, -57.454434, -9.669633]
---

# Índice de Progreso Social (IPS) - Indicador de Salud y Bienestar

El mapa muestra el componente Salud y Bienestar del Índice de Progreso Social (IPS) a nivel municipal en Bolivia, perteneciente a la dimensión Fundamentos del Bienestar. Este componente evalúa las condiciones de salud física y mental de la población mediante indicadores relacionados con la esperanza de vida, mortalidad prematura por enfermedades no transmisibles, salud mental, acceso a servicios médicos básicos y tasa de suicidios.

## Ficha técnica

- **Capa original:** `infospie:layer_indice_de_progreso_social_ips__indicador_de_salud_ibbqh`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_indice_de_progreso_social_ips_indi_eac1e8fcbb3d`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_indice_de_progreso_social_ips_indi_eac1e8fcbb3d)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 350
- **Extensión WGS84:** `[-69.644931, -22.898048, -57.454434, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_indice_de_progreso_social_ips_indicador_de_salud_ibbqh/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_indice_de_progreso_social_ips_indi_eac1e8fcbb3d) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_indice_de_progreso_social_ips_indi_eac1e8fcbb3d`).
[^metadata]: Metadatos de infospie:layer_indice_de_progreso_social_ips__indicador_de_salud_ibbqh en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_indice_de_progreso_social_ips_indicador_de_salud_ibbqh/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_indice_de_progreso_social_ips_indicador_de_salud_ibbqh/datapackage.json`).
