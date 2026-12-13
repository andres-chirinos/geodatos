---
type: "Dataset"
title: "Índice de Progreso Social (IPS) - Indicador de Libertad Personal y de Elección"
description: "El mapa muestra el componente Libertad Personal y de Elección del Índice de Progreso Social (IPS) a nivel municipal en Bolivia, perteneciente a la dimensión Oportunidades. Este componente evalúa las condiciones que permiten a las personas ejercer libremente sus decisiones de vida mediante indicador…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_indice_de_progreso_social_ips_indi_afbfebc59b7f"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_indice_de_progreso_social_ips_indi_afbfebc59b7f)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_indice_de_progreso_social_ips_indicador_de_liber_j8ubb/metadata.json"
    title: "Metadatos de infospie:layer_indice_de_progreso_social_ips__indicador_de_liber_j8ubb en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_indice_de_progreso_social_ips_indicador_de_liber_j8ubb/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Índice de Progreso Social (IPS) - Indicador de Libertad Personal y de Elección"
    alt_label:
      - "infospie:layer_indice_de_progreso_social_ips__indicador_de_liber_j8ubb"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_indice_de_progreso_social_ips_indi_afbfebc59b7f"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_indice_de_progreso_social_ips_indi_afbfebc59b7f/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 8252383
      sha256: "82202f87905d2ea018c9ba96671a553ed4c7accdb90fd30e52d48961f57f8276"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_indice_de_progreso_social_ips_indi_afbfebc59b7f/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 27726550
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_indice_de_progreso_social_ips_indi_afbfebc59b7f/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1964028
      sha256: "944a3471a192ab4314d45af46a0d7081a745d16a183a8c652a7051fb384c5fd8"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_indice_de_progreso_social_ips_indicador_de_liber_j8ubb/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_indice_de_progreso_social_ips_indicador_de_liber_j8ubb/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_indice_de_progreso_social_ips_indicador_de_liber_j8ubb/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644931, -22.898048, -57.454434, -9.669633]
---

# Índice de Progreso Social (IPS) - Indicador de Libertad Personal y de Elección

El mapa muestra el componente Libertad Personal y de Elección del Índice de Progreso Social (IPS) a nivel municipal en Bolivia, perteneciente a la dimensión Oportunidades. Este componente evalúa las condiciones que permiten a las personas ejercer libremente sus decisiones de vida mediante indicadores relacionados con empleo vulnerable, libertad individual, matrimonio temprano, embarazo adolescente, planificación familiar y violencia familiar.

## Ficha técnica

- **Capa original:** `infospie:layer_indice_de_progreso_social_ips__indicador_de_liber_j8ubb`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_indice_de_progreso_social_ips_indi_afbfebc59b7f`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_indice_de_progreso_social_ips_indi_afbfebc59b7f)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 350
- **Extensión WGS84:** `[-69.644931, -22.898048, -57.454434, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_indice_de_progreso_social_ips_indicador_de_liber_j8ubb/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_indice_de_progreso_social_ips_indi_afbfebc59b7f) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_indice_de_progreso_social_ips_indi_afbfebc59b7f`).
[^metadata]: Metadatos de infospie:layer_indice_de_progreso_social_ips__indicador_de_liber_j8ubb en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_indice_de_progreso_social_ips_indicador_de_liber_j8ubb/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_indice_de_progreso_social_ips_indicador_de_liber_j8ubb/datapackage.json`).
