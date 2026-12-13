---
type: "Dataset"
title: "Ríos en la Cuenca Alta Río La Paz (Plan Director de la Cuenca Alta del Río La Paz)"
description: "El mapa representa los ríos en la Cuenca Alta Rio La Paz, generado en el marco del Plan Director de la Cuenca Alta del rio La Paz (PDC)."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_rios_en_la_cuenca_alta_rio_la_paz_80abb3c6a91b"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_rios_en_la_cuenca_alta_rio_la_paz_80abb3c6a91b)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_rios_en_la_cuenca_alta_rio_la_paz_plan_director_d_dwjx4/metadata.json"
    title: "Metadatos de infospie:layer_rios_en_la_cuenca_alta_rio_la_paz_plan_director_d_dwjx4 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_rios_en_la_cuenca_alta_rio_la_paz_plan_director_d_dwjx4/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Ríos en la Cuenca Alta Río La Paz (Plan Director de la Cuenca Alta del Río La Paz)"
    alt_label:
      - "infospie:layer_rios_en_la_cuenca_alta_rio_la_paz_plan_director_d_dwjx4"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_rios_en_la_cuenca_alta_rio_la_paz_80abb3c6a91b"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_rios_en_la_cuenca_alta_rio_la_paz_80abb3c6a91b/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 22819
      sha256: "8e5d92987462d4c0f5f16d2943802f26dbc4d078d6f94dc338ef63411488d67a"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_rios_en_la_cuenca_alta_rio_la_paz_80abb3c6a91b/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 187080
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_rios_en_la_cuenca_alta_rio_la_paz_80abb3c6a91b/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 47722
      sha256: "a3b8e4da1a085b3fb7af92f67f1312a3bd1467a416c3259ca7c058ece6e99bbc"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_rios_en_la_cuenca_alta_rio_la_paz_plan_director_d_dwjx4/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_rios_en_la_cuenca_alta_rio_la_paz_plan_director_d_dwjx4/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_rios_en_la_cuenca_alta_rio_la_paz_plan_director_d_dwjx4/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.30625, -16.82375, -67.62625, -16.30125]
---

# Ríos en la Cuenca Alta Río La Paz (Plan Director de la Cuenca Alta del Río La Paz)

El mapa representa los ríos en la Cuenca Alta Rio La Paz, generado en el marco del Plan Director de la Cuenca Alta del rio La Paz (PDC).

## Ficha técnica

- **Capa original:** `infospie:layer_rios_en_la_cuenca_alta_rio_la_paz_plan_director_d_dwjx4`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_rios_en_la_cuenca_alta_rio_la_paz_80abb3c6a91b`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_rios_en_la_cuenca_alta_rio_la_paz_80abb3c6a91b)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 71
- **Extensión WGS84:** `[-68.30625, -16.82375, -67.62625, -16.30125]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_rios_en_la_cuenca_alta_rio_la_paz_plan_director_d_dwjx4/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_rios_en_la_cuenca_alta_rio_la_paz_80abb3c6a91b) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_rios_en_la_cuenca_alta_rio_la_paz_80abb3c6a91b`).
[^metadata]: Metadatos de infospie:layer_rios_en_la_cuenca_alta_rio_la_paz_plan_director_d_dwjx4 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_rios_en_la_cuenca_alta_rio_la_paz_plan_director_d_dwjx4/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_rios_en_la_cuenca_alta_rio_la_paz_plan_director_d_dwjx4/datapackage.json`).
