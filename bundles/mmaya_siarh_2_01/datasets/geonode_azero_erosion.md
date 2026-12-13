---
type: "Dataset"
title: "Plan Director Cuenca Rió Azero -Riesgo de Erosión"
description: "PDCRA (Plan Director de la Cuenca Rió Azero). Muestra el mapa de erosión generado a una escala 1:50.000, sin embargo debido a que en el procesado han intervenido mapas a escala 1:250.000 (geología, fisiografía), se considera que es de acuerdo a esta última mencionada."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_azero_erosion"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_azero_erosion)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_azero_erosion/metadata.json"
    title: "Metadatos de geonode:azero_erosion en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_azero_erosion/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Rió Azero -Riesgo de Erosión"
    alt_label:
      - "geonode:azero_erosion"
      - "geodatosbolivia_mmaya_siarh_2_geonode_azero_erosion"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_azero_erosion/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5074296
      sha256: "7bc8d3c80774663f481018affd6a19716ec000a96a645395ae355a807f344403"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_azero_erosion/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 17121110
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_azero_erosion/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 2187777
      sha256: "691b8834707f7669e8d8800e2d5d7f819df63c2e471046c6cca5ea7f7460187f"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_azero_erosion/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_azero_erosion/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_azero_erosion/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.690861, -20.099799, -63.901832, -18.977471]
---

# Plan Director Cuenca Rió Azero -Riesgo de Erosión

PDCRA (Plan Director de la Cuenca Rió Azero). Muestra el mapa de erosión generado a una escala 1:50.000, sin embargo debido a que en el procesado han intervenido mapas a escala 1:250.000 (geología, fisiografía), se considera que es de acuerdo a esta última mencionada.

## Ficha técnica

- **Capa original:** `geonode:azero_erosion`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_azero_erosion`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_azero_erosion)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 6
- **Extensión WGS84:** `[-64.690861, -20.099799, -63.901832, -18.977471]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_azero_erosion/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_azero_erosion) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_azero_erosion`).
[^metadata]: Metadatos de geonode:azero_erosion en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_azero_erosion/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_azero_erosion/datapackage.json`).
