---
type: "Dataset"
title: "castana_Pando"
description: "Capa vectorial prodAgroPisciFores:castana_pando de Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mdpyep_sitap_prodagropiscifores_castana_pando"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mdpyep_sitap_prodagropiscifores_castana_pando)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/prodagropiscifores_castana_pando/metadata.json"
    title: "Metadatos de prodAgroPisciFores:castana_pando en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/prodagropiscifores_castana_pando/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "castana_Pando"
    alt_label:
      - "prodAgroPisciFores:castana_pando"
      - "geodatosbolivia_mdpyep_sitap_prodagropiscifores_castana_pando"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_prodagropiscifores_castana_pando/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 532371
      sha256: "dca380276b4ae6a6b1b3e2d417ad106e606010961e63cbb497a29f2415ce4421"
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_prodagropiscifores_castana_pando/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1665531
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_prodagropiscifores_castana_pando/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 255910
      sha256: "9444548195dd770b1082e8652465970439ebc719198cb6d4c55aad32ea34fd6c"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/prodagropiscifores_castana_pando/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/prodagropiscifores_castana_pando/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/prodagropiscifores_castana_pando/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.57572, -12.50637, -65.29365, -9.664471]
---

# castana_Pando

Capa vectorial prodAgroPisciFores:castana_pando de Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural archivada en Archive.org.

## Ficha técnica

- **Capa original:** `prodAgroPisciFores:castana_pando`[^metadata]
- **Fuente:** [Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural](../services/mdpyep_sitap.md)
- **Ítem Archive.org:** [`geodatosbolivia_mdpyep_sitap_prodagropiscifores_castana_pando`](https://archive.org/details/geodatosbolivia_mdpyep_sitap_prodagropiscifores_castana_pando)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 65
- **Extensión WGS84:** `[-69.57572, -12.50637, -65.29365, -9.664471]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/prodagropiscifores_castana_pando/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mdpyep_sitap_prodagropiscifores_castana_pando) (`https://archive.org/details/geodatosbolivia_mdpyep_sitap_prodagropiscifores_castana_pando`).
[^metadata]: Metadatos de prodAgroPisciFores:castana_pando en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/prodagropiscifores_castana_pando/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/prodagropiscifores_castana_pando/datapackage.json`).
