---
type: "Dataset"
title: "Uva"
description: "Capa vectorial geoData_agricola2022:uva de Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mdpyep_sitap_geodata_agricola2022_uva"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mdpyep_sitap_geodata_agricola2022_uva)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/geodata_agricola2022_uva/metadata.json"
    title: "Metadatos de geoData_agricola2022:uva en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/geodata_agricola2022_uva/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Uva"
    alt_label:
      - "geoData_agricola2022:uva"
      - "geodatosbolivia_mdpyep_sitap_geodata_agricola2022_uva"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_geodata_agricola2022_uva/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 29002
      sha256: "d031a641f51a8226f416660d76eaee821beda61ce94ed8d191f40a3d4cf20669"
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_geodata_agricola2022_uva/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 131529
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_geodata_agricola2022_uva/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 45785
      sha256: "9621d2b6aeffaf0457b62f5126f623342b56a8d80faba6acabdab47e2f619792"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/geodata_agricola2022_uva/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/geodata_agricola2022_uva/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/geodata_agricola2022_uva/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.985912, -22.671675, -63.396058, -16.723867]
---

# Uva

Capa vectorial geoData_agricola2022:uva de Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geoData_agricola2022:uva`[^metadata]
- **Fuente:** [Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural](../services/mdpyep_sitap.md)
- **Ítem Archive.org:** [`geodatosbolivia_mdpyep_sitap_geodata_agricola2022_uva`](https://archive.org/details/geodatosbolivia_mdpyep_sitap_geodata_agricola2022_uva)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 303
- **Extensión WGS84:** `[-67.985912, -22.671675, -63.396058, -16.723867]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/geodata_agricola2022_uva/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mdpyep_sitap_geodata_agricola2022_uva) (`https://archive.org/details/geodatosbolivia_mdpyep_sitap_geodata_agricola2022_uva`).
[^metadata]: Metadatos de geoData_agricola2022:uva en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/geodata_agricola2022_uva/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/geodata_agricola2022_uva/datapackage.json`).
