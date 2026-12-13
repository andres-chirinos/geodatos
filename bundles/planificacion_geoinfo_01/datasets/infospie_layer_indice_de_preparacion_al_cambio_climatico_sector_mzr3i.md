---
type: "Dataset"
title: "Índice de Preparación al Cambio Climático - Sector Social"
description: "El mapa muestra el índice de preparación al cambio climático del sector social a nivel municipal en Bolivia, elaborado por la APMT, clasificando a los municipios según sus condiciones sociales y capacidades de adaptación frente al cambio climático, considerando factores relacionados con educación,…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_indice_de_preparacion_al_cambio_cl_722a95896c6f"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_indice_de_preparacion_al_cambio_cl_722a95896c6f)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_indice_de_preparacion_al_cambio_climatico_sector_mzr3i/metadata.json"
    title: "Metadatos de infospie:layer_indice_de_preparacion_al_cambio_climatico__sector_mzr3i en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_indice_de_preparacion_al_cambio_climatico_sector_mzr3i/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Índice de Preparación al Cambio Climático - Sector Social"
    alt_label:
      - "infospie:layer_indice_de_preparacion_al_cambio_climatico__sector_mzr3i"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_indice_de_preparacion_al_cambio_cl_722a95896c6f"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_indice_de_preparacion_al_cambio_cl_722a95896c6f/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6794669
      sha256: "faa2a6ae7143bdc464a9fb53d6da19336b4346b2c725c861d85a3e91c7e7a7d9"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_indice_de_preparacion_al_cambio_cl_722a95896c6f/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 21988945
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_indice_de_preparacion_al_cambio_cl_722a95896c6f/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1308019
      sha256: "fa1ad6c42a899cdfeac31c7bfb4ae9efded1cd8722e270032c323c7bb472f455"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_indice_de_preparacion_al_cambio_climatico_sector_mzr3i/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_indice_de_preparacion_al_cambio_climatico_sector_mzr3i/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_indice_de_preparacion_al_cambio_climatico_sector_mzr3i/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644931, -22.898048, -57.454434, -9.669633]
---

# Índice de Preparación al Cambio Climático - Sector Social

El mapa muestra el índice de preparación al cambio climático del sector social a nivel municipal en Bolivia, elaborado por la APMT, clasificando a los municipios según sus condiciones sociales y capacidades de adaptación frente al cambio climático, considerando factores relacionados con educación, registro civil y cobertura de servicios de comunicación.

## Ficha técnica

- **Capa original:** `infospie:layer_indice_de_preparacion_al_cambio_climatico__sector_mzr3i`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_indice_de_preparacion_al_cambio_cl_722a95896c6f`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_indice_de_preparacion_al_cambio_cl_722a95896c6f)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 341
- **Extensión WGS84:** `[-69.644931, -22.898048, -57.454434, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_indice_de_preparacion_al_cambio_climatico_sector_mzr3i/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_indice_de_preparacion_al_cambio_cl_722a95896c6f) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_indice_de_preparacion_al_cambio_cl_722a95896c6f`).
[^metadata]: Metadatos de infospie:layer_indice_de_preparacion_al_cambio_climatico__sector_mzr3i en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_indice_de_preparacion_al_cambio_climatico_sector_mzr3i/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_indice_de_preparacion_al_cambio_climatico_sector_mzr3i/datapackage.json`).
