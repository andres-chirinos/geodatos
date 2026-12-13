---
type: "Dataset"
title: "Proyectos Forestales 2018 (PNC II)"
description: "Proyectos Forestales a nivel de microcuencas para la gestión 2018, en el marco del Plan Nacional de Cuencas (PNC)"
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_forestal_2018v01"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_forestal_2018v01)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_forestal_2018v01/metadata.json"
    title: "Metadatos de geonode:forestal_2018v01 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_forestal_2018v01/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Proyectos Forestales 2018 (PNC II)"
    alt_label:
      - "geonode:forestal_2018v01"
      - "geodatosbolivia_mmaya_siarh_2_geonode_forestal_2018v01"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_forestal_2018v01/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 335512
      sha256: "c62b4d340345dbb7dfff9097886f7999b0e09bcea7982dda279e25f9160889e5"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_forestal_2018v01/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 674816
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_forestal_2018v01/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 41226
      sha256: "868dae2153c6abeca73489e77fbea61b3159c02d2baf7738b1e0c5a7005b6616"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_forestal_2018v01/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_forestal_2018v01/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_forestal_2018v01/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.858296, -22.848084, -62.670858, -14.124433]
---

# Proyectos Forestales 2018 (PNC II)

Proyectos Forestales a nivel de microcuencas para la gestión 2018, en el marco del Plan Nacional de Cuencas (PNC)

## Ficha técnica

- **Capa original:** `geonode:forestal_2018v01`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_forestal_2018v01`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_forestal_2018v01)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 21
- **Extensión WGS84:** `[-68.858296, -22.848084, -62.670858, -14.124433]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_forestal_2018v01/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_forestal_2018v01) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_forestal_2018v01`).
[^metadata]: Metadatos de geonode:forestal_2018v01 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_forestal_2018v01/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_forestal_2018v01/datapackage.json`).
