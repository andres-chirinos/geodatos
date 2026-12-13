---
type: "Dataset"
title: "Limon"
description: "Capa vectorial geoData_agricola2022:limon de Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mdpyep_sitap_geodata_agricola2022_limon"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mdpyep_sitap_geodata_agricola2022_limon)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/geodata_agricola2022_limon/metadata.json"
    title: "Metadatos de geoData_agricola2022:limon en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/geodata_agricola2022_limon/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Limon"
    alt_label:
      - "geoData_agricola2022:limon"
      - "geodatosbolivia_mdpyep_sitap_geodata_agricola2022_limon"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_geodata_agricola2022_limon/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 29654
      sha256: "b498dee8a476d4aacdcd3ff8201c65f50112e949a1450df5aed765599889ff37"
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_geodata_agricola2022_limon/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 131280
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_geodata_agricola2022_limon/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 48994
      sha256: "23b4d465bd962825450803c634a953080ab364f1fa2a2a4f8372d5cc955e7ec4"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/geodata_agricola2022_limon/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/geodata_agricola2022_limon/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/geodata_agricola2022_limon/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.747807, -22.730115, -58.414503, -10.329351]
---

# Limon

Capa vectorial geoData_agricola2022:limon de Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geoData_agricola2022:limon`[^metadata]
- **Fuente:** [Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural](../services/mdpyep_sitap.md)
- **Ítem Archive.org:** [`geodatosbolivia_mdpyep_sitap_geodata_agricola2022_limon`](https://archive.org/details/geodatosbolivia_mdpyep_sitap_geodata_agricola2022_limon)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 296
- **Extensión WGS84:** `[-68.747807, -22.730115, -58.414503, -10.329351]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/geodata_agricola2022_limon/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mdpyep_sitap_geodata_agricola2022_limon) (`https://archive.org/details/geodatosbolivia_mdpyep_sitap_geodata_agricola2022_limon`).
[^metadata]: Metadatos de geoData_agricola2022:limon en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/geodata_agricola2022_limon/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/geodata_agricola2022_limon/datapackage.json`).
