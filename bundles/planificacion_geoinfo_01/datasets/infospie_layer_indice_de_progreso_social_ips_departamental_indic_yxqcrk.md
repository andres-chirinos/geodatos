---
type: "Dataset"
title: "Índice de Progreso Social (IPS) Departamental- Indicador de Acceso a Conocimientos Básicos"
description: "El mapa muestra el componente Acceso a Conocimientos Básicos del Índice de Progreso Social (IPS) a nivel departamental en Bolivia, perteneciente a la dimensión Fundamentos del Bienestar. Este componente evalúa el acceso y la permanencia de la población en el sistema educativo de cada departamento m…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_indice_de_progreso_social_ips_depa_23215bdc1b82"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_indice_de_progreso_social_ips_depa_23215bdc1b82)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_indice_de_progreso_social_ips_departamental_indic_yxqcrk/metadata.json"
    title: "Metadatos de infospie:layer_indice_de_progreso_social_ips_departamental_indic_yxqcrk en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_indice_de_progreso_social_ips_departamental_indic_yxqcrk/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Índice de Progreso Social (IPS) Departamental- Indicador de Acceso a Conocimientos Básicos"
    alt_label:
      - "infospie:layer_indice_de_progreso_social_ips_departamental_indic_yxqcrk"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_indice_de_progreso_social_ips_depa_23215bdc1b82"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_indice_de_progreso_social_ips_depa_23215bdc1b82/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2223276
      sha256: "8fcc79d7f44cc50ec7f3a988b60a9878764fdab6e07fff6dced92521d55b6d5b"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_indice_de_progreso_social_ips_depa_23215bdc1b82/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 6398531
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_indice_de_progreso_social_ips_depa_23215bdc1b82/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 329217
      sha256: "a4e646e31c6b160c53ff852ee9b41a0a649bf1b02acd1c2c59439090feb364b4"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_indice_de_progreso_social_ips_departamental_indic_yxqcrk/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_indice_de_progreso_social_ips_departamental_indic_yxqcrk/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_indice_de_progreso_social_ips_departamental_indic_yxqcrk/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644931, -22.898048, -57.454434, -9.669633]
---

# Índice de Progreso Social (IPS) Departamental- Indicador de Acceso a Conocimientos Básicos

El mapa muestra el componente Acceso a Conocimientos Básicos del Índice de Progreso Social (IPS) a nivel departamental en Bolivia, perteneciente a la dimensión Fundamentos del Bienestar. Este componente evalúa el acceso y la permanencia de la población en el sistema educativo de cada departamento mediante indicadores relacionados con alfabetización, conclusión de estudios primarios y secundarios, abandono escolar y brechas de género en la educación.

## Ficha técnica

- **Capa original:** `infospie:layer_indice_de_progreso_social_ips_departamental_indic_yxqcrk`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_indice_de_progreso_social_ips_depa_23215bdc1b82`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_indice_de_progreso_social_ips_depa_23215bdc1b82)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 9
- **Extensión WGS84:** `[-69.644931, -22.898048, -57.454434, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_indice_de_progreso_social_ips_departamental_indic_yxqcrk/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_indice_de_progreso_social_ips_depa_23215bdc1b82) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_indice_de_progreso_social_ips_depa_23215bdc1b82`).
[^metadata]: Metadatos de infospie:layer_indice_de_progreso_social_ips_departamental_indic_yxqcrk en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_indice_de_progreso_social_ips_departamental_indic_yxqcrk/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_indice_de_progreso_social_ips_departamental_indic_yxqcrk/datapackage.json`).
