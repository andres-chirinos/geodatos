---
type: "Dataset"
title: "Plan Director Cuenca Rió Azero – Cobertura vegetal y uso de suelo 2010"
description: "PDCRA (Plan Director de la Cuenca Rió Azero). Muestra la cobertura vegetal y Uso de suelo, realizado por el Viceministerio de Tierras dependiente del MDRyT, aplicando el sistema de clasificación de cobertura de la FAO (2008), fue publicado el 2011, a una escala 1:100.000."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_azero_cobuso2010"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_azero_cobuso2010)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_azero_cobuso2010/metadata.json"
    title: "Metadatos de geonode:azero_cobuso2010 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_azero_cobuso2010/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Rió Azero – Cobertura vegetal y uso de suelo 2010"
    alt_label:
      - "geonode:azero_cobuso2010"
      - "geodatosbolivia_mmaya_siarh_2_geonode_azero_cobuso2010"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_azero_cobuso2010/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 7682002
      sha256: "9bc41f9f25fd3b06a8d8d477d05b3276192f8fde57be49ad0daf529527f7ba4f"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_azero_cobuso2010/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 28253534
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_azero_cobuso2010/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 3898391
      sha256: "5e6c1e66e8db8c1bdaaf40cf2ca6b31658dcbe69ccb01e8b6c25b25712559776"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_azero_cobuso2010/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_azero_cobuso2010/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_azero_cobuso2010/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.691553, -20.100523, -63.90022, -18.977193]
---

# Plan Director Cuenca Rió Azero – Cobertura vegetal y uso de suelo 2010

PDCRA (Plan Director de la Cuenca Rió Azero). Muestra la cobertura vegetal y Uso de suelo, realizado por el Viceministerio de Tierras dependiente del MDRyT, aplicando el sistema de clasificación de cobertura de la FAO (2008), fue publicado el 2011, a una escala 1:100.000.

## Ficha técnica

- **Capa original:** `geonode:azero_cobuso2010`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_azero_cobuso2010`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_azero_cobuso2010)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 63
- **Extensión WGS84:** `[-64.691553, -20.100523, -63.90022, -18.977193]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_azero_cobuso2010/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_azero_cobuso2010) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_azero_cobuso2010`).
[^metadata]: Metadatos de geonode:azero_cobuso2010 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_azero_cobuso2010/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_azero_cobuso2010/datapackage.json`).
