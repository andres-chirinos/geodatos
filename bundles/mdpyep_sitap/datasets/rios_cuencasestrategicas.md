---
type: "Dataset"
title: "Plantilla_registro_Cuencas"
description: "Capa vectorial Rios:cuencasEstrategicas de Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mdpyep_sitap_rios_cuencasestrategicas"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mdpyep_sitap_rios_cuencasestrategicas)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/rios_cuencasestrategicas/metadata.json"
    title: "Metadatos de Rios:cuencasEstrategicas en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/rios_cuencasestrategicas/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plantilla_registro_Cuencas"
    alt_label:
      - "Rios:cuencasEstrategicas"
      - "geodatosbolivia_mdpyep_sitap_rios_cuencasestrategicas"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_rios_cuencasestrategicas/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 8806911
      sha256: "ce7b1751149804732a7a638a6b66f39108fd4cc2a53dcc9ae2a7565a556e8fca"
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_rios_cuencasestrategicas/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 22192155
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_rios_cuencasestrategicas/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 594746
      sha256: "d1c50264ed73144161ea3c02126c7ecd966a3054acfa78085e0647205ca19aab"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/rios_cuencasestrategicas/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/rios_cuencasestrategicas/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/rios_cuencasestrategicas/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644412, -22.88018, -60.244086, -10.86285]
---

# Plantilla_registro_Cuencas

Capa vectorial Rios:cuencasEstrategicas de Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural archivada en Archive.org.

## Ficha técnica

- **Capa original:** `Rios:cuencasEstrategicas`[^metadata]
- **Fuente:** [Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural](../services/mdpyep_sitap.md)
- **Ítem Archive.org:** [`geodatosbolivia_mdpyep_sitap_rios_cuencasestrategicas`](https://archive.org/details/geodatosbolivia_mdpyep_sitap_rios_cuencasestrategicas)[^archive]
- **Fecha de archivado:** `2026-05-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 39
- **Extensión WGS84:** `[-69.644412, -22.88018, -60.244086, -10.86285]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/rios_cuencasestrategicas/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mdpyep_sitap_rios_cuencasestrategicas) (`https://archive.org/details/geodatosbolivia_mdpyep_sitap_rios_cuencasestrategicas`).
[^metadata]: Metadatos de Rios:cuencasEstrategicas en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/rios_cuencasestrategicas/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/rios_cuencasestrategicas/datapackage.json`).
