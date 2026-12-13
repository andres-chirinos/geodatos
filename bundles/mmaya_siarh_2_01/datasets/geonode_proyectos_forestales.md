---
type: "Dataset"
title: "Proyectos Forestales"
description: "Muetra la distribución de áreas de forestación en el marco del Plan Nacional de Cuencas."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_proyectos_forestales"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_proyectos_forestales)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_proyectos_forestales/metadata.json"
    title: "Metadatos de geonode:proyectos_forestales en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_proyectos_forestales/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Proyectos Forestales"
    alt_label:
      - "geonode:proyectos_forestales"
      - "geodatosbolivia_mmaya_siarh_2_geonode_proyectos_forestales"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_proyectos_forestales/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1011696
      sha256: "5e4596e8c88d1d95fcdb75312f2a996687b1de1e2bd29b948a837e7f566d8a54"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_proyectos_forestales/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 4344397
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_proyectos_forestales/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 123258
      sha256: "0d77117bd0cb479b47767c824c226aadf04f607979ecc01c0b0ea581392309bb"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_proyectos_forestales/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_proyectos_forestales/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_proyectos_forestales/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.121452, -22.021918, -60.044628, -15.167913]
---

# Proyectos Forestales

Muetra la distribución de áreas de forestación en el marco del Plan Nacional de Cuencas.

## Ficha técnica

- **Capa original:** `geonode:proyectos_forestales`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_proyectos_forestales`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_proyectos_forestales)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 4691
- **Extensión WGS84:** `[-69.121452, -22.021918, -60.044628, -15.167913]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_proyectos_forestales/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_proyectos_forestales) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_proyectos_forestales`).
[^metadata]: Metadatos de geonode:proyectos_forestales en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_proyectos_forestales/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_proyectos_forestales/datapackage.json`).
