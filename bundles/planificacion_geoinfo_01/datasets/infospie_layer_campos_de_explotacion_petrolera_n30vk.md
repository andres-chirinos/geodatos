---
type: "Dataset"
title: "Campos de explotación petrolera"
description: "El mapa presenta una representación geográfica de las áreas donde se lleva a cabo la extracción de petróleo a gran escala."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_campos_de_explotacion_petrolera_n30vk"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_campos_de_explotacion_petrolera_n30vk)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_campos_de_explotacion_petrolera_n30vk/metadata.json"
    title: "Metadatos de infospie:layer_campos_de_explotacion_petrolera_n30vk en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_campos_de_explotacion_petrolera_n30vk/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Campos de explotación petrolera"
    alt_label:
      - "infospie:layer_campos_de_explotacion_petrolera_n30vk"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_campos_de_explotacion_petrolera_n30vk"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_campos_de_explotacion_petrolera_n30vk/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 53652
      sha256: "2a5b74088bd19bd9d5cb49869a76be298cb2bb0604a0cc02a982d983d7323b2d"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_campos_de_explotacion_petrolera_n30vk/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 194637
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_campos_de_explotacion_petrolera_n30vk/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 42204
      sha256: "c8331581249debb49e396d6175e15d578023fc5585dd0b6f7a1af6a3f38c591a"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_campos_de_explotacion_petrolera_n30vk/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_campos_de_explotacion_petrolera_n30vk/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_campos_de_explotacion_petrolera_n30vk/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.998317, -22.727745, -62.812228, -16.847123]
---

# Campos de explotación petrolera

El mapa presenta una representación geográfica de las áreas donde se lleva a cabo la extracción de petróleo a gran escala.

## Ficha técnica

- **Capa original:** `infospie:layer_campos_de_explotacion_petrolera_n30vk`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_campos_de_explotacion_petrolera_n30vk`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_campos_de_explotacion_petrolera_n30vk)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 106
- **Extensión WGS84:** `[-64.998317, -22.727745, -62.812228, -16.847123]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_campos_de_explotacion_petrolera_n30vk/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_campos_de_explotacion_petrolera_n30vk) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_campos_de_explotacion_petrolera_n30vk`).
[^metadata]: Metadatos de infospie:layer_campos_de_explotacion_petrolera_n30vk en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_campos_de_explotacion_petrolera_n30vk/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_campos_de_explotacion_petrolera_n30vk/datapackage.json`).
