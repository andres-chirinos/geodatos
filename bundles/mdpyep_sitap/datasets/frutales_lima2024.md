---
type: "Dataset"
title: "lima2024"
description: "Capa vectorial Frutales:lima2024 de Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mdpyep_sitap_frutales_lima2024"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mdpyep_sitap_frutales_lima2024)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/frutales_lima2024/metadata.json"
    title: "Metadatos de Frutales:lima2024 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/frutales_lima2024/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-23T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "lima2024"
    alt_label:
      - "Frutales:lima2024"
      - "geodatosbolivia_mdpyep_sitap_frutales_lima2024"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_frutales_lima2024/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 20799
      sha256: "51dec538a3fa6ddf7de3b373eefa02e25b84b38913c286bc7894826558cb79cc"
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_frutales_lima2024/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 87702
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_frutales_lima2024/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 45699
      sha256: "5bf57370cc3c217ee77a8035b0e21d1559d0e6d72111be3a28554206c5d6dc6c"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/frutales_lima2024/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/frutales_lima2024/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/frutales_lima2024/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.40728, -22.390078, -63.265585, -10.524692]
---

# lima2024

Capa vectorial Frutales:lima2024 de Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural archivada en Archive.org.

## Ficha técnica

- **Capa original:** `Frutales:lima2024`[^metadata]
- **Fuente:** [Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural](../services/mdpyep_sitap.md)
- **Ítem Archive.org:** [`geodatosbolivia_mdpyep_sitap_frutales_lima2024`](https://archive.org/details/geodatosbolivia_mdpyep_sitap_frutales_lima2024)[^archive]
- **Fecha de archivado:** `2026-04-23`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 255
- **Extensión WGS84:** `[-69.40728, -22.390078, -63.265585, -10.524692]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/frutales_lima2024/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mdpyep_sitap_frutales_lima2024) (`https://archive.org/details/geodatosbolivia_mdpyep_sitap_frutales_lima2024`).
[^metadata]: Metadatos de Frutales:lima2024 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/frutales_lima2024/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/frutales_lima2024/datapackage.json`).
