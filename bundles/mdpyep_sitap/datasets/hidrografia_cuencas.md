---
type: "Dataset"
title: "Cuencas"
description: "Capa vectorial hidrografia:Cuencas de Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mdpyep_sitap_hidrografia_cuencas"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mdpyep_sitap_hidrografia_cuencas)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/hidrografia_cuencas/metadata.json"
    title: "Metadatos de hidrografia:Cuencas en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/hidrografia_cuencas/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-22T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Cuencas"
    alt_label:
      - "hidrografia:Cuencas"
      - "geodatosbolivia_mdpyep_sitap_hidrografia_cuencas"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_hidrografia_cuencas/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 408411
      sha256: "cf69c8639f1fa7eba15dbb302a8e3e9fe60e51754a54894e0a7fdebd44f66bce"
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_hidrografia_cuencas/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1116046
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_hidrografia_cuencas/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 121299
      sha256: "a27c717fbc00f2a3f712ac7319c941756439b556daf9c8393b5ccbd7a2913d69"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/hidrografia_cuencas/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/hidrografia_cuencas/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/hidrografia_cuencas/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.640125, -22.902296, -57.465709, -9.656503]
---

# Cuencas

Capa vectorial hidrografia:Cuencas de Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural archivada en Archive.org.

## Ficha técnica

- **Capa original:** `hidrografia:Cuencas`[^metadata]
- **Fuente:** [Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural](../services/mdpyep_sitap.md)
- **Ítem Archive.org:** [`geodatosbolivia_mdpyep_sitap_hidrografia_cuencas`](https://archive.org/details/geodatosbolivia_mdpyep_sitap_hidrografia_cuencas)[^archive]
- **Fecha de archivado:** `2026-04-22`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 17
- **Extensión WGS84:** `[-69.640125, -22.902296, -57.465709, -9.656503]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/hidrografia_cuencas/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mdpyep_sitap_hidrografia_cuencas) (`https://archive.org/details/geodatosbolivia_mdpyep_sitap_hidrografia_cuencas`).
[^metadata]: Metadatos de hidrografia:Cuencas en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/hidrografia_cuencas/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/hidrografia_cuencas/datapackage.json`).
