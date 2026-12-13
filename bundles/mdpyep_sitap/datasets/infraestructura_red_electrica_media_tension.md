---
type: "Dataset"
title: "Red_Electrica_Media_Tension"
description: "Capa vectorial infraestructura:Red_Electrica_Media_Tension de Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "mdpyep_sitap"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_mdpyep_sitap_infraestructura_red_electrica_media_tension"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mdpyep_sitap_infraestructura_red_electrica_media_tension)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/infraestructura_red_electrica_media_tension/metadata.json"
    title: "Metadatos de infraestructura:Red_Electrica_Media_Tension en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/infraestructura_red_electrica_media_tension/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-23T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Red_Electrica_Media_Tension"
    alt_label:
      - "infraestructura:Red_Electrica_Media_Tension"
      - "geodatosbolivia_mdpyep_sitap_infraestructura_red_electrica_media_tension"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_infraestructura_red_electrica_media_tension/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 12975944
      sha256: "352ab49ef5487dd460852fa57083794be1c5275fb934cfaaf63252fbacc7d709"
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_infraestructura_red_electrica_media_tension/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 130099181
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_infraestructura_red_electrica_media_tension/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 3973802
      sha256: "674e2db864f0a6f7860cd8d187d1577bd2d34fecd95c6713f695065f258603b7"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/mdpyep_sitap.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/infraestructura_red_electrica_media_tension/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/infraestructura_red_electrica_media_tension/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/infraestructura_red_electrica_media_tension/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.535837, -22.865613, -57.700456, -10.924776]
---

# Red_Electrica_Media_Tension

Capa vectorial infraestructura:Red_Electrica_Media_Tension de Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infraestructura:Red_Electrica_Media_Tension`[^metadata]
- **Fuente:** [Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural](../services/mdpyep_sitap.md)
- **Ítem Archive.org:** [`geodatosbolivia_mdpyep_sitap_infraestructura_red_electrica_media_tension`](https://archive.org/details/geodatosbolivia_mdpyep_sitap_infraestructura_red_electrica_media_tension)[^archive]
- **Fecha de archivado:** `2026-04-23`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 273611
- **Extensión WGS84:** `[-69.535837, -22.865613, -57.700456, -10.924776]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/infraestructura_red_electrica_media_tension/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mdpyep_sitap_infraestructura_red_electrica_media_tension) (`https://archive.org/details/geodatosbolivia_mdpyep_sitap_infraestructura_red_electrica_media_tension`).
[^metadata]: Metadatos de infraestructura:Red_Electrica_Media_Tension en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/infraestructura_red_electrica_media_tension/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/infraestructura_red_electrica_media_tension/datapackage.json`).
