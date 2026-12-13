---
type: "Dataset"
title: "Via_Fundamental"
description: "Capa vectorial infraestructura:Via_Fundamental de Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mdpyep_sitap_infraestructura_via_fundamental"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mdpyep_sitap_infraestructura_via_fundamental)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/infraestructura_via_fundamental/metadata.json"
    title: "Metadatos de infraestructura:Via_Fundamental en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/infraestructura_via_fundamental/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-23T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Via_Fundamental"
    alt_label:
      - "infraestructura:Via_Fundamental"
      - "geodatosbolivia_mdpyep_sitap_infraestructura_via_fundamental"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_infraestructura_via_fundamental/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1331617
      sha256: "a61b1a3099519d2a2f12c9876427b84743fc67c50038107348f89f462cbe8500"
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_infraestructura_via_fundamental/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 4069507
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_infraestructura_via_fundamental/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 193531
      sha256: "f6fbacf3bed856c36cbca50d11986332e734051e849ade552cdc1e25464733ec"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/infraestructura_via_fundamental/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/infraestructura_via_fundamental/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/infraestructura_via_fundamental/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.444603, -22.740101, -57.713169, -10.337287]
---

# Via_Fundamental

Capa vectorial infraestructura:Via_Fundamental de Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infraestructura:Via_Fundamental`[^metadata]
- **Fuente:** [Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural](../services/mdpyep_sitap.md)
- **Ítem Archive.org:** [`geodatosbolivia_mdpyep_sitap_infraestructura_via_fundamental`](https://archive.org/details/geodatosbolivia_mdpyep_sitap_infraestructura_via_fundamental)[^archive]
- **Fecha de archivado:** `2026-04-23`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 657
- **Extensión WGS84:** `[-69.444603, -22.740101, -57.713169, -10.337287]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/infraestructura_via_fundamental/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mdpyep_sitap_infraestructura_via_fundamental) (`https://archive.org/details/geodatosbolivia_mdpyep_sitap_infraestructura_via_fundamental`).
[^metadata]: Metadatos de infraestructura:Via_Fundamental en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/infraestructura_via_fundamental/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/infraestructura_via_fundamental/datapackage.json`).
