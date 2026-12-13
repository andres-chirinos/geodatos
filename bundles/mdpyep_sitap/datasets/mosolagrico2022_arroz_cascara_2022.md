---
type: "Dataset"
title: "arroz_cascara_2022"
description: "Capa vectorial mosolAgrico2022:arroz_cascara_2022 de Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mdpyep_sitap_mosolagrico2022_arroz_cascara_2022"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mdpyep_sitap_mosolagrico2022_arroz_cascara_2022)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/mosolagrico2022_arroz_cascara_2022/metadata.json"
    title: "Metadatos de mosolAgrico2022:arroz_cascara_2022 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/mosolagrico2022_arroz_cascara_2022/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "arroz_cascara_2022"
    alt_label:
      - "mosolAgrico2022:arroz_cascara_2022"
      - "geodatosbolivia_mdpyep_sitap_mosolagrico2022_arroz_cascara_2022"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_mosolagrico2022_arroz_cascara_2022/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 203380
      sha256: "877cf772688f1ca316ac843fd7051fe06bfa35502b00ecef34058212d073adc7"
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_mosolagrico2022_arroz_cascara_2022/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1216985
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_mosolagrico2022_arroz_cascara_2022/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 182565
      sha256: "45e6df8cab1f13d21e27c3f43a6fd9cc8dae68ed16a556419603829fa8ded1a8"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/mosolagrico2022_arroz_cascara_2022/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/mosolagrico2022_arroz_cascara_2022/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/mosolagrico2022_arroz_cascara_2022/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.5525, -22.772458, -57.701503, -10.058394]
---

# arroz_cascara_2022

Capa vectorial mosolAgrico2022:arroz_cascara_2022 de Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural archivada en Archive.org.

## Ficha técnica

- **Capa original:** `mosolAgrico2022:arroz_cascara_2022`[^metadata]
- **Fuente:** [Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural](../services/mdpyep_sitap.md)
- **Ítem Archive.org:** [`geodatosbolivia_mdpyep_sitap_mosolagrico2022_arroz_cascara_2022`](https://archive.org/details/geodatosbolivia_mdpyep_sitap_mosolagrico2022_arroz_cascara_2022)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 2831
- **Extensión WGS84:** `[-69.5525, -22.772458, -57.701503, -10.058394]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/mosolagrico2022_arroz_cascara_2022/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mdpyep_sitap_mosolagrico2022_arroz_cascara_2022) (`https://archive.org/details/geodatosbolivia_mdpyep_sitap_mosolagrico2022_arroz_cascara_2022`).
[^metadata]: Metadatos de mosolAgrico2022:arroz_cascara_2022 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/mosolagrico2022_arroz_cascara_2022/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/mosolagrico2022_arroz_cascara_2022/datapackage.json`).
