---
type: "Dataset"
title: "Plan Director Cuenca Río Azero -Ríos Principales"
description: "PDCRA (Plan Director de la Cuenca Río Azero). Muestra la georreferenciación y la información relevante de los ríos principales en el marco del Plan Director de la Cuenca del Ríos Azero."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_azero_riosprincipales"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_azero_riosprincipales)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_azero_riosprincipales/metadata.json"
    title: "Metadatos de geonode:azero_riosprincipales en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_azero_riosprincipales/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Azero -Ríos Principales"
    alt_label:
      - "geonode:azero_riosprincipales"
      - "geodatosbolivia_mmaya_siarh_2_geonode_azero_riosprincipales"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_azero_riosprincipales/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 52462
      sha256: "148095192aa7c0c8883eb1b6e37b21810646fe7cab45637a81124bda4f8e8de2"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_azero_riosprincipales/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 129873
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_azero_riosprincipales/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 47599
      sha256: "94a2c87bcf13eb8b3fc56ffa90a48c75b0146dd2e57dc8056da6ee302111ae3d"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_azero_riosprincipales/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_azero_riosprincipales/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_azero_riosprincipales/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.539331, -20.030466, -63.955509, -19.110168]
---

# Plan Director Cuenca Río Azero -Ríos Principales

PDCRA (Plan Director de la Cuenca Río Azero). Muestra la georreferenciación y la información relevante de los ríos principales en el marco del Plan Director de la Cuenca del Ríos Azero.

## Ficha técnica

- **Capa original:** `geonode:azero_riosprincipales`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_azero_riosprincipales`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_azero_riosprincipales)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 9
- **Extensión WGS84:** `[-64.539331, -20.030466, -63.955509, -19.110168]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_azero_riosprincipales/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_azero_riosprincipales) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_azero_riosprincipales`).
[^metadata]: Metadatos de geonode:azero_riosprincipales en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_azero_riosprincipales/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_azero_riosprincipales/datapackage.json`).
