---
type: "Dataset"
title: "Índice de Progreso Social (IPS) - Indicador de Vivienda"
description: "El mapa muestra el componente Vivienda del Índice de Progreso Social (IPS) a nivel municipal en Bolivia, perteneciente a la dimensión Necesidades Humanas Básicas. Este componente evalúa las condiciones de habitabilidad de los hogares mediante indicadores relacionados con el acceso a electricidad, d…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_indice_de_progreso_social_ips_indi_d5566033f4f4"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_indice_de_progreso_social_ips_indi_d5566033f4f4)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_indice_de_progreso_social_ips_indicador_de_vivie_hfn1k/metadata.json"
    title: "Metadatos de infospie:layer_indice_de_progreso_social_ips__indicador_de_vivie_hfn1k en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_indice_de_progreso_social_ips_indicador_de_vivie_hfn1k/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Índice de Progreso Social (IPS) - Indicador de Vivienda"
    alt_label:
      - "infospie:layer_indice_de_progreso_social_ips__indicador_de_vivie_hfn1k"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_indice_de_progreso_social_ips_indi_d5566033f4f4"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_indice_de_progreso_social_ips_indi_d5566033f4f4/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 8252399
      sha256: "b3aa5d5354ad7c692a31e1c07f1e8bc51e8c797102d621f9a1434593e0f7d747"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_indice_de_progreso_social_ips_indi_d5566033f4f4/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 27726534
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_indice_de_progreso_social_ips_indi_d5566033f4f4/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1964182
      sha256: "26ca0919b2c88702245164b8b5efd0f75a6215cee3c4245e6fdff8b100d5de0f"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_indice_de_progreso_social_ips_indicador_de_vivie_hfn1k/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_indice_de_progreso_social_ips_indicador_de_vivie_hfn1k/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_indice_de_progreso_social_ips_indicador_de_vivie_hfn1k/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644931, -22.898048, -57.454434, -9.669633]
---

# Índice de Progreso Social (IPS) - Indicador de Vivienda

El mapa muestra el componente Vivienda del Índice de Progreso Social (IPS) a nivel municipal en Bolivia, perteneciente a la dimensión Necesidades Humanas Básicas. Este componente evalúa las condiciones de habitabilidad de los hogares mediante indicadores relacionados con el acceso a electricidad, disponibilidad de espacio adecuado para dormir, espacio exclusivo para cocinar y acceso a una vivienda adecuada.

## Ficha técnica

- **Capa original:** `infospie:layer_indice_de_progreso_social_ips__indicador_de_vivie_hfn1k`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_indice_de_progreso_social_ips_indi_d5566033f4f4`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_indice_de_progreso_social_ips_indi_d5566033f4f4)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 350
- **Extensión WGS84:** `[-69.644931, -22.898048, -57.454434, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_indice_de_progreso_social_ips_indicador_de_vivie_hfn1k/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_indice_de_progreso_social_ips_indi_d5566033f4f4) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_indice_de_progreso_social_ips_indi_d5566033f4f4`).
[^metadata]: Metadatos de infospie:layer_indice_de_progreso_social_ips__indicador_de_vivie_hfn1k en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_indice_de_progreso_social_ips_indicador_de_vivie_hfn1k/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_indice_de_progreso_social_ips_indicador_de_vivie_hfn1k/datapackage.json`).
