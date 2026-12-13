---
type: "Dataset"
title: "Índice de Progreso Social (IPS) Departamental - Indicador de Salud y Bienestar"
description: "El mapa muestra el componente Salud y Bienestar del Índice de Progreso Social (IPS) a nivel departamental en Bolivia, perteneciente a la dimensión Fundamentos del Bienestar. Este componente evalúa las condiciones de salud física y mental de la población en cada departamento mediante indicadores rel…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_indice_de_progreso_social_ips_depa_3ee0e832ceea"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_indice_de_progreso_social_ips_depa_3ee0e832ceea)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_indice_de_progreso_social_ips_departamental_indi_lekd4i/metadata.json"
    title: "Metadatos de infospie:layer_indice_de_progreso_social_ips_departamental__indi_lekd4i en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_indice_de_progreso_social_ips_departamental_indi_lekd4i/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Índice de Progreso Social (IPS) Departamental - Indicador de Salud y Bienestar"
    alt_label:
      - "infospie:layer_indice_de_progreso_social_ips_departamental__indi_lekd4i"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_indice_de_progreso_social_ips_depa_3ee0e832ceea"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_indice_de_progreso_social_ips_depa_3ee0e832ceea/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2223274
      sha256: "0f79b13215c9f596da82a6ee85f2aa52968ca3daab5cc08b225d007019c99e5a"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_indice_de_progreso_social_ips_depa_3ee0e832ceea/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 6398532
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_indice_de_progreso_social_ips_depa_3ee0e832ceea/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 328889
      sha256: "b99a76ffeb7b470c34b29ca67de004b8cb922a07718079fa30610a6f63898215"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_indice_de_progreso_social_ips_departamental_indi_lekd4i/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_indice_de_progreso_social_ips_departamental_indi_lekd4i/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_indice_de_progreso_social_ips_departamental_indi_lekd4i/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644931, -22.898048, -57.454434, -9.669633]
---

# Índice de Progreso Social (IPS) Departamental - Indicador de Salud y Bienestar

El mapa muestra el componente Salud y Bienestar del Índice de Progreso Social (IPS) a nivel departamental en Bolivia, perteneciente a la dimensión Fundamentos del Bienestar. Este componente evalúa las condiciones de salud física y mental de la población en cada departamento mediante indicadores relacionados con la esperanza de vida, mortalidad prematura por enfermedades no transmisibles, salud mental, acceso a servicios médicos básicos y tasa de suicidios.

## Ficha técnica

- **Capa original:** `infospie:layer_indice_de_progreso_social_ips_departamental__indi_lekd4i`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_indice_de_progreso_social_ips_depa_3ee0e832ceea`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_indice_de_progreso_social_ips_depa_3ee0e832ceea)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 9
- **Extensión WGS84:** `[-69.644931, -22.898048, -57.454434, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_indice_de_progreso_social_ips_departamental_indi_lekd4i/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_indice_de_progreso_social_ips_depa_3ee0e832ceea) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_indice_de_progreso_social_ips_depa_3ee0e832ceea`).
[^metadata]: Metadatos de infospie:layer_indice_de_progreso_social_ips_departamental__indi_lekd4i en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_indice_de_progreso_social_ips_departamental_indi_lekd4i/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_indice_de_progreso_social_ips_departamental_indi_lekd4i/datapackage.json`).
