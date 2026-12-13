---
type: "Dataset"
title: "Plan Director Cuenca Río Tupiza – Proyectos Agua Potable y Saneamiento Básico"
description: "PDCRT (Plan Director de la Cuenca Río Tupiza). Muestra la ubicación y la información relevante de Proyectos Agua Potable y Saneamiento Básico, en el marco del Plan Director de la Cuenca del Río Tupiza."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_proy_apysb"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_proy_apysb)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_proy_apysb/metadata.json"
    title: "Metadatos de geonode:proy_apysb en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_proy_apysb/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Tupiza – Proyectos Agua Potable y Saneamiento Básico"
    alt_label:
      - "geonode:proy_apysb"
      - "geodatosbolivia_mmaya_siarh_2_geonode_proy_apysb"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_proy_apysb/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6363
      sha256: "db31e1374c30f84a7e12e44d4add9a471d8d98d39d745a3c56fe750b58bc0e4a"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_proy_apysb/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1892
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_proy_apysb/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 17537
      sha256: "01a17c23eb848d922bdb3d3e358a6bc82305faa5c0eae837cc29043ab2582dfd"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_proy_apysb/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_proy_apysb/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_proy_apysb/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.721421, -21.440068, -65.719044, -21.43772]
---

# Plan Director Cuenca Río Tupiza – Proyectos Agua Potable y Saneamiento Básico

PDCRT (Plan Director de la Cuenca Río Tupiza). Muestra la ubicación y la información relevante de Proyectos Agua Potable y Saneamiento Básico, en el marco del Plan Director de la Cuenca del Río Tupiza.

## Ficha técnica

- **Capa original:** `geonode:proy_apysb`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_proy_apysb`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_proy_apysb)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 2
- **Extensión WGS84:** `[-65.721421, -21.440068, -65.719044, -21.43772]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_proy_apysb/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_proy_apysb) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_proy_apysb`).
[^metadata]: Metadatos de geonode:proy_apysb en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_proy_apysb/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_proy_apysb/datapackage.json`).
