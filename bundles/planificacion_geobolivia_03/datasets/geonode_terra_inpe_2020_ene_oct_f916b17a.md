---
type: "Dataset"
title: "Monitoreo de Focos de Calor en Bolivia Satélite TERRA, INPE (2020)"
description: "Información geoespacial de la identificación y monitoreo de focos de calor en territorio nacional, información proporcionada por el satélite TERRA y procesada por el División de Procesamiento de Imágenes del INPE de fecha 01 de enero al 05 de octubre del 2020, los datos registrados durante este tie…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "planificacion_geobolivia"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_terra_inpe_2020_ene_oct_f916b17a"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_terra_inpe_2020_ene_oct_f916b17a)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_terra_inpe_2020_ene_oct_f916b17a/metadata.json"
    title: "Metadatos de geonode:terra_inpe_2020_ene_oct_f916b17a en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_terra_inpe_2020_ene_oct_f916b17a/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Monitoreo de Focos de Calor en Bolivia Satélite TERRA, INPE (2020)"
    alt_label:
      - "geonode:terra_inpe_2020_ene_oct_f916b17a"
      - "geodatosbolivia_planificacion_geobolivia_geonode_terra_inpe_2020_ene_oct_f916b17a"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_terra_inpe_2020_ene_oct_f916b17a/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 546901
      sha256: "62bec2386a15f7060bcbe43872f690af24a66978ff3b040fab3228e26492d67b"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_terra_inpe_2020_ene_oct_f916b17a/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 7339205
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_terra_inpe_2020_ene_oct_f916b17a/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 657222
      sha256: "006d17a42acd833f84b778d56c2bf2fedcdbb0fc23b8d58a8d99968a051383ec"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/planificacion_geobolivia.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_terra_inpe_2020_ene_oct_f916b17a/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_terra_inpe_2020_ene_oct_f916b17a/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_terra_inpe_2020_ene_oct_f916b17a/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.529, -22.818, -57.462, -10.176]
---

# Monitoreo de Focos de Calor en Bolivia Satélite TERRA, INPE (2020)

Información geoespacial de la identificación y monitoreo de focos de calor en territorio nacional, información proporcionada por el satélite TERRA y procesada por el División de Procesamiento de Imágenes del INPE de fecha 01 de enero al 05 de octubre del 2020, los datos registrados durante este tiempo llegan a 17.621 focos de calor. Información obtenida de la pagina web del Instituto Nacional de Investigaciones Espaciales del Brasil (INPE).

## Ficha técnica

- **Capa original:** `geonode:terra_inpe_2020_ene_oct_f916b17a`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_terra_inpe_2020_ene_oct_f916b17a`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_terra_inpe_2020_ene_oct_f916b17a)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 17621
- **Extensión WGS84:** `[-69.529, -22.818, -57.462, -10.176]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_terra_inpe_2020_ene_oct_f916b17a/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_terra_inpe_2020_ene_oct_f916b17a) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_terra_inpe_2020_ene_oct_f916b17a`).
[^metadata]: Metadatos de geonode:terra_inpe_2020_ene_oct_f916b17a en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_terra_inpe_2020_ene_oct_f916b17a/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_terra_inpe_2020_ene_oct_f916b17a/datapackage.json`).
