---
type: "Dataset"
title: "Proyectos Agua Potable y Saneamiento Básico"
description: "Proyectos de agua potable y saneamiento básico al 05/03/2018"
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_proy_ap_sb_05032018"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_proy_ap_sb_05032018)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_proy_ap_sb_05032018/metadata.json"
    title: "Metadatos de geonode:proy_ap_sb_05032018_ en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_proy_ap_sb_05032018/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Proyectos Agua Potable y Saneamiento Básico"
    alt_label:
      - "geonode:proy_ap_sb_05032018_"
      - "geodatosbolivia_mmaya_siarh_2_geonode_proy_ap_sb_05032018"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_proy_ap_sb_05032018/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 59872
      sha256: "024dd8f2680f589dc7fe721e50062aa6e95bf6fbf5b63441871f085f02d882c4"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_proy_ap_sb_05032018/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 449270
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_proy_ap_sb_05032018/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 66732
      sha256: "a97f761194ecff3c6652e2f77d1b92591e277ec51d49db40dce6ca8ddba4e779"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_proy_ap_sb_05032018/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_proy_ap_sb_05032018/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_proy_ap_sb_05032018/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.444035, -22.647944, -57.710961, -11.008]
---

# Proyectos Agua Potable y Saneamiento Básico

Proyectos de agua potable y saneamiento básico al 05/03/2018

## Ficha técnica

- **Capa original:** `geonode:proy_ap_sb_05032018_`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_proy_ap_sb_05032018`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_proy_ap_sb_05032018)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 745
- **Extensión WGS84:** `[-69.444035, -22.647944, -57.710961, -11.008]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_proy_ap_sb_05032018/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_proy_ap_sb_05032018) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_proy_ap_sb_05032018`).
[^metadata]: Metadatos de geonode:proy_ap_sb_05032018_ en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_proy_ap_sb_05032018/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_proy_ap_sb_05032018/datapackage.json`).
