---
type: "Dataset"
title: "Amenaza de Presencia de Helada por Días"
description: "El mapa presenta el nivel de amenaza de presencia de helada clasificadas en días con un máximo de 240 días en el territorio nacional."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_amenaza_de_presencia_de_helada_por_dias_bhuz"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_amenaza_de_presencia_de_helada_por_dias_bhuz)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_amenaza_de_presencia_de_helada_por_dias_bhuz/metadata.json"
    title: "Metadatos de infospie:layer_amenaza_de_presencia_de_helada_por_dias_bhuz en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_amenaza_de_presencia_de_helada_por_dias_bhuz/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Amenaza de Presencia de Helada por Días"
    alt_label:
      - "infospie:layer_amenaza_de_presencia_de_helada_por_dias_bhuz"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_amenaza_de_presencia_de_helada_por_dias_bhuz"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_amenaza_de_presencia_de_helada_por_dias_bhuz/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 7755407
      sha256: "0c7f5dbae298dd9a166c2c8eb6548045bb04f9d1afa513367fe9814cf1803d17"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_amenaza_de_presencia_de_helada_por_dias_bhuz/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 26230496
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_amenaza_de_presencia_de_helada_por_dias_bhuz/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 2048015
      sha256: "cd83ce2c48186d1d6821755f0c42514d38cfb3f25a48959340af432722449e18"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_amenaza_de_presencia_de_helada_por_dias_bhuz/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_amenaza_de_presencia_de_helada_por_dias_bhuz/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_amenaza_de_presencia_de_helada_por_dias_bhuz/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644931, -22.898048, -57.454434, -9.669633]
---

# Amenaza de Presencia de Helada por Días

El mapa presenta el nivel de amenaza de presencia de helada clasificadas en días con un máximo de 240 días en el territorio nacional.

## Ficha técnica

- **Capa original:** `infospie:layer_amenaza_de_presencia_de_helada_por_dias_bhuz`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_amenaza_de_presencia_de_helada_por_dias_bhuz`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_amenaza_de_presencia_de_helada_por_dias_bhuz)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 933
- **Extensión WGS84:** `[-69.644931, -22.898048, -57.454434, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_amenaza_de_presencia_de_helada_por_dias_bhuz/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_amenaza_de_presencia_de_helada_por_dias_bhuz) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_amenaza_de_presencia_de_helada_por_dias_bhuz`).
[^metadata]: Metadatos de infospie:layer_amenaza_de_presencia_de_helada_por_dias_bhuz en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_amenaza_de_presencia_de_helada_por_dias_bhuz/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_amenaza_de_presencia_de_helada_por_dias_bhuz/datapackage.json`).
