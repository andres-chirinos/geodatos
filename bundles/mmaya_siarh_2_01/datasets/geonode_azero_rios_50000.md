---
type: "Dataset"
title: "Plan Director Cuenca Río Azero -Ríos 1:50.000 (IGM)"
description: "PDCRA (Plan Director de la Cuenca Río Azero). Muestra la georreferenciación y la información relevante de los ríos escala 1:50.000 en el marco del Plan Director de la Cuenca del Rio Azero, generado a partir de las cartas topográficas del IGM."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_azero_rios_50000"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_azero_rios_50000)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_azero_rios_50000/metadata.json"
    title: "Metadatos de geonode:azero_rios_50000 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_azero_rios_50000/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Azero -Ríos 1:50.000 (IGM)"
    alt_label:
      - "geonode:azero_rios_50000"
      - "geodatosbolivia_mmaya_siarh_2_geonode_azero_rios_50000"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_azero_rios_50000/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2658014
      sha256: "72ed0b9ab86db488f8d724f2269c18339edd03cb8f6c42f90c4d63047bd84613"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_azero_rios_50000/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 6342350
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_azero_rios_50000/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 563179
      sha256: "267a62f9af0dc943490fd167ee5fecb0ba5cd4432eb266674368080166d69132"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_azero_rios_50000/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_azero_rios_50000/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_azero_rios_50000/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.685638, -20.096353, -63.908631, -18.9778]
---

# Plan Director Cuenca Río Azero -Ríos 1:50.000 (IGM)

PDCRA (Plan Director de la Cuenca Río Azero). Muestra la georreferenciación y la información relevante de los ríos escala 1:50.000 en el marco del Plan Director de la Cuenca del Rio Azero, generado a partir de las cartas topográficas del IGM.

## Ficha técnica

- **Capa original:** `geonode:azero_rios_50000`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_azero_rios_50000`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_azero_rios_50000)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 3984
- **Extensión WGS84:** `[-64.685638, -20.096353, -63.908631, -18.9778]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_azero_rios_50000/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_azero_rios_50000) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_azero_rios_50000`).
[^metadata]: Metadatos de geonode:azero_rios_50000 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_azero_rios_50000/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_azero_rios_50000/datapackage.json`).
