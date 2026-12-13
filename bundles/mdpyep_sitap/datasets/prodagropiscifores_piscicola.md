---
type: "Dataset"
title: "piscicola"
description: "Capa vectorial prodAgroPisciFores:piscicola de Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mdpyep_sitap_prodagropiscifores_piscicola"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mdpyep_sitap_prodagropiscifores_piscicola)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/prodagropiscifores_piscicola/metadata.json"
    title: "Metadatos de prodAgroPisciFores:piscicola en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/prodagropiscifores_piscicola/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "piscicola"
    alt_label:
      - "prodAgroPisciFores:piscicola"
      - "geodatosbolivia_mdpyep_sitap_prodagropiscifores_piscicola"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_prodagropiscifores_piscicola/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 13952
      sha256: "97de9f2bc6ffa9b722c862910841acd61bd8828f072bf0dae8ea7c319f9b4232"
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_prodagropiscifores_piscicola/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 54250
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_prodagropiscifores_piscicola/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 28787
      sha256: "8a710a07050990358d63e77088b5b74a5f85c564e214af2cd14a52c05a0b21d3"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/prodagropiscifores_piscicola/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/prodagropiscifores_piscicola/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/prodagropiscifores_piscicola/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.815278, -20.025867, -58.548327, -13.545484]
---

# piscicola

Capa vectorial prodAgroPisciFores:piscicola de Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural archivada en Archive.org.

## Ficha técnica

- **Capa original:** `prodAgroPisciFores:piscicola`[^metadata]
- **Fuente:** [Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural](../services/mdpyep_sitap.md)
- **Ítem Archive.org:** [`geodatosbolivia_mdpyep_sitap_prodagropiscifores_piscicola`](https://archive.org/details/geodatosbolivia_mdpyep_sitap_prodagropiscifores_piscicola)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 93
- **Extensión WGS84:** `[-64.815278, -20.025867, -58.548327, -13.545484]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/prodagropiscifores_piscicola/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mdpyep_sitap_prodagropiscifores_piscicola) (`https://archive.org/details/geodatosbolivia_mdpyep_sitap_prodagropiscifores_piscicola`).
[^metadata]: Metadatos de prodAgroPisciFores:piscicola en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/prodagropiscifores_piscicola/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/prodagropiscifores_piscicola/datapackage.json`).
