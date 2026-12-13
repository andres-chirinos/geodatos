---
type: "Dataset"
title: "Estimulantes2022"
description: "Capa vectorial geoData_agricola2022:estimulantes2022 de Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mdpyep_sitap_geodata_agricola2022_estimulantes2022"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mdpyep_sitap_geodata_agricola2022_estimulantes2022)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/geodata_agricola2022_estimulantes2022/metadata.json"
    title: "Metadatos de geoData_agricola2022:estimulantes2022 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/geodata_agricola2022_estimulantes2022/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Estimulantes2022"
    alt_label:
      - "geoData_agricola2022:estimulantes2022"
      - "geodatosbolivia_mdpyep_sitap_geodata_agricola2022_estimulantes2022"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_geodata_agricola2022_estimulantes2022/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 142839
      sha256: "4f4b3e87c038f3ea28d87c1826b6e36745b14180bc3a5357b89a7726a91dad4a"
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_geodata_agricola2022_estimulantes2022/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1217823
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_geodata_agricola2022_estimulantes2022/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 138557
      sha256: "ba90d4c1df0d3d977d1dc9f8d8fe24dba36fcb12ac361fc90678463accbbae8b"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/geodata_agricola2022_estimulantes2022/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/geodata_agricola2022_estimulantes2022/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/geodata_agricola2022_estimulantes2022/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.128764, -22.686464, -59.595412, -10.25379]
---

# Estimulantes2022

Capa vectorial geoData_agricola2022:estimulantes2022 de Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geoData_agricola2022:estimulantes2022`[^metadata]
- **Fuente:** [Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural](../services/mdpyep_sitap.md)
- **Ítem Archive.org:** [`geodatosbolivia_mdpyep_sitap_geodata_agricola2022_estimulantes2022`](https://archive.org/details/geodatosbolivia_mdpyep_sitap_geodata_agricola2022_estimulantes2022)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1917
- **Extensión WGS84:** `[-69.128764, -22.686464, -59.595412, -10.25379]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/geodata_agricola2022_estimulantes2022/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mdpyep_sitap_geodata_agricola2022_estimulantes2022) (`https://archive.org/details/geodatosbolivia_mdpyep_sitap_geodata_agricola2022_estimulantes2022`).
[^metadata]: Metadatos de geoData_agricola2022:estimulantes2022 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/geodata_agricola2022_estimulantes2022/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/geodata_agricola2022_estimulantes2022/datapackage.json`).
