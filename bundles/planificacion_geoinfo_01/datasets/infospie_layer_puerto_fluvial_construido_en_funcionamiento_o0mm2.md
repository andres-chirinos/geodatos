---
type: "Dataset"
title: "Puerto Fluvial Construido en Funcionamiento"
description: "El mapa muestra el mejoramiento del Eje Ichilo - Mamoré, la construcción y supervisión de obras complementarias (Protección Y Mejoramiento Portuario) en Puerto Villarroel."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_puerto_fluvial_construido_en_funci_52d7b1a58682"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_puerto_fluvial_construido_en_funci_52d7b1a58682)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_puerto_fluvial_construido_en_funcionamiento_o0mm2/metadata.json"
    title: "Metadatos de infospie:layer_puerto_fluvial_construido_en_funcionamiento_o0mm2 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_puerto_fluvial_construido_en_funcionamiento_o0mm2/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Puerto Fluvial Construido en Funcionamiento"
    alt_label:
      - "infospie:layer_puerto_fluvial_construido_en_funcionamiento_o0mm2"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_puerto_fluvial_construido_en_funci_52d7b1a58682"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_puerto_fluvial_construido_en_funci_52d7b1a58682/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5641
      sha256: "d022d00992e441776068a576d336cb93a785f809d29464e304900471d7cfb9e9"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_puerto_fluvial_construido_en_funci_52d7b1a58682/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1180
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_puerto_fluvial_construido_en_funci_52d7b1a58682/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 16685
      sha256: "d88f3e6cfb76c32a98f618f6987c4f17dd008e8e72198546ea0c8131f6ce95c5"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_puerto_fluvial_construido_en_funcionamiento_o0mm2/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_puerto_fluvial_construido_en_funcionamiento_o0mm2/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_puerto_fluvial_construido_en_funcionamiento_o0mm2/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.792139, -16.83712, -64.792139, -16.83712]
---

# Puerto Fluvial Construido en Funcionamiento

El mapa muestra el mejoramiento del Eje Ichilo - Mamoré, la construcción y supervisión de obras complementarias (Protección Y Mejoramiento Portuario) en Puerto Villarroel.

## Ficha técnica

- **Capa original:** `infospie:layer_puerto_fluvial_construido_en_funcionamiento_o0mm2`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_puerto_fluvial_construido_en_funci_52d7b1a58682`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_puerto_fluvial_construido_en_funci_52d7b1a58682)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-64.792139, -16.83712, -64.792139, -16.83712]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_puerto_fluvial_construido_en_funcionamiento_o0mm2/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_puerto_fluvial_construido_en_funci_52d7b1a58682) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_puerto_fluvial_construido_en_funci_52d7b1a58682`).
[^metadata]: Metadatos de infospie:layer_puerto_fluvial_construido_en_funcionamiento_o0mm2 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_puerto_fluvial_construido_en_funcionamiento_o0mm2/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_puerto_fluvial_construido_en_funcionamiento_o0mm2/datapackage.json`).
