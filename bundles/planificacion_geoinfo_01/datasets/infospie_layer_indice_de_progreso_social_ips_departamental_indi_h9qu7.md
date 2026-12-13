---
type: "Dataset"
title: "Índice de Progreso Social (IPS) Departamental - Indicador de Vivienda"
description: "El mapa muestra el componente Vivienda del Índice de Progreso Social (IPS) a nivel departamental en Bolivia, perteneciente a la dimensión Necesidades Humanas Básicas. Este componente evalúa las condiciones de habitabilidad de los hogares en cada departamento mediante indicadores relacionados con el…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_indice_de_progreso_social_ips_depa_6d2911fd8593"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_indice_de_progreso_social_ips_depa_6d2911fd8593)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_indice_de_progreso_social_ips_departamental_indi_h9qu7/metadata.json"
    title: "Metadatos de infospie:layer_indice_de_progreso_social_ips_departamental__indi_h9qu7 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_indice_de_progreso_social_ips_departamental_indi_h9qu7/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Índice de Progreso Social (IPS) Departamental - Indicador de Vivienda"
    alt_label:
      - "infospie:layer_indice_de_progreso_social_ips_departamental__indi_h9qu7"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_indice_de_progreso_social_ips_depa_6d2911fd8593"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_indice_de_progreso_social_ips_depa_6d2911fd8593/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2223271
      sha256: "e5644c9c8a2464bc15bca8aae69134ead7bcbc0ffd31e60b972a0e653c202d70"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_indice_de_progreso_social_ips_depa_6d2911fd8593/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 6398521
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_indice_de_progreso_social_ips_depa_6d2911fd8593/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 328728
      sha256: "4effaeb1b64487f803a7fad5c955e7737c6848a790bc025efa198988344f5347"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_indice_de_progreso_social_ips_departamental_indi_h9qu7/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_indice_de_progreso_social_ips_departamental_indi_h9qu7/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_indice_de_progreso_social_ips_departamental_indi_h9qu7/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644931, -22.898048, -57.454434, -9.669633]
---

# Índice de Progreso Social (IPS) Departamental - Indicador de Vivienda

El mapa muestra el componente Vivienda del Índice de Progreso Social (IPS) a nivel departamental en Bolivia, perteneciente a la dimensión Necesidades Humanas Básicas. Este componente evalúa las condiciones de habitabilidad de los hogares en cada departamento mediante indicadores relacionados con el acceso a electricidad, disponibilidad de espacio adecuado para dormir, espacio exclusivo para cocinar y acceso a una vivienda adecuada. Los resultados permiten identificar las brechas territoriales en las condiciones habitacionales de la población, constituyéndose en un insumo para el análisis del bienestar social y la formulación de políticas públicas orientadas a mejorar la calidad de vida y garantizar viviendas dignas y seguras.

## Ficha técnica

- **Capa original:** `infospie:layer_indice_de_progreso_social_ips_departamental__indi_h9qu7`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_indice_de_progreso_social_ips_depa_6d2911fd8593`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_indice_de_progreso_social_ips_depa_6d2911fd8593)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 9
- **Extensión WGS84:** `[-69.644931, -22.898048, -57.454434, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_indice_de_progreso_social_ips_departamental_indi_h9qu7/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_indice_de_progreso_social_ips_depa_6d2911fd8593) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_indice_de_progreso_social_ips_depa_6d2911fd8593`).
[^metadata]: Metadatos de infospie:layer_indice_de_progreso_social_ips_departamental__indi_h9qu7 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_indice_de_progreso_social_ips_departamental_indi_h9qu7/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_indice_de_progreso_social_ips_departamental_indi_h9qu7/datapackage.json`).
