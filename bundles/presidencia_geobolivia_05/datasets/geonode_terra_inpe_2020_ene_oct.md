---
type: "Dataset"
title: "Monitoreo de Focos de Calor en Bolivia Satélite TERRA_ INPE 2020"
description: "El mapa muestra la identificación y monitoreo de focos de calor en territorio nacional, información proporcionada por el satélite TERRA y procesada por el División de Procesamiento de Imágenes del INPE de fecha 01 de enero al 05 de octubre del 2020, los datos registrados durante este tiempo llegan…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_terra_inpe_2020_ene_oct"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_terra_inpe_2020_ene_oct)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_terra_inpe_2020_ene_oct/metadata.json"
    title: "Metadatos de geonode:terra_inpe_2020_ene_oct en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_terra_inpe_2020_ene_oct/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Monitoreo de Focos de Calor en Bolivia Satélite TERRA_ INPE 2020"
    alt_label:
      - "geonode:terra_inpe_2020_ene_oct"
      - "geodatosbolivia_presidencia_geobolivia_geonode_terra_inpe_2020_ene_oct"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_terra_inpe_2020_ene_oct/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 556187
      sha256: "85c5657643e8e12429a42eeca26397d654133ee5c7a6751cd03f78a9a1287a0f"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_terra_inpe_2020_ene_oct/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 7050889
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_terra_inpe_2020_ene_oct/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 657063
      sha256: "ef0619481900d6e334d434b909c46146b574aa370e404f217915e9a92a741be0"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_terra_inpe_2020_ene_oct/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_terra_inpe_2020_ene_oct/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_terra_inpe_2020_ene_oct/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.529, -22.818, -57.462, -10.176]
---

# Monitoreo de Focos de Calor en Bolivia Satélite TERRA_ INPE 2020

El mapa muestra la identificación y monitoreo de focos de calor en territorio nacional, información proporcionada por el satélite TERRA y procesada por el División de Procesamiento de Imágenes del INPE de fecha 01 de enero al 05 de octubre del 2020, los datos registrados durante este tiempo llegan a 17.621 focos de calor. Información obtenida de la pagina web del Instituto Nacional de Investigaciones Espaciales del Brasil (INPE).

## Ficha técnica

- **Capa original:** `geonode:terra_inpe_2020_ene_oct`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_terra_inpe_2020_ene_oct`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_terra_inpe_2020_ene_oct)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 17621
- **Extensión WGS84:** `[-69.529, -22.818, -57.462, -10.176]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_terra_inpe_2020_ene_oct/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_terra_inpe_2020_ene_oct) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_terra_inpe_2020_ene_oct`).
[^metadata]: Metadatos de geonode:terra_inpe_2020_ene_oct en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_terra_inpe_2020_ene_oct/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_terra_inpe_2020_ene_oct/datapackage.json`).
