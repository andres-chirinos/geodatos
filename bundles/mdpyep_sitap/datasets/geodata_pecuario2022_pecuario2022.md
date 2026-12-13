---
type: "Dataset"
title: "Pecuario2022"
description: "Capa vectorial geoData_pecuario2022:pecuario2022 de Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mdpyep_sitap_geodata_pecuario2022_pecuario2022"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mdpyep_sitap_geodata_pecuario2022_pecuario2022)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/geodata_pecuario2022_pecuario2022/metadata.json"
    title: "Metadatos de geoData_pecuario2022:pecuario2022 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/geodata_pecuario2022_pecuario2022/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Pecuario2022"
    alt_label:
      - "geoData_pecuario2022:pecuario2022"
      - "geodatosbolivia_mdpyep_sitap_geodata_pecuario2022_pecuario2022"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_geodata_pecuario2022_pecuario2022/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1001806
      sha256: "ce1c611d05388c3d0bb0f67eca8b498cb080315eaf7c43cdcea82216a5505293"
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_geodata_pecuario2022_pecuario2022/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 19571481
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_geodata_pecuario2022_pecuario2022/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 747790
      sha256: "554fa88e47f29418033b1cf871344e49258c20c82ac92154b3dd55c989dad711"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/geodata_pecuario2022_pecuario2022/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/geodata_pecuario2022_pecuario2022/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/geodata_pecuario2022_pecuario2022/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.555676, -22.851619, -57.816683, -10.058394]
---

# Pecuario2022

Capa vectorial geoData_pecuario2022:pecuario2022 de Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geoData_pecuario2022:pecuario2022`[^metadata]
- **Fuente:** [Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural](../services/mdpyep_sitap.md)
- **Ítem Archive.org:** [`geodatosbolivia_mdpyep_sitap_geodata_pecuario2022_pecuario2022`](https://archive.org/details/geodatosbolivia_mdpyep_sitap_geodata_pecuario2022_pecuario2022)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 38434
- **Extensión WGS84:** `[-69.555676, -22.851619, -57.816683, -10.058394]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/geodata_pecuario2022_pecuario2022/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mdpyep_sitap_geodata_pecuario2022_pecuario2022) (`https://archive.org/details/geodatosbolivia_mdpyep_sitap_geodata_pecuario2022_pecuario2022`).
[^metadata]: Metadatos de geoData_pecuario2022:pecuario2022 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/geodata_pecuario2022_pecuario2022/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/geodata_pecuario2022_pecuario2022/datapackage.json`).
