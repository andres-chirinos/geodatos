---
type: "Dataset"
title: "Limites Departamentales Estado Plurinacional de Bolivia"
description: "Cobertura que muestra los limites departamentales en Estado Plurinacional de Bolivia."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_limite_departamentos_2018_wgs_1"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_limite_departamentos_2018_wgs_1)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_limite_departamentos_2018_wgs_1/metadata.json"
    title: "Metadatos de geonode:limite_departamentos_2018_wgs_1 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_limite_departamentos_2018_wgs_1/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Limites Departamentales Estado Plurinacional de Bolivia"
    alt_label:
      - "geonode:limite_departamentos_2018_wgs_1"
      - "geodatosbolivia_mmaya_siarh_2_geonode_limite_departamentos_2018_wgs_1"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_limite_departamentos_2018_wgs_1/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2658949
      sha256: "940928fa6743443de1ae041bb622fadd4ce2f4ee2cebe0a986151d28794a1f8e"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_limite_departamentos_2018_wgs_1/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 8323164
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_limite_departamentos_2018_wgs_1/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 375483
      sha256: "d0eeb38253b5e28f26e6af7e08f00c6faadb0a8834e34a495115d61b879e6833"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_limite_departamentos_2018_wgs_1/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_limite_departamentos_2018_wgs_1/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_limite_departamentos_2018_wgs_1/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644931, -22.898048, -57.454434, -9.669633]
---

# Limites Departamentales Estado Plurinacional de Bolivia

Cobertura que muestra los limites departamentales en Estado Plurinacional de Bolivia.

## Ficha técnica

- **Capa original:** `geonode:limite_departamentos_2018_wgs_1`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_limite_departamentos_2018_wgs_1`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_limite_departamentos_2018_wgs_1)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 14
- **Extensión WGS84:** `[-69.644931, -22.898048, -57.454434, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_limite_departamentos_2018_wgs_1/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_limite_departamentos_2018_wgs_1) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_limite_departamentos_2018_wgs_1`).
[^metadata]: Metadatos de geonode:limite_departamentos_2018_wgs_1 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_limite_departamentos_2018_wgs_1/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_limite_departamentos_2018_wgs_1/datapackage.json`).
