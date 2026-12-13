---
type: "Dataset"
title: "Índice de alfabetismo"
description: "El mapa presenta una representación geográfica de los niveles de alfabetismo en el territorio nacional."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "planificacion_geoinfo"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_indice_de_alfabetismo_iwgy9"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_indice_de_alfabetismo_iwgy9)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_indice_de_alfabetismo_iwgy9/metadata.json"
    title: "Metadatos de infospie:layer_indice_de_alfabetismo_iwgy9 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_indice_de_alfabetismo_iwgy9/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Índice de alfabetismo"
    alt_label:
      - "infospie:layer_indice_de_alfabetismo_iwgy9"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_indice_de_alfabetismo_iwgy9"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_indice_de_alfabetismo_iwgy9/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 9757434
      sha256: "4270acff9905970320b17af517dede8c65ab82ed11ddfc7e791599de1c4818bb"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_indice_de_alfabetismo_iwgy9/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 33259771
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_indice_de_alfabetismo_iwgy9/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 3837870
      sha256: "6b0ab2475cb27614cc9e3c5a18ce2362393595d030dc96363913f922acb01f9b"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/planificacion_geoinfo.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_indice_de_alfabetismo_iwgy9/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_indice_de_alfabetismo_iwgy9/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_indice_de_alfabetismo_iwgy9/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.556666, -22.852609, -57.563686, -9.833629]
---

# Índice de alfabetismo

El mapa presenta una representación geográfica de los niveles de alfabetismo en el territorio nacional.

## Ficha técnica

- **Capa original:** `infospie:layer_indice_de_alfabetismo_iwgy9`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_indice_de_alfabetismo_iwgy9`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_indice_de_alfabetismo_iwgy9)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1358
- **Extensión WGS84:** `[-69.556666, -22.852609, -57.563686, -9.833629]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_indice_de_alfabetismo_iwgy9/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_indice_de_alfabetismo_iwgy9) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_indice_de_alfabetismo_iwgy9`).
[^metadata]: Metadatos de infospie:layer_indice_de_alfabetismo_iwgy9 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_indice_de_alfabetismo_iwgy9/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_indice_de_alfabetismo_iwgy9/datapackage.json`).
