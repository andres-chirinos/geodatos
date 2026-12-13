---
type: "Dataset"
title: "Cultivos de Arroz en Santa Cruz"
description: "El mapa muestra las estimaciones de superficie de cultivos priorizados de arroz a través de un análisis multicriterio, elaborado por el Observatorio Agroambiental y Productivo - OAP"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_cultivos_de_arroz_en_santa_cruz_gfiat"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_cultivos_de_arroz_en_santa_cruz_gfiat)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cultivos_de_arroz_en_santa_cruz_gfiat/metadata.json"
    title: "Metadatos de infospie:layer_cultivos_de_arroz_en_santa_cruz_gfiat en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cultivos_de_arroz_en_santa_cruz_gfiat/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Cultivos de Arroz en Santa Cruz"
    alt_label:
      - "infospie:layer_cultivos_de_arroz_en_santa_cruz_gfiat"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_cultivos_de_arroz_en_santa_cruz_gfiat"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_cultivos_de_arroz_en_santa_cruz_gfiat/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6090321
      sha256: "df587901d269f8919a2d97a74f4cf918bddd6378eeecd4725b5389dfebf3a00c"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_cultivos_de_arroz_en_santa_cruz_gfiat/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 14769108
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_cultivos_de_arroz_en_santa_cruz_gfiat/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 578381
      sha256: "2e99a9c6b8c040351526e58c87e8cd74f8b1f2f36b8035fa939e2839459c4c37"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cultivos_de_arroz_en_santa_cruz_gfiat/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cultivos_de_arroz_en_santa_cruz_gfiat/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cultivos_de_arroz_en_santa_cruz_gfiat/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.380691, -18.345751, -62.39803, -15.078699]
---

# Cultivos de Arroz en Santa Cruz

El mapa muestra las estimaciones de superficie de cultivos priorizados de arroz a través de un análisis multicriterio, elaborado por el Observatorio Agroambiental y Productivo - OAP

## Ficha técnica

- **Capa original:** `infospie:layer_cultivos_de_arroz_en_santa_cruz_gfiat`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_cultivos_de_arroz_en_santa_cruz_gfiat`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_cultivos_de_arroz_en_santa_cruz_gfiat)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 17
- **Extensión WGS84:** `[-64.380691, -18.345751, -62.39803, -15.078699]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cultivos_de_arroz_en_santa_cruz_gfiat/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_cultivos_de_arroz_en_santa_cruz_gfiat) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_cultivos_de_arroz_en_santa_cruz_gfiat`).
[^metadata]: Metadatos de infospie:layer_cultivos_de_arroz_en_santa_cruz_gfiat en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cultivos_de_arroz_en_santa_cruz_gfiat/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cultivos_de_arroz_en_santa_cruz_gfiat/datapackage.json`).
