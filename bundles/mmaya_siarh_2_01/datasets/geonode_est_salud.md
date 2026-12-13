---
type: "Dataset"
title: "Plan Director Cuenca Río Guadalquivir - Establecimientos de Salud"
description: "PDCRGu (Plan Director de la Cuenca Río Guadalquivir). Cobertura de Establecimientos de Salud identificados dentro de la Cuenca del Rio Guadalquivir, en base a datos del Ministerio de Salud."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "mmaya_siarh_2"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_est_salud"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_est_salud)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_est_salud/metadata.json"
    title: "Metadatos de geonode:est_salud en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_est_salud/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Guadalquivir - Establecimientos de Salud"
    alt_label:
      - "geonode:est_salud"
      - "geodatosbolivia_mmaya_siarh_2_geonode_est_salud"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_est_salud/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5891
      sha256: "def7ceefaaa827172e878ddde0febdc33a83f64dbcc18525beb863849f77bb9d"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_est_salud/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 13652
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_est_salud/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 22364
      sha256: "0105d2e7664bac52791067ec650489d9b54b1eb9c281f3c5e36c57f90cddb0a7"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/mmaya_siarh_2.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_est_salud/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_est_salud/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_est_salud/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.981583, -22.000428, -64.439, -21.342]
---

# Plan Director Cuenca Río Guadalquivir - Establecimientos de Salud

PDCRGu (Plan Director de la Cuenca Río Guadalquivir). Cobertura de Establecimientos de Salud identificados dentro de la Cuenca del Rio Guadalquivir, en base a datos del Ministerio de Salud.

## Ficha técnica

- **Capa original:** `geonode:est_salud`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_est_salud`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_est_salud)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 42
- **Extensión WGS84:** `[-64.981583, -22.000428, -64.439, -21.342]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_est_salud/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_est_salud) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_est_salud`).
[^metadata]: Metadatos de geonode:est_salud en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_est_salud/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_est_salud/datapackage.json`).
