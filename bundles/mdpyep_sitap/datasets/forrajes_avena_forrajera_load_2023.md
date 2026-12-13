---
type: "Dataset"
title: "Avena_forrajera_Load_2023"
description: "Capa vectorial Forrajes:Avena_forrajera_Load_2023 de Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mdpyep_sitap_forrajes_avena_forrajera_load_2023"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mdpyep_sitap_forrajes_avena_forrajera_load_2023)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/forrajes_avena_forrajera_load_2023/metadata.json"
    title: "Metadatos de Forrajes:Avena_forrajera_Load_2023 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/forrajes_avena_forrajera_load_2023/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-22T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Avena_forrajera_Load_2023"
    alt_label:
      - "Forrajes:Avena_forrajera_Load_2023"
      - "geodatosbolivia_mdpyep_sitap_forrajes_avena_forrajera_load_2023"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_forrajes_avena_forrajera_load_2023/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 26693
      sha256: "d013a834bb6567499bb143ab1929b73c0471f05db62d020976fc64c8a5c26961"
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_forrajes_avena_forrajera_load_2023/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 127318
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_forrajes_avena_forrajera_load_2023/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 55006
      sha256: "a3318db33069cd2e8e7e5356d1138a0fc59a4ddb267fdf79d6a05300279eb884"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/forrajes_avena_forrajera_load_2023/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/forrajes_avena_forrajera_load_2023/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/forrajes_avena_forrajera_load_2023/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.226689, -22.183892, -63.186541, -15.077858]
---

# Avena_forrajera_Load_2023

Capa vectorial Forrajes:Avena_forrajera_Load_2023 de Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural archivada en Archive.org.

## Ficha técnica

- **Capa original:** `Forrajes:Avena_forrajera_Load_2023`[^metadata]
- **Fuente:** [Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural](../services/mdpyep_sitap.md)
- **Ítem Archive.org:** [`geodatosbolivia_mdpyep_sitap_forrajes_avena_forrajera_load_2023`](https://archive.org/details/geodatosbolivia_mdpyep_sitap_forrajes_avena_forrajera_load_2023)[^archive]
- **Fecha de archivado:** `2026-04-22`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 346
- **Extensión WGS84:** `[-69.226689, -22.183892, -63.186541, -15.077858]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/forrajes_avena_forrajera_load_2023/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mdpyep_sitap_forrajes_avena_forrajera_load_2023) (`https://archive.org/details/geodatosbolivia_mdpyep_sitap_forrajes_avena_forrajera_load_2023`).
[^metadata]: Metadatos de Forrajes:Avena_forrajera_Load_2023 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/forrajes_avena_forrajera_load_2023/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/forrajes_avena_forrajera_load_2023/datapackage.json`).
