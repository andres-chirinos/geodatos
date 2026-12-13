---
type: "Dataset"
title: "Estaciones de Servicio de YPFB según Tipo de Combustible"
description: "El mapa presenta la ubicación de estaciones de servicio de YPFB, clasificadas según el tipo de combustible ofertado (diésel, gasolina y sus variantes). Incluye información sobre la localización geográfica y combinaciones de productos disponibles, facilitando el análisis territorial del abastecimien…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_etw3tw_u8zvf"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_etw3tw_u8zvf)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_etw3tw_u8zvf/metadata.json"
    title: "Metadatos de infospie:layer_etw3tw_u8zvf en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_etw3tw_u8zvf/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Estaciones de Servicio de YPFB según Tipo de Combustible"
    alt_label:
      - "infospie:layer_etw3tw_u8zvf"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_etw3tw_u8zvf"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_etw3tw_u8zvf/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 9607
      sha256: "628fe8429621aba91f48d0094a72cbf6bb43c5ab9022cbbee9bd277e92407c06"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_etw3tw_u8zvf/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 26578
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_etw3tw_u8zvf/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 22852
      sha256: "b5e20f5ffb9a84993787741d75700c383cea368f573ee843d18fa150754b8083"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_etw3tw_u8zvf/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_etw3tw_u8zvf/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_etw3tw_u8zvf/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.08117, -22.726448, -57.714689, -10.814893]
---

# Estaciones de Servicio de YPFB según Tipo de Combustible

El mapa presenta la ubicación de estaciones de servicio de YPFB, clasificadas según el tipo de combustible ofertado (diésel, gasolina y sus variantes). Incluye información sobre la localización geográfica y combinaciones de productos disponibles, facilitando el análisis territorial del abastecimiento de combustibles.

## Ficha técnica

- **Capa original:** `infospie:layer_etw3tw_u8zvf`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_etw3tw_u8zvf`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_etw3tw_u8zvf)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 72
- **Extensión WGS84:** `[-69.08117, -22.726448, -57.714689, -10.814893]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_etw3tw_u8zvf/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_etw3tw_u8zvf) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_etw3tw_u8zvf`).
[^metadata]: Metadatos de infospie:layer_etw3tw_u8zvf en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_etw3tw_u8zvf/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_etw3tw_u8zvf/datapackage.json`).
