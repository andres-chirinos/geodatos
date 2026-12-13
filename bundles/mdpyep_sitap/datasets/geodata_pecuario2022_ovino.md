---
type: "Dataset"
title: "ovino"
description: "Capa vectorial geoData_pecuario2022:ovino de Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mdpyep_sitap_geodata_pecuario2022_ovino"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mdpyep_sitap_geodata_pecuario2022_ovino)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/geodata_pecuario2022_ovino/metadata.json"
    title: "Metadatos de geoData_pecuario2022:ovino en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/geodata_pecuario2022_ovino/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "ovino"
    alt_label:
      - "geoData_pecuario2022:ovino"
      - "geodatosbolivia_mdpyep_sitap_geodata_pecuario2022_ovino"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_geodata_pecuario2022_ovino/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 656511
      sha256: "e615aeb6f6e646aafbaaf13b81dba86a41e77a33877abceee6659a1d16bd662d"
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_geodata_pecuario2022_ovino/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 4465811
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_geodata_pecuario2022_ovino/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 309326
      sha256: "9a36d1e82a3dafbe039f5c3be1874dda55ac52ecd47007e75d790057eb86a9af"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/geodata_pecuario2022_ovino/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/geodata_pecuario2022_ovino/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/geodata_pecuario2022_ovino/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.555676, -22.851619, -57.816683, -10.25379]
---

# ovino

Capa vectorial geoData_pecuario2022:ovino de Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geoData_pecuario2022:ovino`[^metadata]
- **Fuente:** [Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural](../services/mdpyep_sitap.md)
- **Ítem Archive.org:** [`geodatosbolivia_mdpyep_sitap_geodata_pecuario2022_ovino`](https://archive.org/details/geodatosbolivia_mdpyep_sitap_geodata_pecuario2022_ovino)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 11576
- **Extensión WGS84:** `[-69.555676, -22.851619, -57.816683, -10.25379]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/geodata_pecuario2022_ovino/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mdpyep_sitap_geodata_pecuario2022_ovino) (`https://archive.org/details/geodatosbolivia_mdpyep_sitap_geodata_pecuario2022_ovino`).
[^metadata]: Metadatos de geoData_pecuario2022:ovino en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/geodata_pecuario2022_ovino/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/geodata_pecuario2022_ovino/datapackage.json`).
