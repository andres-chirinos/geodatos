---
type: "Dataset"
title: "Plan Director Cuenca Río Rocha - Caminos"
description: "PDCRR (Plan Director de la Cuenca Río Rocha). Muestra la georreferenciación de la red vial en el área del Plan Director de la Cuenca del Río Rocha."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_pdcrr_caminos"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_pdcrr_caminos)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pdcrr_caminos/metadata.json"
    title: "Metadatos de geonode:pdcrr_caminos en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pdcrr_caminos/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Rocha - Caminos"
    alt_label:
      - "geonode:pdcrr_caminos"
      - "geodatosbolivia_mmaya_siarh_2_geonode_pdcrr_caminos"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_pdcrr_caminos/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4459119
      sha256: "b0a7b82dcfe8af9f2d5e9eace1a60cc6830616f966b0e6c090fd0e588f6ae744"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_pdcrr_caminos/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 18740814
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_pdcrr_caminos/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 2456090
      sha256: "0732a1a1fddb59c504620fdfa940e7acaacf2dabbdfadd50635d5b28b45796e2"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pdcrr_caminos/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pdcrr_caminos/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pdcrr_caminos/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.523779, -17.914762, -65.527853, -17.167924]
---

# Plan Director Cuenca Río Rocha - Caminos

PDCRR (Plan Director de la Cuenca Río Rocha). Muestra la georreferenciación de la red vial en el área del Plan Director de la Cuenca del Río Rocha.

## Ficha técnica

- **Capa original:** `geonode:pdcrr_caminos`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_pdcrr_caminos`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_pdcrr_caminos)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 34727
- **Extensión WGS84:** `[-66.523779, -17.914762, -65.527853, -17.167924]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pdcrr_caminos/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_pdcrr_caminos) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_pdcrr_caminos`).
[^metadata]: Metadatos de geonode:pdcrr_caminos en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pdcrr_caminos/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pdcrr_caminos/datapackage.json`).
