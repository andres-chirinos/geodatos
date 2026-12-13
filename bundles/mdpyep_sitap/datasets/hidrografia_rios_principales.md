---
type: "Dataset"
title: "Rios_Principales"
description: "Capa vectorial hidrografia:Rios_Principales de Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mdpyep_sitap_hidrografia_rios_principales"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mdpyep_sitap_hidrografia_rios_principales)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/hidrografia_rios_principales/metadata.json"
    title: "Metadatos de hidrografia:Rios_Principales en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/hidrografia_rios_principales/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-22T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Rios_Principales"
    alt_label:
      - "hidrografia:Rios_Principales"
      - "geodatosbolivia_mdpyep_sitap_hidrografia_rios_principales"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_hidrografia_rios_principales/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1135689
      sha256: "a337fdb4174d76736b899f0ea6b20045bb1eb1796e0d390c9fb34e46617dc723"
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_hidrografia_rios_principales/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2357855
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_hidrografia_rios_principales/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 200025
      sha256: "df4b10b43af72b0c8afa5649b73c1607bf21c5ade8a553681d2c57083222ab79"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/hidrografia_rios_principales/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/hidrografia_rios_principales/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/hidrografia_rios_principales/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.609703, -22.869338, -57.674864, -9.658262]
---

# Rios_Principales

Capa vectorial hidrografia:Rios_Principales de Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural archivada en Archive.org.

## Ficha técnica

- **Capa original:** `hidrografia:Rios_Principales`[^metadata]
- **Fuente:** [Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural](../services/mdpyep_sitap.md)
- **Ítem Archive.org:** [`geodatosbolivia_mdpyep_sitap_hidrografia_rios_principales`](https://archive.org/details/geodatosbolivia_mdpyep_sitap_hidrografia_rios_principales)[^archive]
- **Fecha de archivado:** `2026-04-22`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 183
- **Extensión WGS84:** `[-69.609703, -22.869338, -57.674864, -9.658262]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/hidrografia_rios_principales/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mdpyep_sitap_hidrografia_rios_principales) (`https://archive.org/details/geodatosbolivia_mdpyep_sitap_hidrografia_rios_principales`).
[^metadata]: Metadatos de hidrografia:Rios_Principales en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/hidrografia_rios_principales/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/hidrografia_rios_principales/datapackage.json`).
