---
type: "Dataset"
title: "bovinos"
description: "Capa vectorial geoData_pecuario2022:bovinos de Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mdpyep_sitap_geodata_pecuario2022_bovinos"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mdpyep_sitap_geodata_pecuario2022_bovinos)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/geodata_pecuario2022_bovinos/metadata.json"
    title: "Metadatos de geoData_pecuario2022:bovinos en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/geodata_pecuario2022_bovinos/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "bovinos"
    alt_label:
      - "geoData_pecuario2022:bovinos"
      - "geodatosbolivia_mdpyep_sitap_geodata_pecuario2022_bovinos"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_geodata_pecuario2022_bovinos/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 698172
      sha256: "3432c8a19155a59ae3342b5a00d9f3489d7665771c00c24ce90808dc6a48aeef"
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_geodata_pecuario2022_bovinos/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 4808165
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_geodata_pecuario2022_bovinos/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 321717
      sha256: "06f3ce1554bd94e105b99b1cfb7fd2294060dadc2e2ae2fccc904b8339ce590c"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/geodata_pecuario2022_bovinos/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/geodata_pecuario2022_bovinos/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/geodata_pecuario2022_bovinos/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.5525, -22.80764, -57.816683, -10.25379]
---

# bovinos

Capa vectorial geoData_pecuario2022:bovinos de Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geoData_pecuario2022:bovinos`[^metadata]
- **Fuente:** [Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural](../services/mdpyep_sitap.md)
- **Ítem Archive.org:** [`geodatosbolivia_mdpyep_sitap_geodata_pecuario2022_bovinos`](https://archive.org/details/geodatosbolivia_mdpyep_sitap_geodata_pecuario2022_bovinos)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 12352
- **Extensión WGS84:** `[-69.5525, -22.80764, -57.816683, -10.25379]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/geodata_pecuario2022_bovinos/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mdpyep_sitap_geodata_pecuario2022_bovinos) (`https://archive.org/details/geodatosbolivia_mdpyep_sitap_geodata_pecuario2022_bovinos`).
[^metadata]: Metadatos de geoData_pecuario2022:bovinos en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/geodata_pecuario2022_bovinos/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/geodata_pecuario2022_bovinos/datapackage.json`).
