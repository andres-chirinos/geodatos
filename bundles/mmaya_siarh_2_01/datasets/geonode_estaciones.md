---
type: "Dataset"
title: "Plan Director Cuenca Río Cotagaita – Estaciones Meteorológicas"
description: "PDCRCo (Plan Director de la Cuenca Río Cotagaita). Muestra la ubicación y la información relevante de las estaciones meteorológicas en el marco del Plan Director de la Cuenca del Río Cotagaita."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_estaciones"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_estaciones)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_estaciones/metadata.json"
    title: "Metadatos de geonode:estaciones en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_estaciones/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Cotagaita – Estaciones Meteorológicas"
    alt_label:
      - "geonode:estaciones"
      - "geodatosbolivia_mmaya_siarh_2_geonode_estaciones"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_estaciones/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4636
      sha256: "3ab7b6a02de4d1825dce76c66f7b01422d786c9001f34e6c04bf8dbc202b5323"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_estaciones/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 6167
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_estaciones/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 20896
      sha256: "ed72bd59dc81ddb27417766de1835da703b49d7632c9f1e9744bd904c32211c2"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_estaciones/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_estaciones/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_estaciones/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.565833, -21.438611, -65.230556, -20.066667]
---

# Plan Director Cuenca Río Cotagaita – Estaciones Meteorológicas

PDCRCo (Plan Director de la Cuenca Río Cotagaita). Muestra la ubicación y la información relevante de las estaciones meteorológicas en el marco del Plan Director de la Cuenca del Río Cotagaita.

## Ficha técnica

- **Capa original:** `geonode:estaciones`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_estaciones`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_estaciones)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 16
- **Extensión WGS84:** `[-66.565833, -21.438611, -65.230556, -20.066667]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_estaciones/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_estaciones) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_estaciones`).
[^metadata]: Metadatos de geonode:estaciones en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_estaciones/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_estaciones/datapackage.json`).
