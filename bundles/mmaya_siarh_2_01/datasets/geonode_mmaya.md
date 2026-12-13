---
type: "Dataset"
title: "Proyectos de Agua Potable y Saneamiento - MMAyA"
description: "Muestra la distribución de proyectos de agua potable y saneamiento básico al mes de octubre de la gestión 2019, proporcionados por el VAPSB."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_mmaya"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_mmaya)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_mmaya/metadata.json"
    title: "Metadatos de geonode:mmaya en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_mmaya/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Proyectos de Agua Potable y Saneamiento - MMAyA"
    alt_label:
      - "geonode:mmaya"
      - "geodatosbolivia_mmaya_siarh_2_geonode_mmaya"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_mmaya/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 102731
      sha256: "1dc3de9c70aba5595903642d597fc89cdbce5a56dd1d233c52d0532f9c9d5edf"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_mmaya/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 736463
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_mmaya/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 70443
      sha256: "e513d310dc9ba6288bd6ec517c7d37549faf803c518dbecb414d00004b7dbab6"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_mmaya/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_mmaya/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_mmaya/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.444482, -22.647944, -57.710961, -11.008]
---

# Proyectos de Agua Potable y Saneamiento - MMAyA

Muestra la distribución de proyectos de agua potable y saneamiento básico al mes de octubre de la gestión 2019, proporcionados por el VAPSB.

## Ficha técnica

- **Capa original:** `geonode:mmaya`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_mmaya`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_mmaya)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 924
- **Extensión WGS84:** `[-69.444482, -22.647944, -57.710961, -11.008]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_mmaya/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_mmaya) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_mmaya`).
[^metadata]: Metadatos de geonode:mmaya en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_mmaya/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_mmaya/datapackage.json`).
