---
type: "Dataset"
title: "Índice de Progreso Social (IPS) - Indicador de Agua y Saneamiento"
description: "El mapa muestra el componente Agua y Saneamiento del Índice de Progreso Social (IPS) a nivel municipal en Bolivia, perteneciente a la dimensión Necesidades Humanas Básicas. Este componente evalúa las condiciones de acceso de la población a servicios básicos de agua y saneamiento mediante indicadore…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_indice_de_progreso_social_ips_indi_b5097df9a83e"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_indice_de_progreso_social_ips_indi_b5097df9a83e)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_indice_de_progreso_social_ips_indicador_de_agua_pvee3j/metadata.json"
    title: "Metadatos de infospie:layer_indice_de_progreso_social_ips__indicador_de_agua__pvee3j en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_indice_de_progreso_social_ips_indicador_de_agua_pvee3j/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Índice de Progreso Social (IPS) - Indicador de Agua y Saneamiento"
    alt_label:
      - "infospie:layer_indice_de_progreso_social_ips__indicador_de_agua__pvee3j"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_indice_de_progreso_social_ips_indi_b5097df9a83e"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_indice_de_progreso_social_ips_indi_b5097df9a83e/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 8253321
      sha256: "5c2e2c90e8f11818cb813f430ac2abfb4f204f6ea6f1963ee0ae12c22226ca08"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_indice_de_progreso_social_ips_indi_b5097df9a83e/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 27769600
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_indice_de_progreso_social_ips_indi_b5097df9a83e/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1963565
      sha256: "3e0cc10e4bf8b2ea62d0ef4252a6bac46c76a4fcfb103c5566c86dfac2fc8978"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_indice_de_progreso_social_ips_indicador_de_agua_pvee3j/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_indice_de_progreso_social_ips_indicador_de_agua_pvee3j/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_indice_de_progreso_social_ips_indicador_de_agua_pvee3j/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644931, -22.898048, -57.454434, -9.669633]
---

# Índice de Progreso Social (IPS) - Indicador de Agua y Saneamiento

El mapa muestra el componente Agua y Saneamiento del Índice de Progreso Social (IPS) a nivel municipal en Bolivia, perteneciente a la dimensión Necesidades Humanas Básicas. Este componente evalúa las condiciones de acceso de la población a servicios básicos de agua y saneamiento mediante indicadores relacionados con el acceso a agua por cañería o pileta pública, acceso rural a fuentes mejoradas de agua, acceso a fuentes mejoradas de saneamiento y acceso a fuentes mejoradas de saneamiento rural.

## Ficha técnica

- **Capa original:** `infospie:layer_indice_de_progreso_social_ips__indicador_de_agua__pvee3j`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_indice_de_progreso_social_ips_indi_b5097df9a83e`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_indice_de_progreso_social_ips_indi_b5097df9a83e)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 350
- **Extensión WGS84:** `[-69.644931, -22.898048, -57.454434, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_indice_de_progreso_social_ips_indicador_de_agua_pvee3j/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_indice_de_progreso_social_ips_indi_b5097df9a83e) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_indice_de_progreso_social_ips_indi_b5097df9a83e`).
[^metadata]: Metadatos de infospie:layer_indice_de_progreso_social_ips__indicador_de_agua__pvee3j en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_indice_de_progreso_social_ips_indicador_de_agua_pvee3j/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_indice_de_progreso_social_ips_indicador_de_agua_pvee3j/datapackage.json`).
