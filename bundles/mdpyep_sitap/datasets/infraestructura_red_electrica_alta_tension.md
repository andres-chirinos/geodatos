---
type: "Dataset"
title: "Red_Electrica_Alta_Tension"
description: "Capa vectorial infraestructura:Red_Electrica_Alta_Tension de Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mdpyep_sitap_infraestructura_red_electrica_alta_tension"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mdpyep_sitap_infraestructura_red_electrica_alta_tension)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/infraestructura_red_electrica_alta_tension/metadata.json"
    title: "Metadatos de infraestructura:Red_Electrica_Alta_Tension en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/infraestructura_red_electrica_alta_tension/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-23T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Red_Electrica_Alta_Tension"
    alt_label:
      - "infraestructura:Red_Electrica_Alta_Tension"
      - "geodatosbolivia_mdpyep_sitap_infraestructura_red_electrica_alta_tension"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_infraestructura_red_electrica_alta_tension/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 201459
      sha256: "2c3a199fa106a06cb7e0d4641033972b6afafacfe7f1981894956266c97933cd"
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_infraestructura_red_electrica_alta_tension/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 544563
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_infraestructura_red_electrica_alta_tension/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 90832
      sha256: "c942afc23cef3bae0f9ac8f7f926d517448987256b4a35761db25a1b6ba2687b"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/infraestructura_red_electrica_alta_tension/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/infraestructura_red_electrica_alta_tension/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/infraestructura_red_electrica_alta_tension/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.041588, -22.067461, -62.715684, -14.340621]
---

# Red_Electrica_Alta_Tension

Capa vectorial infraestructura:Red_Electrica_Alta_Tension de Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infraestructura:Red_Electrica_Alta_Tension`[^metadata]
- **Fuente:** [Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural](../services/mdpyep_sitap.md)
- **Ítem Archive.org:** [`geodatosbolivia_mdpyep_sitap_infraestructura_red_electrica_alta_tension`](https://archive.org/details/geodatosbolivia_mdpyep_sitap_infraestructura_red_electrica_alta_tension)[^archive]
- **Fecha de archivado:** `2026-04-23`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 343
- **Extensión WGS84:** `[-69.041588, -22.067461, -62.715684, -14.340621]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/infraestructura_red_electrica_alta_tension/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mdpyep_sitap_infraestructura_red_electrica_alta_tension) (`https://archive.org/details/geodatosbolivia_mdpyep_sitap_infraestructura_red_electrica_alta_tension`).
[^metadata]: Metadatos de infraestructura:Red_Electrica_Alta_Tension en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/infraestructura_red_electrica_alta_tension/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/infraestructura_red_electrica_alta_tension/datapackage.json`).
