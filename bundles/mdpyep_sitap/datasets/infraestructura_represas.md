---
type: "Dataset"
title: "Represas"
description: "Capa vectorial infraestructura:Represas de Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mdpyep_sitap_infraestructura_represas"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mdpyep_sitap_infraestructura_represas)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/infraestructura_represas/metadata.json"
    title: "Metadatos de infraestructura:Represas en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/infraestructura_represas/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-23T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Represas"
    alt_label:
      - "infraestructura:Represas"
      - "geodatosbolivia_mdpyep_sitap_infraestructura_represas"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_infraestructura_represas/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 24232
      sha256: "b79be2ce5da2ad50b93359c99d2134c21f90f6da443223375d788ff13234aa6c"
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_infraestructura_represas/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 141207
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_infraestructura_represas/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 34176
      sha256: "e29805beacd84790a6087dbb721b97a54d2bab697688f6ad09b96d38a36a542e"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/infraestructura_represas/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/infraestructura_represas/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/infraestructura_represas/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.7672, -21.898611, -60.6642, -16.1322]
---

# Represas

Capa vectorial infraestructura:Represas de Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infraestructura:Represas`[^metadata]
- **Fuente:** [Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural](../services/mdpyep_sitap.md)
- **Ítem Archive.org:** [`geodatosbolivia_mdpyep_sitap_infraestructura_represas`](https://archive.org/details/geodatosbolivia_mdpyep_sitap_infraestructura_represas)[^archive]
- **Fecha de archivado:** `2026-04-23`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 287
- **Extensión WGS84:** `[-68.7672, -21.898611, -60.6642, -16.1322]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/infraestructura_represas/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mdpyep_sitap_infraestructura_represas) (`https://archive.org/details/geodatosbolivia_mdpyep_sitap_infraestructura_represas`).
[^metadata]: Metadatos de infraestructura:Represas en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/infraestructura_represas/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/infraestructura_represas/datapackage.json`).
