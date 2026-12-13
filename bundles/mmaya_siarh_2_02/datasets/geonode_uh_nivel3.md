---
type: "Dataset"
title: "Unidades Hidrograficas - Nivel 3"
description: "Limite de unidades hidrográficas nivel 3 con codificación pfafstetter"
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_uh_nivel3"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_uh_nivel3)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_uh_nivel3/metadata.json"
    title: "Metadatos de geonode:uh_nivel3_ en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_uh_nivel3/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Unidades Hidrograficas - Nivel 3"
    alt_label:
      - "geonode:uh_nivel3_"
      - "geodatosbolivia_mmaya_siarh_2_geonode_uh_nivel3"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_uh_nivel3/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 10540018
      sha256: "d80f0dc27a4c34f44c2680cd58c82eb598ac6c161c9f33f3d173ba67b40c7639"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_uh_nivel3/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 33993470
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_uh_nivel3/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1441888
      sha256: "e7e5968db46b11a1ce53cbce2f2837eb5b424eeb2a9c4ac6da3eea7ae6603bf5"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_uh_nivel3/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_uh_nivel3/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_uh_nivel3/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644412, -22.906219, -57.454433, -9.669631]
---

# Unidades Hidrograficas - Nivel 3

Limite de unidades hidrográficas nivel 3 con codificación pfafstetter

## Ficha técnica

- **Capa original:** `geonode:uh_nivel3_`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_uh_nivel3`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_uh_nivel3)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 66
- **Extensión WGS84:** `[-69.644412, -22.906219, -57.454433, -9.669631]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_uh_nivel3/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_uh_nivel3) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_uh_nivel3`).
[^metadata]: Metadatos de geonode:uh_nivel3_ en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_uh_nivel3/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_uh_nivel3/datapackage.json`).
