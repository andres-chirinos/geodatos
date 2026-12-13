---
type: "Dataset"
title: "Monitoreo de Focos de Calor en Bolivia Satélite NPP-375_ INPE 2020"
description: "El mapa muestra la identificación y monitoreo de focos de calor en territorio nacional, información proporcionada por el satélite NPP-375 y procesada por el División de Procesamiento de Imágenes del INPE de fecha 01 de enero al 05 de octubre del 2020, los datos registrados durante este tiempo llega…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "presidencia_geobolivia"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_npp_375_inpe_2020_ene_oct"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_npp_375_inpe_2020_ene_oct)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_npp_375_inpe_2020_ene_oct/metadata.json"
    title: "Metadatos de geonode:npp_375_inpe_2020_ene_oct en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_npp_375_inpe_2020_ene_oct/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Monitoreo de Focos de Calor en Bolivia Satélite NPP-375_ INPE 2020"
    alt_label:
      - "geonode:npp_375_inpe_2020_ene_oct"
      - "geodatosbolivia_presidencia_geobolivia_geonode_npp_375_inpe_2020_ene_oct"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_npp_375_inpe_2020_ene_oct/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5977312
      sha256: "fbcc84aa80fc2843fe5b2c2605e38d4e739934de0ac5b95093984f5c6eeec8fe"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_npp_375_inpe_2020_ene_oct/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 70949285
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_npp_375_inpe_2020_ene_oct/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 4914854
      sha256: "b2590ce908361939a7473719d0132dd4d64f1c52e8a82a595d5ba784ff89fd5b"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/presidencia_geobolivia.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_npp_375_inpe_2020_ene_oct/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_npp_375_inpe_2020_ene_oct/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_npp_375_inpe_2020_ene_oct/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.55222, -22.86446, -57.46017, -9.78432]
---

# Monitoreo de Focos de Calor en Bolivia Satélite NPP-375_ INPE 2020

El mapa muestra la identificación y monitoreo de focos de calor en territorio nacional, información proporcionada por el satélite NPP-375 y procesada por el División de Procesamiento de Imágenes del INPE de fecha 01 de enero al 05 de octubre del 2020, los datos registrados durante este tiempo llegan a 174.835 focos de calor. Información obtenida de la pagina web del Instituto Nacional de Investigaciones Espaciales del Brasil (INPE).

## Ficha técnica

- **Capa original:** `geonode:npp_375_inpe_2020_ene_oct`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_npp_375_inpe_2020_ene_oct`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_npp_375_inpe_2020_ene_oct)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 174835
- **Extensión WGS84:** `[-69.55222, -22.86446, -57.46017, -9.78432]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_npp_375_inpe_2020_ene_oct/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_npp_375_inpe_2020_ene_oct) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_npp_375_inpe_2020_ene_oct`).
[^metadata]: Metadatos de geonode:npp_375_inpe_2020_ene_oct en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_npp_375_inpe_2020_ene_oct/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_npp_375_inpe_2020_ene_oct/datapackage.json`).
