---
type: "Dataset"
title: "Ciruelo"
description: "Capa vectorial geoData_agricola2022:ciruelo de Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mdpyep_sitap_geodata_agricola2022_ciruelo"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mdpyep_sitap_geodata_agricola2022_ciruelo)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/geodata_agricola2022_ciruelo/metadata.json"
    title: "Metadatos de geoData_agricola2022:ciruelo en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/geodata_agricola2022_ciruelo/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Ciruelo"
    alt_label:
      - "geoData_agricola2022:ciruelo"
      - "geodatosbolivia_mdpyep_sitap_geodata_agricola2022_ciruelo"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_geodata_agricola2022_ciruelo/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 16157
      sha256: "b718b5d2c55526ed61a076bf8651a4b4e28477212285418297420919be711699"
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_geodata_agricola2022_ciruelo/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 63236
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_geodata_agricola2022_ciruelo/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 32038
      sha256: "a957a992a33f66647b50fcf3ddd7ff801a0f672d02c50619b8b5d784f7d8453b"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/geodata_agricola2022_ciruelo/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/geodata_agricola2022_ciruelo/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/geodata_agricola2022_ciruelo/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.978953, -22.179079, -59.289463, -15.479289]
---

# Ciruelo

Capa vectorial geoData_agricola2022:ciruelo de Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geoData_agricola2022:ciruelo`[^metadata]
- **Fuente:** [Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural](../services/mdpyep_sitap.md)
- **Ítem Archive.org:** [`geodatosbolivia_mdpyep_sitap_geodata_agricola2022_ciruelo`](https://archive.org/details/geodatosbolivia_mdpyep_sitap_geodata_agricola2022_ciruelo)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 142
- **Extensión WGS84:** `[-68.978953, -22.179079, -59.289463, -15.479289]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/geodata_agricola2022_ciruelo/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mdpyep_sitap_geodata_agricola2022_ciruelo) (`https://archive.org/details/geodatosbolivia_mdpyep_sitap_geodata_agricola2022_ciruelo`).
[^metadata]: Metadatos de geoData_agricola2022:ciruelo en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/geodata_agricola2022_ciruelo/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/geodata_agricola2022_ciruelo/datapackage.json`).
