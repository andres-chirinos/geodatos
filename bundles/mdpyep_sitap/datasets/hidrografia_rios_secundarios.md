---
type: "Dataset"
title: "Rios_Secundarios"
description: "Capa vectorial hidrografia:Rios_Secundarios de Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mdpyep_sitap_hidrografia_rios_secundarios"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mdpyep_sitap_hidrografia_rios_secundarios)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/hidrografia_rios_secundarios/metadata.json"
    title: "Metadatos de hidrografia:Rios_Secundarios en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/hidrografia_rios_secundarios/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-22T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Rios_Secundarios"
    alt_label:
      - "hidrografia:Rios_Secundarios"
      - "geodatosbolivia_mdpyep_sitap_hidrografia_rios_secundarios"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_hidrografia_rios_secundarios/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6617769
      sha256: "f54e07067d29c6031f5daf539dd1f4fdcc4ad20e0a955c29bd068bd02270d6c2"
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_hidrografia_rios_secundarios/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 19565484
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_hidrografia_rios_secundarios/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 2508465
      sha256: "a3a3aa225d767c4fddf69ff539a37189d5a8f614fb46d755a9eb7fb4db136720"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/hidrografia_rios_secundarios/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/hidrografia_rios_secundarios/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/hidrografia_rios_secundarios/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.647774, -22.897724, -57.451562, -9.767252]
---

# Rios_Secundarios

Capa vectorial hidrografia:Rios_Secundarios de Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural archivada en Archive.org.

## Ficha técnica

- **Capa original:** `hidrografia:Rios_Secundarios`[^metadata]
- **Fuente:** [Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural](../services/mdpyep_sitap.md)
- **Ítem Archive.org:** [`geodatosbolivia_mdpyep_sitap_hidrografia_rios_secundarios`](https://archive.org/details/geodatosbolivia_mdpyep_sitap_hidrografia_rios_secundarios)[^archive]
- **Fecha de archivado:** `2026-04-22`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 22294
- **Extensión WGS84:** `[-69.647774, -22.897724, -57.451562, -9.767252]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/hidrografia_rios_secundarios/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mdpyep_sitap_hidrografia_rios_secundarios) (`https://archive.org/details/geodatosbolivia_mdpyep_sitap_hidrografia_rios_secundarios`).
[^metadata]: Metadatos de hidrografia:Rios_Secundarios en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/hidrografia_rios_secundarios/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/hidrografia_rios_secundarios/datapackage.json`).
