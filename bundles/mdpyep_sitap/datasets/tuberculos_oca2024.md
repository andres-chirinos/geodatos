---
type: "Dataset"
title: "oca2024"
description: "Capa vectorial Tuberculos:oca2024 de Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mdpyep_sitap_tuberculos_oca2024"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mdpyep_sitap_tuberculos_oca2024)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/tuberculos_oca2024/metadata.json"
    title: "Metadatos de Tuberculos:oca2024 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/tuberculos_oca2024/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-22T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "oca2024"
    alt_label:
      - "Tuberculos:oca2024"
      - "geodatosbolivia_mdpyep_sitap_tuberculos_oca2024"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_tuberculos_oca2024/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 225655
      sha256: "f263d8f1bee6101cb65d2bb810a2255d78ccf5ef2c2b3b08b7f9f230e61405f5"
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_tuberculos_oca2024/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1352557
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_tuberculos_oca2024/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 211663
      sha256: "41cb5a4f0cdcbab3156ef22deb9cdbc6cee7ccb69777c8d5f4b4c1d7125f0e14"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/tuberculos_oca2024/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/tuberculos_oca2024/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/tuberculos_oca2024/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.318623, -22.102679, -64.392181, -14.612249]
---

# oca2024

Capa vectorial Tuberculos:oca2024 de Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural archivada en Archive.org.

## Ficha técnica

- **Capa original:** `Tuberculos:oca2024`[^metadata]
- **Fuente:** [Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural](../services/mdpyep_sitap.md)
- **Ítem Archive.org:** [`geodatosbolivia_mdpyep_sitap_tuberculos_oca2024`](https://archive.org/details/geodatosbolivia_mdpyep_sitap_tuberculos_oca2024)[^archive]
- **Fecha de archivado:** `2026-04-22`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 3986
- **Extensión WGS84:** `[-69.318623, -22.102679, -64.392181, -14.612249]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/tuberculos_oca2024/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mdpyep_sitap_tuberculos_oca2024) (`https://archive.org/details/geodatosbolivia_mdpyep_sitap_tuberculos_oca2024`).
[^metadata]: Metadatos de Tuberculos:oca2024 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/tuberculos_oca2024/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/tuberculos_oca2024/datapackage.json`).
