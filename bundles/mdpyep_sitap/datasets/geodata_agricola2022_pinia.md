---
type: "Dataset"
title: "Pinia"
description: "Capa vectorial geoData_agricola2022:pinia de Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mdpyep_sitap_geodata_agricola2022_pinia"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mdpyep_sitap_geodata_agricola2022_pinia)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/geodata_agricola2022_pinia/metadata.json"
    title: "Metadatos de geoData_agricola2022:pinia en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/geodata_agricola2022_pinia/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Pinia"
    alt_label:
      - "geoData_agricola2022:pinia"
      - "geodatosbolivia_mdpyep_sitap_geodata_agricola2022_pinia"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_geodata_agricola2022_pinia/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 74448
      sha256: "d441b6cb96aa38e0a85a1bd62edeaedcc774a6f96f8cbc2213c07b43d0733564"
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_geodata_agricola2022_pinia/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 395784
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_geodata_agricola2022_pinia/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 77409
      sha256: "e51b9ac83a4b74a2f6ee80d36824793488ac03b66ce2358951897e2c3f490505"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/geodata_agricola2022_pinia/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/geodata_agricola2022_pinia/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/geodata_agricola2022_pinia/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.403648, -21.523673, -58.383979, -9.979123]
---

# Pinia

Capa vectorial geoData_agricola2022:pinia de Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geoData_agricola2022:pinia`[^metadata]
- **Fuente:** [Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural](../services/mdpyep_sitap.md)
- **Ítem Archive.org:** [`geodatosbolivia_mdpyep_sitap_geodata_agricola2022_pinia`](https://archive.org/details/geodatosbolivia_mdpyep_sitap_geodata_agricola2022_pinia)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 890
- **Extensión WGS84:** `[-69.403648, -21.523673, -58.383979, -9.979123]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/geodata_agricola2022_pinia/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mdpyep_sitap_geodata_agricola2022_pinia) (`https://archive.org/details/geodatosbolivia_mdpyep_sitap_geodata_agricola2022_pinia`).
[^metadata]: Metadatos de geoData_agricola2022:pinia en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/geodata_agricola2022_pinia/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/geodata_agricola2022_pinia/datapackage.json`).
