---
type: "Dataset"
title: "Cuencas Sobrepuestas - Intervenciones PNC"
description: "Cuencas que se sobreponen en intervenciones MIC, Forestal, Pedagógicas y Defensivos"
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_forestal_2013_2017v01_sp"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_forestal_2013_2017v01_sp)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_forestal_2013_2017v01_sp/metadata.json"
    title: "Metadatos de geonode:forestal_2013_2017v01_sp en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_forestal_2013_2017v01_sp/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Cuencas Sobrepuestas - Intervenciones PNC"
    alt_label:
      - "geonode:forestal_2013_2017v01_sp"
      - "geodatosbolivia_mmaya_siarh_2_geonode_forestal_2013_2017v01_sp"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_forestal_2013_2017v01_sp/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 45718
      sha256: "769682ad8862db5de772759b5f36c9fc1f0f0982044aa8c480d2eec7d8050d42"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_forestal_2013_2017v01_sp/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 111662
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_forestal_2013_2017v01_sp/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 27321
      sha256: "bf287bbf48d5adbc63e8312fe7664ea238c78864f2535d570af94f0fa0340ef9"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_forestal_2013_2017v01_sp/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_forestal_2013_2017v01_sp/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_forestal_2013_2017v01_sp/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.566002, -20.100009, -64.372947, -17.33677]
---

# Cuencas Sobrepuestas - Intervenciones PNC

Cuencas que se sobreponen en intervenciones MIC, Forestal, Pedagógicas y Defensivos

## Ficha técnica

- **Capa original:** `geonode:forestal_2013_2017v01_sp`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_forestal_2013_2017v01_sp`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_forestal_2013_2017v01_sp)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 8
- **Extensión WGS84:** `[-66.566002, -20.100009, -64.372947, -17.33677]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_forestal_2013_2017v01_sp/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_forestal_2013_2017v01_sp) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_forestal_2013_2017v01_sp`).
[^metadata]: Metadatos de geonode:forestal_2013_2017v01_sp en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_forestal_2013_2017v01_sp/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_forestal_2013_2017v01_sp/datapackage.json`).
