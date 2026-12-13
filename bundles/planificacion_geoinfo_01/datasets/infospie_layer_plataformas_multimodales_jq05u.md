---
type: "Dataset"
title: "layer_plataformas_multimodales_jq05u"
description: "Capa vectorial infospie:layer_plataformas_multimodales_jq05u de Sistema GeoInfo del Ministerio de Planificación archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_plataformas_multimodales_jq05u"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_plataformas_multimodales_jq05u)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_plataformas_multimodales_jq05u/metadata.json"
    title: "Metadatos de infospie:layer_plataformas_multimodales_jq05u en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_plataformas_multimodales_jq05u/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_plataformas_multimodales_jq05u"
    alt_label:
      - "infospie:layer_plataformas_multimodales_jq05u"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_plataformas_multimodales_jq05u"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_plataformas_multimodales_jq05u/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4098
      sha256: "dd287b916acf219e6ab823ad979eeb0a6050e5e90c7c0a5dcef58a0b145399cf"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_plataformas_multimodales_jq05u/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 6401
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_plataformas_multimodales_jq05u/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 22623
      sha256: "e9257a00e14d0bed6511587c4645d1c042d6520aae653d713b0b9c40463091a3"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_plataformas_multimodales_jq05u/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_plataformas_multimodales_jq05u/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_plataformas_multimodales_jq05u/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.085483, -22.732081, -57.718031, -10.826652]
---

# layer_plataformas_multimodales_jq05u

Capa vectorial infospie:layer_plataformas_multimodales_jq05u de Sistema GeoInfo del Ministerio de Planificación archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infospie:layer_plataformas_multimodales_jq05u`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_plataformas_multimodales_jq05u`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_plataformas_multimodales_jq05u)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 20
- **Extensión WGS84:** `[-69.085483, -22.732081, -57.718031, -10.826652]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_plataformas_multimodales_jq05u/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_plataformas_multimodales_jq05u) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_plataformas_multimodales_jq05u`).
[^metadata]: Metadatos de infospie:layer_plataformas_multimodales_jq05u en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_plataformas_multimodales_jq05u/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_plataformas_multimodales_jq05u/datapackage.json`).
