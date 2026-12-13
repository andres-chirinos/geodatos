---
type: "Dataset"
title: "Oca_Load_2023"
description: "Capa vectorial Tuberculos:Oca_Load_2023 de Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mdpyep_sitap_tuberculos_oca_load_2023"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mdpyep_sitap_tuberculos_oca_load_2023)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/tuberculos_oca_load_2023/metadata.json"
    title: "Metadatos de Tuberculos:Oca_Load_2023 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/tuberculos_oca_load_2023/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-22T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Oca_Load_2023"
    alt_label:
      - "Tuberculos:Oca_Load_2023"
      - "geodatosbolivia_mdpyep_sitap_tuberculos_oca_load_2023"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_tuberculos_oca_load_2023/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 226622
      sha256: "d50443a1e8e8adfe170dc5dc204dbf6fb3f1737f22411c0b0e1476f25cb82de9"
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_tuberculos_oca_load_2023/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1380424
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_tuberculos_oca_load_2023/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 211658
      sha256: "34f417ba4a19f23abb87d9c395a09d2a70b31c514aa7115846ce9ebdc2149b54"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/tuberculos_oca_load_2023/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/tuberculos_oca_load_2023/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/tuberculos_oca_load_2023/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.318623, -22.102679, -64.392181, -14.612249]
---

# Oca_Load_2023

Capa vectorial Tuberculos:Oca_Load_2023 de Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural archivada en Archive.org.

## Ficha técnica

- **Capa original:** `Tuberculos:Oca_Load_2023`[^metadata]
- **Fuente:** [Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural](../services/mdpyep_sitap.md)
- **Ítem Archive.org:** [`geodatosbolivia_mdpyep_sitap_tuberculos_oca_load_2023`](https://archive.org/details/geodatosbolivia_mdpyep_sitap_tuberculos_oca_load_2023)[^archive]
- **Fecha de archivado:** `2026-04-22`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 3986
- **Extensión WGS84:** `[-69.318623, -22.102679, -64.392181, -14.612249]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/tuberculos_oca_load_2023/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mdpyep_sitap_tuberculos_oca_load_2023) (`https://archive.org/details/geodatosbolivia_mdpyep_sitap_tuberculos_oca_load_2023`).
[^metadata]: Metadatos de Tuberculos:Oca_Load_2023 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/tuberculos_oca_load_2023/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/tuberculos_oca_load_2023/datapackage.json`).
