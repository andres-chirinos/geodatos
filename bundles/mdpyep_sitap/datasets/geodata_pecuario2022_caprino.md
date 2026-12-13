---
type: "Dataset"
title: "caprino"
description: "Capa vectorial geoData_pecuario2022:caprino de Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mdpyep_sitap_geodata_pecuario2022_caprino"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mdpyep_sitap_geodata_pecuario2022_caprino)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/geodata_pecuario2022_caprino/metadata.json"
    title: "Metadatos de geoData_pecuario2022:caprino en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/geodata_pecuario2022_caprino/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "caprino"
    alt_label:
      - "geoData_pecuario2022:caprino"
      - "geodatosbolivia_mdpyep_sitap_geodata_pecuario2022_caprino"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_geodata_pecuario2022_caprino/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 366092
      sha256: "40242a30a674322177ab98515a1147776b33524a47015f45e28f94817322fd78"
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_geodata_pecuario2022_caprino/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2476427
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_geodata_pecuario2022_caprino/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 178580
      sha256: "a7a6127cd1c211f391e322d8dfafb7c2983c3bb96d0c24ce39f753327dc47f1e"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/geodata_pecuario2022_caprino/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/geodata_pecuario2022_caprino/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/geodata_pecuario2022_caprino/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.403648, -22.851619, -57.827834, -10.25379]
---

# caprino

Capa vectorial geoData_pecuario2022:caprino de Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geoData_pecuario2022:caprino`[^metadata]
- **Fuente:** [Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural](../services/mdpyep_sitap.md)
- **Ítem Archive.org:** [`geodatosbolivia_mdpyep_sitap_geodata_pecuario2022_caprino`](https://archive.org/details/geodatosbolivia_mdpyep_sitap_geodata_pecuario2022_caprino)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 6382
- **Extensión WGS84:** `[-69.403648, -22.851619, -57.827834, -10.25379]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/geodata_pecuario2022_caprino/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mdpyep_sitap_geodata_pecuario2022_caprino) (`https://archive.org/details/geodatosbolivia_mdpyep_sitap_geodata_pecuario2022_caprino`).
[^metadata]: Metadatos de geoData_pecuario2022:caprino en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/geodata_pecuario2022_caprino/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/geodata_pecuario2022_caprino/datapackage.json`).
